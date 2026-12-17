"""Apply a reprocess plan to the filesystem."""

from collections.abc import Mapping
from os import fspath, replace

from anyio import Path

from ..ast_utils import _find_link_destination_ranges
from ..markdown_rewrite import (
    _build_link_index,
    _LinkIndex,
    _rewrite_article_heading,
    _rewrite_markdown_headings,
    _rewrite_markdown_links,
)
from ..name_map_io import _reload_names_map, _save_names_map
from ..types import (
    _ReprocessPlan,
    _ReprocessReport,
    _ReprocessRequest,
    _SymlinkActionKind,
)
from ..utils import (
    _create_redirect_symlinks,
    _find_child_exact,
    _fold_text,
    _point_symlink,
    _remove_redirect_symlinks,
    _unique_temp_name,
)
from .plan import _migrated_stem, _stem_migration_map, plan_reprocess

"""Exported names from this module."""
__all__ = ()


async def _apply_rename(
    wiki_dir: Path,
    *,
    lang_dir_name: str,
    old_stem: str,
    new_stem: str,
) -> bool:
    """Atomically rename an article and its top-level mirror symlink."""
    lang_dir = wiki_dir / lang_dir_name
    old_name = f"{old_stem}.md"
    new_name = f"{new_stem}.md"
    old_note = await _find_child_exact(lang_dir, old_name)
    if old_note is None:
        msg = f"article not found for rename: {lang_dir / old_name}"
        raise FileNotFoundError(msg)
    new_note = lang_dir / new_name
    # Planning compared the two names it saw; a real file created at the
    # target since then, exactly or under a case-insensitive match, must not
    # be replaced, so the check runs where the write does.  The source note
    # itself matches when the rename only changes letter case.
    new_key = _fold_text(new_name)
    async for entry in lang_dir.iterdir():
        if _fold_text(entry.name) != new_key:
            continue
        if entry == old_note or await entry.is_symlink():
            continue
        msg = f"rename target already exists: {new_note}"
        raise FileExistsError(msg)
    # One atomic replace swaps the name in a single step: no temporary file
    # is created for the rename and no crash leaves a stale one behind.
    # Rewritten text below stages in a unique sibling temp file and replaces
    # its target for the same atomic-swap contract.
    replace(fspath(old_note), fspath(new_note))
    old_mirror = await _find_child_exact(wiki_dir, old_name)
    if old_mirror is not None and await old_mirror.is_symlink():
        await old_mirror.unlink()
    return await _point_symlink(wiki_dir, new_name, f"{lang_dir_name}/{new_stem}.md")


async def _apply_symlink_rename(
    wiki_dir: Path,
    *,
    lang_dir_name: str,
    old_stem: str,
    new_stem: str,
    migrations: dict[str, str],
    base: Mapping[str, str],
) -> bool:
    """Rename a redirect symlink and migrate its target stem when needed.

    A redirect whose new name would be its own target is removed instead:
    it carries no information left, and a link to itself would resolve to
    nothing.
    """
    lang_dir = wiki_dir / lang_dir_name
    old_name = f"{old_stem}.md"
    old_path = await _find_child_exact(lang_dir, old_name)
    if old_path is None or not await old_path.is_symlink():
        return True
    target = str(await old_path.readlink())
    target_stem = target.removesuffix(".md") if target.endswith(".md") else target
    new_target_stem = _migrated_stem(target_stem, migrations, base)
    await old_path.unlink()
    old_mirror = await _find_child_exact(wiki_dir, old_name)
    if old_mirror is not None and await old_mirror.is_symlink():
        await old_mirror.unlink()
    if _fold_text(new_stem) == _fold_text(new_target_stem):
        return True
    lang_ok = await _point_symlink(lang_dir, f"{new_stem}.md", f"{new_target_stem}.md")
    mirror_ok = await _point_symlink(
        wiki_dir, f"{new_stem}.md", f"{lang_dir_name}/{new_stem}.md"
    )
    return lang_ok and mirror_ok


async def _read_rewrite_sources(
    plan: _ReprocessPlan,
    wiki_dir: Path,
) -> dict[str, str]:
    """Read the pre-rename text of every rewrite target as ``{path: text}``.

    Renames move files without altering bytes, so a rename destination is
    read from its rename source; targets renamed away do not exist after
    the apply run and are skipped. Missing and symlink targets are skipped
    just like the apply path.
    """
    rename_sources: dict[str, Path] = {}
    rename_source_paths: set[str] = set()
    for rename_action in plan.rename_actions:
        lang_dir = wiki_dir / rename_action.lang_dir_name
        source_path = lang_dir / f"{rename_action.old_stem}.md"
        rename_sources[fspath(lang_dir / f"{rename_action.new_stem}.md")] = source_path
        rename_source_paths.add(fspath(source_path))
    sources: dict[str, str] = {}
    for target in plan.rewrite_targets:
        target_path = Path(target)
        target_key = fspath(target_path)
        if target_key in rename_source_paths:
            continue
        source_path = rename_sources.get(target_key, target_path)
        if not await source_path.exists() or await source_path.is_symlink():
            continue
        sources[target_key] = await source_path.read_text(encoding="UTF-8")
    return sources


def _compute_rewrites(
    sources: Mapping[str, str],
    plan: _ReprocessPlan,
    migrations: Mapping[str, str],
    index: _LinkIndex,
    *,
    repair_illegal: bool | None = None,
) -> dict[str, str]:
    """Compute rewritten text for targets whose content actually changes."""
    if repair_illegal is None:
        repair_illegal = plan.repair_illegal_names
    rewrites: dict[str, str] = {}
    for target, original in sources.items():
        rewritten = _rewrite_markdown_links(
            original,
            migrations,
            names_map=plan.effective_map,
            index=index,
            repair_illegal=repair_illegal,
        )
        heading = plan.heading_updates.get(target)
        if heading is not None:
            rewritten = _rewrite_article_heading(rewritten, heading)
        rewritten = _rewrite_markdown_headings(
            rewritten, plan.effective_map, migrations, index=index
        )
        if rewritten != original:
            rewrites[target] = rewritten
    return rewrites


async def apply_reprocess_plan(
    plan: _ReprocessPlan,
    *,
    dry_run: bool,
) -> _ReprocessReport:
    """Execute *plan* and return a summary report.

    The moves come first and the name map is written last: the map is what a
    later plan reads to learn which stems have moved, so writing it before
    the moves would leave every file a failed run did not reach with no path
    back into the tool.

    A dry run performs no writes and counts the actions the plan holds.
    ``symlinks_skipped`` counts writes that were refused, so a dry run
    reports zero: nothing was attempted.
    """
    wiki_dir = Path(plan.wiki_dir)
    migrations = _stem_migration_map(plan.stem_migrations)
    index = _build_link_index(plan.base_map, plan.effective_map)
    sources = await _read_rewrite_sources(plan, wiki_dir)
    rewrites = _compute_rewrites(sources, plan, migrations, index)
    names_repaired = 0
    if plan.repair_illegal_names:
        unpatched = _compute_rewrites(
            sources, plan, migrations, index, repair_illegal=False
        )
        names_repaired = sum(
            _count_changed_destinations(
                unpatched.get(target, sources[target]), rewritten
            )
            for target, rewritten in rewrites.items()
        )
    listed_paths = {fspath(Path(path)) for path in plan.listed_paths}
    links_updated_corpus = sum(1 for target in rewrites if target not in listed_paths)
    changed = tuple(
        dict.fromkeys(
            [
                *plan.mapping_keys_added,
                *plan.mapping_keys_changed,
                *(rename_action.old_stem for rename_action in plan.rename_actions),
                *(action.from_stem for action in plan.symlink_actions),
                *(Path(target).name.removesuffix(".md") for target in rewrites),
            ]
        )
    )

    if dry_run:
        return _ReprocessReport(
            mappings_added=len(plan.mapping_keys_added),
            mappings_changed=len(plan.mapping_keys_changed),
            symlinks_created=sum(
                1
                for action in plan.symlink_actions
                if action.kind == _SymlinkActionKind.CREATE
            ),
            symlinks_removed=sum(
                1
                for action in plan.symlink_actions
                if action.kind == _SymlinkActionKind.REMOVE
            ),
            symlinks_retargeted=sum(
                1
                for action in plan.symlink_actions
                if action.kind == _SymlinkActionKind.RETARGET
            ),
            files_renamed=len(plan.rename_actions),
            articles_rewritten=len(rewrites),
            links_updated_corpus=links_updated_corpus,
            dry_run=True,
            changed=changed,
            names_repaired=names_repaired,
        )

    symlinks_skipped = 0
    for rename_action in plan.rename_actions:
        if not await _apply_rename(
            wiki_dir,
            lang_dir_name=rename_action.lang_dir_name,
            old_stem=rename_action.old_stem,
            new_stem=rename_action.new_stem,
        ):
            symlinks_skipped += 1

    for action in plan.symlink_actions:
        if action.kind != _SymlinkActionKind.RENAME:
            continue
        if not await _apply_symlink_rename(
            wiki_dir,
            lang_dir_name=action.lang_dir_name,
            old_stem=action.from_stem,
            new_stem=action.to_stem,
            migrations=migrations,
            base=plan.base_map,
        ):
            symlinks_skipped += 1

    symlinks_created = 0
    symlinks_removed = 0
    symlinks_retargeted = 0
    for action in plan.symlink_actions:
        lang_dir = wiki_dir / action.lang_dir_name
        match action.kind:
            case _SymlinkActionKind.CREATE | _SymlinkActionKind.RETARGET:
                pointed = await _create_redirect_symlinks(
                    wiki_dir,
                    lang_dir,
                    action.from_stem,
                    action.to_stem,
                )
                if not pointed:
                    symlinks_skipped += 1
                elif action.kind == _SymlinkActionKind.CREATE:
                    symlinks_created += 1
                else:
                    symlinks_retargeted += 1
            case _SymlinkActionKind.REMOVE:
                removed = await _remove_redirect_symlinks(
                    wiki_dir,
                    lang_dir,
                    action.from_stem,
                )
                symlinks_removed += removed
            case _SymlinkActionKind.RENAME:
                pass

    for target, rewritten in rewrites.items():
        target_path = Path(target)
        tmp = target_path.with_name(_unique_temp_name(target_path.name))
        await tmp.write_text(rewritten, encoding="UTF-8")
        await tmp.replace(target_path)

    await _save_names_map(plan.effective_map, path=plan.name_map_path)
    _reload_names_map(plan.name_map_path)

    return _ReprocessReport(
        mappings_added=len(plan.mapping_keys_added),
        mappings_changed=len(plan.mapping_keys_changed),
        symlinks_created=symlinks_created,
        symlinks_removed=symlinks_removed,
        symlinks_retargeted=symlinks_retargeted,
        files_renamed=len(plan.rename_actions),
        articles_rewritten=len(rewrites),
        links_updated_corpus=links_updated_corpus,
        dry_run=False,
        changed=changed,
        symlinks_skipped=symlinks_skipped,
        names_repaired=names_repaired,
    )


def _count_changed_destinations(original: str, repaired: str) -> int:
    """Count link destinations the repair pass changed in one file."""
    before = [
        destination
        for _start, _end, destination in _find_link_destination_ranges(original)
    ]
    after = [
        destination
        for _start, _end, destination in _find_link_destination_ranges(repaired)
    ]
    return sum(1 for old, new in zip(before, after, strict=True) if old != new)


async def reprocess_articles(request: _ReprocessRequest) -> _ReprocessReport:
    """Plan and apply a reprocess run for *request*."""
    plan = await plan_reprocess(request)
    return await apply_reprocess_plan(plan, dry_run=request.dry_run)
