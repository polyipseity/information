"""Tests for scripts.convert_wiki.reprocess."""

import json
import logging
import os
from dataclasses import replace
from os import PathLike

import pytest
from anyio import Path as AnyioPath

from scripts.convert_wiki import utils as _mod
from scripts.convert_wiki.reprocess.apply import apply_reprocess_plan
from scripts.convert_wiki.reprocess.plan import (
    plan_reprocess,
)
from scripts.convert_wiki.symlinks import _resolve_local_target_filename
from scripts.convert_wiki.types import (
    _ReprocessRequest,
    _SymlinkActionKind,
)

"""Public API of this test module (empty: no symbols are exported)."""
__all__ = ()

"""Directory of snapshot input and expected files."""


class TestReprocessSymlinkRename:
    """Capitalization migrations should rename existing redirect symlinks."""

    @pytest.mark.anyio
    async def test_apply_symlink_rename_and_retarget(
        self, tmp_path: PathLike[str]
    ) -> None:
        """Renamed symlinks should use lowercase stems and migrated targets."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        symlink = lang_dir / "Exponential map (Lie group).md"
        await symlink.symlink_to(
            "Exponential map (Lie theory).md", target_is_directory=False
        )
        map_path = wiki_dir / "map.jsonc"
        await map_path.write_text("{}\n", encoding="UTF-8")

        request = _ReprocessRequest(
            mappings={
                "Exponential map (Lie group)": "exponential map (Lie group)",
                "Exponential map (Lie theory)": "exponential map (Lie theory)",
            },
            articles=(),
            update_links=False,
            dry_run=False,
            wiki_dir=wiki_dir,
            cache_path=wiki_dir / "cache.json",
            name_map_path=map_path,
        )
        plan = await plan_reprocess(request, base_map={})
        await apply_reprocess_plan(plan, dry_run=False)

        assert not await (lang_dir / "Exponential map (Lie group).md").exists()
        renamed = lang_dir / "exponential map (Lie group).md"
        assert await renamed.is_symlink()
        assert str(await renamed.readlink()) == "exponential map (Lie theory).md"

    @pytest.mark.anyio
    async def test_apply_top_level_mirror_renamed(
        self, tmp_path: PathLike[str]
    ) -> None:
        """Top-level mirrors should follow lowercase redirect symlink renames."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        await (lang_dir / "Exponential map (Lie group).md").symlink_to(
            "Exponential map (Lie theory).md", target_is_directory=False
        )
        await (wiki_dir / "Exponential map (Lie group).md").symlink_to(
            "eng/Exponential map (Lie group).md", target_is_directory=False
        )
        map_path = wiki_dir / "map.jsonc"
        await map_path.write_text("{}\n", encoding="UTF-8")

        request = _ReprocessRequest(
            mappings={
                "Exponential map (Lie group)": "exponential map (Lie group)",
                "Exponential map (Lie theory)": "exponential map (Lie theory)",
            },
            articles=(),
            update_links=False,
            dry_run=False,
            wiki_dir=wiki_dir,
            cache_path=wiki_dir / "cache.json",
            name_map_path=map_path,
        )
        plan = await plan_reprocess(request, base_map={})
        await apply_reprocess_plan(plan, dry_run=False)

        mirror = wiki_dir / "exponential map (Lie group).md"
        assert await mirror.is_symlink()
        assert str(await mirror.readlink()) == "eng/exponential map (Lie group).md"
        assert not await (wiki_dir / "Exponential map (Lie group).md").exists()

    @pytest.mark.anyio
    async def test_apply_rewrites_parenthetical_link_in_article(
        self, tmp_path: PathLike[str]
    ) -> None:
        """Reprocess should rewrite parenthetical .md link targets in articles."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        article = lang_dir / "tetrad formalism.md"
        await article.write_text(
            "See [exp](Exponential%20map%20(Lie%20group).md).\n",
            encoding="UTF-8",
        )
        map_path = wiki_dir / "map.jsonc"
        await map_path.write_text("{}\n", encoding="UTF-8")

        request = _ReprocessRequest(
            mappings={
                "Exponential map (Lie group)": "exponential map (Lie group)",
            },
            articles=("tetrad formalism",),
            update_links=False,
            dry_run=False,
            wiki_dir=wiki_dir,
            cache_path=wiki_dir / "cache.json",
            name_map_path=map_path,
        )
        plan = await plan_reprocess(request, base_map={})
        await apply_reprocess_plan(plan, dry_run=False)

        rewritten = await article.read_text(encoding="UTF-8")
        assert "exponential%20map%20(Lie%20group).md" in rewritten
        assert "Exponential%20map%20(Lie%20group).md" not in rewritten

    @pytest.mark.anyio
    async def test_apply_rewrites_headings_at_all_levels(
        self, tmp_path: PathLike[str]
    ) -> None:
        """Reprocess should re-case section headers at every level and rename."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        article = lang_dir / "modern physics.md"
        await article.write_text(
            "# modern physics\n\n## modern physics\n\n### modern physics\n\n"
            "See [physics](modern%20physics.md).\n\n"
            "{@{Link [inside](modern%20physics.md)}@}\n",
            encoding="UTF-8",
        )
        map_path = wiki_dir / "map.jsonc"
        await map_path.write_text("{}\n", encoding="UTF-8")

        request = _ReprocessRequest(
            mappings={"Modern physics": "Modern physics"},
            articles=("modern physics",),
            update_links=False,
            dry_run=False,
            wiki_dir=wiki_dir,
            cache_path=wiki_dir / "cache.json",
            name_map_path=map_path,
        )
        plan = await plan_reprocess(
            request,
            base_map={"Modern physics": "modern physics"},
        )
        await apply_reprocess_plan(plan, dry_run=False)

        renamed = lang_dir / "Modern physics.md"
        assert await renamed.is_file()
        assert not await renamed.is_symlink()
        rewritten = await renamed.read_text(encoding="UTF-8")
        assert rewritten == (
            "# Modern physics\n\n## Modern physics\n\n### Modern physics\n\n"
            "See [physics](Modern%20physics.md).\n\n"
            "{@{Link [inside](Modern%20physics.md)}@}\n"
        )

    @pytest.mark.anyio
    async def test_dry_run_report_matches_apply_report_when_nothing_is_refused(
        self, tmp_path: PathLike[str]
    ) -> None:
        """A dry run counts the same work an apply run does.

        The one field it cannot know is ``symlinks_skipped``: a skip is only
        known once a write is attempted, so a dry run reports zero and this
        fixture refuses no write.
        """
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        article = lang_dir / "modern physics.md"
        await article.write_text(
            "# modern physics\n\nSee [d'Alembert](Jean%20le%20Rond%20d'Alembert.md).\n",
            encoding="UTF-8",
        )
        map_path = wiki_dir / "map.jsonc"
        await map_path.write_text("{}\n", encoding="UTF-8")
        base_map = {
            "Modern physics": "modern physics",
            "Jean le Rond d'Alembert": "Jean le Rond d'Alembert",
        }
        mappings = {
            "Modern physics": "Modern physics",
            "Jean le Rond d'Alembert": "Jean Le Rond d'Alembert",
        }

        request = _ReprocessRequest(
            mappings=mappings,
            articles=("modern physics",),
            update_links=False,
            dry_run=True,
            wiki_dir=wiki_dir,
            cache_path=wiki_dir / "cache.json",
            name_map_path=map_path,
        )
        dry_plan = await plan_reprocess(request, base_map=base_map)
        dry_report = await apply_reprocess_plan(dry_plan, dry_run=True)

        apply_plan = await plan_reprocess(
            replace(request, dry_run=False), base_map=base_map
        )
        apply_report = await apply_reprocess_plan(apply_plan, dry_run=False)

        assert dry_report.dry_run is True
        assert apply_report.dry_run is False
        assert apply_report.symlinks_skipped == 0
        assert dry_report == replace(apply_report, dry_run=True)

    @pytest.mark.anyio
    async def test_dry_run_no_writes_and_reports_actual_changes(
        self, tmp_path: PathLike[str]
    ) -> None:
        """Dry-run should not mutate files and should count only articles whose text changes."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        article = lang_dir / "modern physics.md"
        await article.write_text(
            "# Modern physics\n\nNo links to migrate here.\n",
            encoding="UTF-8",
        )
        map_path = wiki_dir / "map.jsonc"
        await map_path.write_text("{}\n", encoding="UTF-8")

        request = _ReprocessRequest(
            mappings={"Modern physics": "Modern physics"},
            articles=("modern physics",),
            update_links=False,
            dry_run=True,
            wiki_dir=wiki_dir,
            cache_path=wiki_dir / "cache.json",
            name_map_path=map_path,
        )
        plan = await plan_reprocess(
            request,
            base_map={"Modern physics": "modern physics"},
        )
        report = await apply_reprocess_plan(plan, dry_run=True)

        assert report.dry_run is True
        assert report.files_renamed == 1
        assert report.articles_rewritten == 0
        assert report.links_updated_corpus == 0
        # Verify no files were mutated
        assert await article.read_text(encoding="UTF-8") == (
            "# Modern physics\n\nNo links to migrate here.\n"
        )

    @pytest.mark.anyio
    async def test_apply_rewrites_apostrophe_link(
        self, tmp_path: PathLike[str]
    ) -> None:
        """Reprocess should rewrite apostrophe .md link targets in articles."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        article = lang_dir / "modern physics.md"
        await article.write_text(
            "See [d'Alembert](Jean%20le%20Rond%20d'Alembert.md).\n",
            encoding="UTF-8",
        )
        map_path = wiki_dir / "map.jsonc"
        await map_path.write_text("{}\n", encoding="UTF-8")

        request = _ReprocessRequest(
            mappings={"Jean le Rond d'Alembert": "Jean Le Rond d'Alembert"},
            articles=("modern physics",),
            update_links=False,
            dry_run=False,
            wiki_dir=wiki_dir,
            cache_path=wiki_dir / "cache.json",
            name_map_path=map_path,
        )
        plan = await plan_reprocess(
            request,
            base_map={"Jean le Rond d'Alembert": "Jean le Rond d'Alembert"},
        )
        await apply_reprocess_plan(plan, dry_run=False)

        rewritten = await article.read_text(encoding="UTF-8")
        assert "Jean%20Le%20Rond%20d'Alembert.md" in rewritten
        assert "Jean%20le%20Rond%20d'Alembert.md" not in rewritten


class TestCircularRedirectRefused:
    """A redirect that would name its own target is removed, not written.

    Stems are compared case-insensitively: on a case-insensitive filesystem
    ``bar.md -> Bar.md`` is a link to itself.
    """

    @pytest.mark.anyio
    async def test_plan_removes_a_redirect_that_differs_only_by_case(
        self, tmp_path: PathLike[str]
    ) -> None:
        """A redirect whose target stem differs only by case is a removal.

        ``Foo`` and ``FOO`` name one file on a case-insensitive filesystem,
        so a redirect between them would resolve to itself.
        """
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        await (lang_dir / "Foo.md").symlink_to("stale.md", target_is_directory=False)
        await (wiki_dir / "cache.json").write_text(
            '{"Foo": {"to": "Baar", "cached_at": "2099-01-01T00:00:00+00:00"}}\n',
            encoding="UTF-8",
        )
        map_path = wiki_dir / "map.jsonc"
        await map_path.write_text("{}\n", encoding="UTF-8")

        plan = await plan_reprocess(
            _ReprocessRequest(
                mappings={},
                articles=(),
                update_links=False,
                dry_run=False,
                wiki_dir=wiki_dir,
                cache_path=wiki_dir / "cache.json",
                name_map_path=map_path,
            ),
            base_map={"Foo": "Foo", "Baar": "FOO"},
        )

        assert [(action.kind, action.from_stem) for action in plan.symlink_actions] == [
            (_SymlinkActionKind.REMOVE, "Foo")
        ]
        await apply_reprocess_plan(plan, dry_run=False)
        assert not await (lang_dir / "Foo.md").is_symlink()

    @pytest.mark.parametrize("titles", [("ALPHA", "alpha"), ("alpha", "ALPHA")])
    @pytest.mark.anyio
    async def test_remove_conflicting_with_write_on_case_folded_stem_raises(
        self, tmp_path: PathLike[str], titles: tuple[str, str]
    ) -> None:
        """A REMOVE and a write on one case-folded stem are refused."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        await (lang_dir / "alpha.md").symlink_to("Target.md", target_is_directory=False)
        cache_entries = {
            "ALPHA": {
                "to": "ALPHA",
                "tofragment": "",
                "cached_at": "2099-01-01T00:00:00+00:00",
            },
            "alpha": {
                "to": "Beta",
                "tofragment": "",
                "cached_at": "2099-01-01T00:00:00+00:00",
            },
        }
        ordered = {title: cache_entries[title] for title in titles}
        await (wiki_dir / "cache.json").write_text(
            json.dumps(ordered), encoding="UTF-8"
        )
        map_path = wiki_dir / "map.jsonc"
        await map_path.write_text("{}\n", encoding="UTF-8")

        with pytest.raises(ValueError, match="collide") as raised:
            await plan_reprocess(
                _ReprocessRequest(
                    mappings={},
                    articles=(),
                    update_links=False,
                    dry_run=True,
                    wiki_dir=wiki_dir,
                    cache_path=wiki_dir / "cache.json",
                    name_map_path=map_path,
                ),
                base_map={},
            )

        assert "'ALPHA'" in str(raised.value)
        assert "'alpha'" in str(raised.value)

    @pytest.mark.anyio
    async def test_renaming_onto_the_target_drops_the_redirect(
        self, tmp_path: PathLike[str]
    ) -> None:
        """A renamed redirect that lands on its own target is removed."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        await (lang_dir / "foo.md").symlink_to("Bar.md", target_is_directory=False)
        await (wiki_dir / "foo.md").symlink_to("eng/foo.md", target_is_directory=False)
        map_path = wiki_dir / "map.jsonc"
        await map_path.write_text("{}\n", encoding="UTF-8")

        plan = await plan_reprocess(
            _ReprocessRequest(
                mappings={"Foo": "bar"},
                articles=(),
                update_links=False,
                dry_run=False,
                wiki_dir=wiki_dir,
                cache_path=wiki_dir / "cache.json",
                name_map_path=map_path,
            ),
            base_map={},
        )
        report = await apply_reprocess_plan(plan, dry_run=False)

        assert report.symlinks_skipped == 0
        assert not await (lang_dir / "bar.md").is_symlink()
        assert not await (wiki_dir / "bar.md").is_symlink()
        assert not await (lang_dir / "foo.md").is_symlink()
        assert not await (wiki_dir / "foo.md").is_symlink()

    @pytest.mark.anyio
    async def test_case_variant_redirect_follows_a_stem_migration(
        self, tmp_path: PathLike[str]
    ) -> None:
        """A redirect spelled `Foo.md` still matches the migration key `foo`.

        The on-disk stem goes through the base map's spelling before the
        migration lookup, so a differently-cased filename is renamed too,
        while a target the mappings never mention keeps its spelling.
        """
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        await (lang_dir / "Foo.md").symlink_to("Baz.md", target_is_directory=False)
        map_path = wiki_dir / "map.jsonc"
        await map_path.write_text("{}\n", encoding="UTF-8")

        plan = await plan_reprocess(
            _ReprocessRequest(
                mappings={"Foo": "bar"},
                articles=(),
                update_links=False,
                dry_run=False,
                wiki_dir=wiki_dir,
                cache_path=wiki_dir / "cache.json",
                name_map_path=map_path,
            ),
            base_map={},
        )
        await apply_reprocess_plan(plan, dry_run=False)

        renamed = lang_dir / "bar.md"
        assert await renamed.is_symlink()
        assert str(await renamed.readlink()) == "Baz.md"
        assert not await (lang_dir / "Foo.md").is_symlink()

    @pytest.mark.anyio
    async def test_map_spelling_alone_does_not_rename_a_redirect(
        self, tmp_path: PathLike[str]
    ) -> None:
        """A pass with no migration for a redirect leaves its name alone.

        The map spells `Cornu Spiral` as `Cornu spiral`; a redirect stored as
        `Cornu spiral.md` already matches, and one stored as `Cornu Spiral.md`
        is not this pass's business.
        """
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        await (lang_dir / "Cornu spiral.md").symlink_to(
            "Cornu Spiral (curves).md", target_is_directory=False
        )
        base = {"Cornu Spiral": "Cornu spiral", "Cornu spiral": "Cornu spiral"}
        map_path = wiki_dir / "map.jsonc"
        await map_path.write_text("{}\n", encoding="UTF-8")

        plan = await plan_reprocess(
            _ReprocessRequest(
                mappings={"Unrelated title": "unrelated title"},
                articles=(),
                update_links=False,
                dry_run=True,
                wiki_dir=wiki_dir,
                cache_path=wiki_dir / "cache.json",
                name_map_path=map_path,
            ),
            base_map=base,
        )

        assert [a for a in plan.symlink_actions if a.to_stem != a.from_stem] == []


# ---------------------------------------------------------------------------
# Symlink utility / target resolution
# ---------------------------------------------------------------------------


class TestCreateRedirectSymlinks:
    """Tests for the _create_redirect_symlinks function."""

    @pytest.mark.anyio
    async def test_missing_creates_lang_and_mirror(
        self, tmp_path: PathLike[str]
    ) -> None:
        """Should create both symlinks when neither exists."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()

        await _mod._create_redirect_symlinks(  # noqa: SLF001
            wiki_dir, lang_dir, "from page", "to page"
        )

        lang_link = lang_dir / "from page.md"
        mirror = wiki_dir / "from page.md"
        assert await lang_link.is_symlink()
        assert str(await lang_link.readlink()) == "to page.md"
        assert await mirror.is_symlink()
        assert str(await mirror.readlink()) == "eng/from page.md"

    @pytest.mark.anyio
    async def test_mirror_target_does_not_require_a_parent_relationship(
        self, tmp_path: PathLike[str]
    ) -> None:
        """The mirror builds its target from the language directory name."""
        wiki_dir = AnyioPath(tmp_path) / "wiki"
        lang_dir = AnyioPath(tmp_path) / "notes" / "eng"
        await wiki_dir.mkdir()
        await lang_dir.mkdir(parents=True)

        pointed = await _mod._create_redirect_symlinks(  # noqa: SLF001
            wiki_dir, lang_dir, "from page", "to page"
        )

        mirror = wiki_dir / "from page.md"
        assert pointed is True
        assert await mirror.is_symlink()
        assert str(await mirror.readlink()) == "eng/from page.md"

    @pytest.mark.anyio
    async def test_retargets_stale_symlink(self, tmp_path: PathLike[str]) -> None:
        """Should retarget an existing symlink pointing elsewhere."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        lang_link = lang_dir / "from page.md"
        await lang_link.symlink_to("old target.md", target_is_directory=False)
        await (wiki_dir / "from page.md").symlink_to(
            "eng/from page.md", target_is_directory=False
        )

        await _mod._create_redirect_symlinks(  # noqa: SLF001
            wiki_dir, lang_dir, "from page", "new target"
        )

        assert await lang_link.is_symlink()
        assert str(await lang_link.readlink()) == "new target.md"
        # Top-level mirror must remain intact.
        assert await (wiki_dir / "from page.md").is_symlink()

    @pytest.mark.anyio
    async def test_same_target_is_noop(self, tmp_path: PathLike[str]) -> None:
        """Should leave a symlink with the matching target untouched."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        lang_link = lang_dir / "from page.md"
        await lang_link.symlink_to("to page.md", target_is_directory=False)
        await (wiki_dir / "from page.md").symlink_to(
            "eng/from page.md", target_is_directory=False
        )

        await _mod._create_redirect_symlinks(  # noqa: SLF001
            wiki_dir, lang_dir, "from page", "to page"
        )

        assert str(await lang_link.readlink()) == "to page.md"
        assert await lang_link.is_symlink()

    @pytest.mark.anyio
    async def test_real_file_is_untouched(self, tmp_path: PathLike[str]) -> None:
        """Should never replace a real file at the redirect path."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        real_file = lang_dir / "from page.md"
        await real_file.write_text("precious content")

        await _mod._create_redirect_symlinks(  # noqa: SLF001
            wiki_dir, lang_dir, "from page", "to page"
        )

        assert not await real_file.is_symlink()
        assert await real_file.read_text() == "precious content"
        # The top-level mirror is still created.
        assert await (wiki_dir / "from page.md").is_symlink()

    @pytest.mark.anyio
    async def test_top_mirror_missing_is_created(self, tmp_path: PathLike[str]) -> None:
        """Should create the top-level mirror when only the lang link exists."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        lang_link = lang_dir / "from page.md"
        await lang_link.symlink_to("to page.md", target_is_directory=False)

        await _mod._create_redirect_symlinks(  # noqa: SLF001
            wiki_dir, lang_dir, "from page", "to page"
        )

        mirror = wiki_dir / "from page.md"
        assert await mirror.is_symlink()
        assert str(await mirror.readlink()) == "eng/from page.md"

    @pytest.mark.anyio
    async def test_existing_mirror_real_file_untouched(
        self, tmp_path: PathLike[str]
    ) -> None:
        """Should never replace a real file at the top-level mirror path."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        lang_link = lang_dir / "from page.md"
        await lang_link.symlink_to("to page.md", target_is_directory=False)
        mirror = wiki_dir / "from page.md"
        await mirror.write_text("precious mirror")

        await _mod._create_redirect_symlinks(  # noqa: SLF001
            wiki_dir, lang_dir, "from page", "to page"
        )

        assert not await mirror.is_symlink()
        assert await mirror.read_text() == "precious mirror"

    @pytest.mark.anyio
    async def test_top_mirror_symlink_retargeted(self, tmp_path: PathLike[str]) -> None:
        """Existing top-level mirror symlinks should retarget to the lang link."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        lang_link = lang_dir / "from page.md"
        await lang_link.symlink_to("to page.md", target_is_directory=False)
        mirror = wiki_dir / "from page.md"
        await mirror.symlink_to("eng/stale page.md", target_is_directory=False)

        await _mod._create_redirect_symlinks(  # noqa: SLF001
            wiki_dir, lang_dir, "from page", "to page"
        )

        assert await mirror.is_symlink()
        assert str(await mirror.readlink()) == "eng/from page.md"

    @pytest.mark.anyio
    async def test_creates_canonical_name_when_only_wrong_case_exists(
        self, tmp_path: PathLike[str]
    ) -> None:
        """Wrong-cased symlink must not satisfy canonical create checks."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        wrong = lang_dir / "From page.md"
        await wrong.symlink_to("to page.md", target_is_directory=False)

        await _mod._create_redirect_symlinks(  # noqa: SLF001
            wiki_dir, lang_dir, "from page", "to page"
        )

        canonical = lang_dir / "from page.md"
        assert await canonical.is_symlink()
        assert str(await canonical.readlink()) == "to page.md"
        assert not await wrong.exists()

    @pytest.mark.anyio
    async def test_case_colliding_real_file_is_untouched(
        self, tmp_path: PathLike[str]
    ) -> None:
        """A wrong-cased real file occupies the path on case-insensitive volumes."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        wrong = lang_dir / "From page.md"
        await wrong.write_text("precious content")

        await _mod._create_redirect_symlinks(  # noqa: SLF001
            wiki_dir, lang_dir, "from page", "to page"
        )

        assert not await wrong.is_symlink()
        assert await wrong.read_text() == "precious content"

    @pytest.mark.anyio
    async def test_case_colliding_real_mirror_is_untouched(
        self, tmp_path: PathLike[str]
    ) -> None:
        """A wrong-cased real top-level mirror is never replaced either."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        wrong = wiki_dir / "From page.md"
        await wrong.write_text("precious mirror")

        await _mod._create_redirect_symlinks(  # noqa: SLF001
            wiki_dir, lang_dir, "from page", "to page"
        )

        assert not await wrong.is_symlink()
        assert await wrong.read_text() == "precious mirror"
        # The language-directory symlink is still created.
        assert await (lang_dir / "from page.md").is_symlink()

    @pytest.mark.anyio
    async def test_mirror_not_created_when_lang_entry_skipped(
        self, tmp_path: PathLike[str]
    ) -> None:
        """A skipped language entry leaves nothing to mirror at the top level."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        wrong = lang_dir / "From page.md"
        await wrong.write_text("precious content")

        await _mod._create_redirect_symlinks(  # noqa: SLF001
            wiki_dir, lang_dir, "from page", "to page"
        )

        assert await wrong.read_text() == "precious content"
        assert not await (wiki_dir / "from page.md").exists()

    @pytest.mark.anyio
    async def test_mirror_not_retargeted_when_lang_entry_skipped(
        self, tmp_path: PathLike[str]
    ) -> None:
        """An existing mirror keeps its target when the language entry is skipped."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        await (lang_dir / "From page.md").write_text("precious content")
        mirror = wiki_dir / "from page.md"
        await mirror.symlink_to("eng/From page.md", target_is_directory=False)

        await _mod._create_redirect_symlinks(  # noqa: SLF001
            wiki_dir, lang_dir, "from page", "to page"
        )

        assert str(await mirror.readlink()) == "eng/From page.md"


class TestRemoveRedirectSymlinks:
    """Tests for the _remove_redirect_symlinks function."""

    @pytest.mark.anyio
    async def test_removes_lang_symlink_and_mirror(
        self, tmp_path: PathLike[str]
    ) -> None:
        """Should unlink the lang symlink and the top-level mirror."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        lang_link = lang_dir / "from page.md"
        await lang_link.symlink_to("to page.md", target_is_directory=False)
        mirror = wiki_dir / "from page.md"
        await mirror.symlink_to("eng/from page.md", target_is_directory=False)

        await _mod._remove_redirect_symlinks(  # noqa: SLF001
            wiki_dir, lang_dir, "from page"
        )

        assert not await lang_link.exists()
        assert not await mirror.exists()

    @pytest.mark.anyio
    async def test_real_file_kept(self, tmp_path: PathLike[str]) -> None:
        """Should never unlink a real file at either path."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        real_file = lang_dir / "from page.md"
        await real_file.write_text("precious content")

        await _mod._remove_redirect_symlinks(  # noqa: SLF001
            wiki_dir, lang_dir, "from page"
        )

        assert await real_file.read_text() == "precious content"

    @pytest.mark.anyio
    async def test_absent_paths_are_noop(self, tmp_path: PathLike[str]) -> None:
        """Should do nothing when neither path exists."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()

        await _mod._remove_redirect_symlinks(  # noqa: SLF001
            wiki_dir, lang_dir, "from page"
        )

        assert not await (lang_dir / "from page.md").exists()
        assert not await (wiki_dir / "from page.md").exists()


class TestResolveLocalTargetFilename:
    """Tests for redirect target filename resolution."""

    @pytest.mark.anyio
    async def test_requires_exact_casing(self, tmp_path: PathLike[str]) -> None:
        """Wrong-cased on-disk targets must not satisfy canonical names."""
        lang_dir = AnyioPath(tmp_path)
        await (lang_dir / "Final page.md").write_text("x", encoding="UTF-8")

        resolved = await _resolve_local_target_filename(
            lang_dir=lang_dir,
            to_title="Intermediate",
            final_to_title="Final page",
            names_map={"Intermediate": "intermediate", "Final page": "final page"},
        )

        assert resolved == "intermediate.md"

    @pytest.mark.anyio
    async def test_prefers_exact_final_target(self, tmp_path: PathLike[str]) -> None:
        """Chain resolution should use final target when present with exact casing."""
        lang_dir = AnyioPath(tmp_path)
        await (lang_dir / "final page.md").write_text("x", encoding="UTF-8")

        resolved = await _resolve_local_target_filename(
            lang_dir=lang_dir,
            to_title="Intermediate",
            final_to_title="Final page",
            names_map={"Intermediate": "intermediate", "Final page": "final page"},
        )

        assert resolved == "final page.md"


# ---------------------------------------------------------------------------
# Symlink cycle guard
# ---------------------------------------------------------------------------


class TestSymlinkCycleGuard:
    """Symlink creation must never close a cycle.

    Paths are compared case-insensitively, because a link and its target
    name one file on a case-insensitive filesystem.
    """

    @pytest.mark.anyio
    async def test_self_loop_is_refused(self, tmp_path: PathLike[str]) -> None:
        """A redirect onto its own stem creates nothing."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()

        pointed = await _mod._create_redirect_symlinks(  # noqa: SLF001
            wiki_dir, lang_dir, "loop", "loop"
        )

        assert pointed is False
        assert not await (lang_dir / "loop.md").is_symlink()
        assert not await (wiki_dir / "loop.md").is_symlink()

    @pytest.mark.anyio
    async def test_case_only_self_loop_is_refused(
        self, tmp_path: PathLike[str]
    ) -> None:
        """A target differing only by letter case names the link itself."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()

        pointed = await _mod._create_redirect_symlinks(  # noqa: SLF001
            wiki_dir, lang_dir, "Loop", "loop"
        )

        assert pointed is False
        assert not await (lang_dir / "Loop.md").is_symlink()

    @pytest.mark.anyio
    async def test_indirect_cycle_is_refused(self, tmp_path: PathLike[str]) -> None:
        """A link back into an existing chain is refused."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        await (lang_dir / "B.md").symlink_to("A.md", target_is_directory=False)

        pointed = await _mod._create_redirect_symlinks(  # noqa: SLF001
            wiki_dir, lang_dir, "A", "B"
        )

        assert pointed is False
        assert not await (lang_dir / "A.md").is_symlink()

    @pytest.mark.anyio
    async def test_mirror_is_refused_over_a_looping_language_link(
        self, tmp_path: PathLike[str]
    ) -> None:
        """The mirror never points into a chain that already loops."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        await (lang_dir / "A.md").symlink_to("A.md", target_is_directory=False)

        pointed = await _mod._point_symlink(  # noqa: SLF001
            wiki_dir, "A.md", "eng/A.md"
        )

        assert pointed is False
        assert not await (wiki_dir / "A.md").is_symlink()

    @pytest.mark.anyio
    async def test_short_chain_is_followed(self, tmp_path: PathLike[str]) -> None:
        """A chain that ends at a real file is a legitimate target."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        await (lang_dir / "real.md").write_text("content", encoding="UTF-8")
        await (lang_dir / "hop.md").symlink_to("real.md", target_is_directory=False)

        pointed = await _mod._point_symlink(  # noqa: SLF001
            lang_dir, "start.md", "hop.md"
        )

        assert pointed is True
        assert await (lang_dir / "start.md").is_symlink()

    @pytest.mark.anyio
    async def test_long_chain_is_refused(self, tmp_path: PathLike[str]) -> None:
        """A chain longer than the hop budget is not extended."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        for index in range(45):
            await (lang_dir / f"hop{index}.md").symlink_to(
                f"hop{index + 1}.md" if index < 44 else "missing.md",
                target_is_directory=False,
            )

        pointed = await _mod._point_symlink(  # noqa: SLF001
            lang_dir, "start.md", "hop0.md"
        )

        assert pointed is False
        assert not await (lang_dir / "start.md").is_symlink()

    @pytest.mark.anyio
    async def test_correct_link_is_left_untouched(
        self, tmp_path: PathLike[str]
    ) -> None:
        """An already-correct link is not unlinked and recreated."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        link = lang_dir / "kept.md"
        await link.symlink_to("target.md", target_is_directory=False)
        before = await link.lstat()

        pointed = await _mod._point_symlink(  # noqa: SLF001
            lang_dir, "kept.md", "target.md"
        )

        assert pointed is True
        assert str(await link.readlink()) == "target.md"
        after = await link.lstat()
        assert (after.st_ino, after.st_mtime_ns) == (before.st_ino, before.st_mtime_ns)

    @pytest.mark.anyio
    async def test_retarget_leaves_no_temporary_link(
        self, tmp_path: PathLike[str]
    ) -> None:
        """A retarget moves the new link into place and leaves no residue."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        link = lang_dir / "redirect.md"
        await link.symlink_to("old.md", target_is_directory=False)

        pointed = await _mod._point_symlink(  # noqa: SLF001
            lang_dir, "redirect.md", "new.md"
        )

        assert pointed is True
        assert str(await link.readlink()) == "new.md"
        assert os.listdir(os.fspath(lang_dir)) == ["redirect.md"]

    @pytest.mark.anyio
    async def test_cycle_through_a_symlinked_directory_is_refused(
        self, tmp_path: PathLike[str]
    ) -> None:
        """Two spellings that reach one directory through a link fold together."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        await (wiki_dir / "alias").symlink_to("eng", target_is_directory=True)

        pointed = await _mod._point_symlink(  # noqa: SLF001
            lang_dir, "A.md", "../alias/A.md"
        )

        assert pointed is False
        assert not await (lang_dir / "A.md").is_symlink()

    @pytest.mark.anyio
    async def test_real_file_skip_is_logged(
        self, tmp_path: PathLike[str], caplog: pytest.LogCaptureFixture
    ) -> None:
        """A real file owning the name is named in the log, not just counted."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        await (lang_dir / "kept.md").write_text("content", encoding="UTF-8")

        with caplog.at_level(logging.WARNING):
            pointed = await _mod._point_symlink(  # noqa: SLF001
                lang_dir, "kept.md", "target.md"
            )

        assert pointed is False
        assert "leaving real file in place" in caplog.text
