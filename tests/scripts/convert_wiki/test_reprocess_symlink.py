"""Tests for scripts.convert_wiki.reprocess."""

from dataclasses import replace
from os import PathLike

import pytest
from anyio import Path as AnyioPath

from scripts.convert_wiki.reprocess.apply import apply_reprocess_plan
from scripts.convert_wiki.reprocess.plan import (
    plan_reprocess,
)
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
