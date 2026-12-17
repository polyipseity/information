"""Tests for scripts.convert_wiki.reprocess."""

import json
from collections.abc import AsyncIterator
from os import PathLike, fspath, listdir

import json5
import pytest
from anyio import Path as AnyioPath

from scripts.convert_wiki import config
from scripts.convert_wiki.reprocess import apply as reprocess_apply
from scripts.convert_wiki.reprocess.apply import apply_reprocess_plan
from scripts.convert_wiki.reprocess.plan import (
    _compute_stem_migrations,
    plan_reprocess,
)
from scripts.convert_wiki.types import (
    _ReprocessRequest,
    _SymlinkActionKind,
)

"""Public API of this test module (empty: no symbols are exported)."""
__all__ = ()

"""Directory of snapshot input and expected files."""


class TestPlanReprocess:
    """Pure planning tests."""

    def test_stem_migration_from_mapping_change(self) -> None:
        """Mapping changes should produce stem migrations."""
        migrations = _compute_stem_migrations(
            ["Modern physics"],
            base_map={"Modern physics": "modern physics"},
            effective_map={"Modern physics": "Modern physics"},
        )
        assert len(migrations) == 1
        assert migrations[0].old_stem == "modern physics"
        assert migrations[0].new_stem == "Modern physics"

    @pytest.mark.anyio
    async def test_plan_article_rename_no_false_conflict_on_case_only(
        self, tmp_path: PathLike[str]
    ) -> None:
        """Case-only renames should not raise when only wrong casing exists on disk."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        await (lang_dir / "modern physics.md").write_text(
            "# modern physics\n", encoding="UTF-8"
        )
        map_path = wiki_dir / "map.jsonc"
        await map_path.write_text("{}\n", encoding="UTF-8")

        plan = await plan_reprocess(
            _ReprocessRequest(
                mappings={"Modern physics": "Modern physics"},
                articles=("modern physics",),
                update_links=False,
                dry_run=True,
                wiki_dir=wiki_dir,
                cache_path=wiki_dir / "cache.json",
                name_map_path=map_path,
            ),
            base_map={"Modern physics": "modern physics"},
        )

        assert len(plan.rename_actions) == 1
        assert plan.rename_actions[0].new_stem == "Modern physics"

    @pytest.mark.anyio
    async def test_plan_rewrite_targets_scoped(
        self,
        tmp_path: PathLike[str],
    ) -> None:
        """Listed articles should be rewrite targets without --update-links."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        article = lang_dir / "modern physics.md"
        await article.write_text("# modern physics\n", encoding="UTF-8")
        other = lang_dir / "other.md"
        await other.write_text("[x](modern%20physics.md)\n", encoding="UTF-8")

        plan = await plan_reprocess(
            _ReprocessRequest(
                mappings={"Modern physics": "Modern physics"},
                articles=("modern physics",),
                update_links=False,
                dry_run=True,
                wiki_dir=wiki_dir,
                cache_path=wiki_dir / "cache.json",
                name_map_path=wiki_dir / "map.jsonc",
            ),
            base_map={"Modern physics": "modern physics"},
        )

        assert lang_dir / "Modern physics.md" in plan.rewrite_targets
        assert other not in plan.rewrite_targets


class TestApplyReprocess:
    """Filesystem apply tests."""

    @pytest.mark.anyio
    async def test_dry_run_no_writes(self, tmp_path: PathLike[str]) -> None:
        """Dry runs should not mutate files."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        article = lang_dir / "modern physics.md"
        await article.write_text("# modern physics\n", encoding="UTF-8")
        map_path = wiki_dir / "map.jsonc"
        await map_path.write_text(
            '{"Modern physics": "modern physics"}\n', encoding="UTF-8"
        )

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
        assert await map_path.read_text(encoding="UTF-8") == (
            '{"Modern physics": "modern physics"}\n'
        )

    @pytest.mark.anyio
    async def test_name_map_persisted(
        self, tmp_path: PathLike[str], monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """Apply should persist the effective name map."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        article = lang_dir / "modern physics.md"
        await article.write_text("# modern physics\n", encoding="UTF-8")
        map_path = wiki_dir / "map.jsonc"
        await map_path.write_text("{}\n", encoding="UTF-8")

        calls: list[int] = []
        monkeypatch.setattr(config, "_load_names_map", lambda: calls.append(1) or {})

        request = _ReprocessRequest(
            mappings={"Modern physics": "Modern physics"},
            articles=(),
            update_links=False,
            dry_run=False,
            wiki_dir=wiki_dir,
            cache_path=wiki_dir / "cache.json",
            name_map_path=map_path,
        )
        plan = await plan_reprocess(request, base_map={})
        await apply_reprocess_plan(plan, dry_run=False)

        saved = json5.loads(await map_path.read_text(encoding="UTF-8"))
        assert saved["Modern physics"] == "Modern physics"
        assert calls == [], "the reload must not reach disk"

    @pytest.mark.anyio
    async def test_apply_symlink_created(self, tmp_path: PathLike[str]) -> None:
        """Redirect cache entries should create symlinks when stems differ."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        target = lang_dir / "new title.md"
        await target.write_text("# new title\n", encoding="UTF-8")
        cache_path = wiki_dir / "cache.json"
        await cache_path.write_text(
            json.dumps(
                {
                    "old title": {
                        "to": "New title",
                        "tofragment": "",
                        "cached_at": "2099-01-01T00:00:00+00:00",
                    }
                }
            ),
            encoding="UTF-8",
        )
        map_path = wiki_dir / "map.jsonc"
        names_map = {"Old title": "old title", "New title": "new title"}
        await map_path.write_text(json.dumps(names_map), encoding="UTF-8")

        request = _ReprocessRequest(
            mappings={},
            articles=(),
            update_links=False,
            dry_run=False,
            wiki_dir=wiki_dir,
            cache_path=cache_path,
            name_map_path=map_path,
        )
        plan = await plan_reprocess(request, base_map=names_map)
        create_actions = [
            action
            for action in plan.symlink_actions
            if action.kind == _SymlinkActionKind.CREATE
        ]
        assert create_actions
        await apply_reprocess_plan(plan, dry_run=False)
        symlink = lang_dir / "old title.md"
        assert await symlink.is_symlink()
        assert str(await symlink.readlink()) == "new title.md"


class TestReprocessJumpUpGuard:
    """Citation UI titles must not drive redirect symlink planning."""

    @pytest.mark.anyio
    async def test_reprocess_does_not_create_jump_up_symlink(
        self, tmp_path: PathLike[str]
    ) -> None:
        """Jump up cache pollution must not create redirect symlinks."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        cache_path = wiki_dir / "cache.json"
        await cache_path.write_text(
            json.dumps(
                {
                    "Jump up": {
                        "to": "Jump Up",
                        "tofragment": "",
                        "cached_at": "2099-01-01T00:00:00+00:00",
                    }
                }
            ),
            encoding="UTF-8",
        )
        map_path = wiki_dir / "map.jsonc"
        await map_path.write_text("{}\n", encoding="UTF-8")

        plan = await plan_reprocess(
            _ReprocessRequest(
                mappings={},
                articles=(),
                update_links=False,
                dry_run=True,
                wiki_dir=wiki_dir,
                cache_path=cache_path,
                name_map_path=map_path,
            ),
            base_map={},
        )
        assert not any(action.from_stem == "jump up" for action in plan.symlink_actions)


class TestColonTitleReprocess:
    """A mapped title whose text contains ``:`` must reach every link.

    ``_encode_fragment`` drops ``:``, so an anchor never spells its key, and
    ``_fix_stem`` maps ``:`` to ``_``, so a stem never spells one either.
    Both are resolved through the effective name map instead of guessed at.
    """

    @staticmethod
    async def _make_wiki(tmp_path: PathLike[str]) -> tuple[AnyioPath, AnyioPath]:
        """Build a wiki with a colon section, a colon article, and one reader."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        await (lang_dir / "A_ b.md").write_text("# A: b\n", encoding="UTF-8")
        await (lang_dir / "evidence.md").write_text(
            "# Evidence\n"
            "\n"
            "## A: b\n"
            "\n"
            "See [self](#A%20b), [page](A%5F%20b.md), and\n"
            "[section](A%5F%20b.md#A%20b).\n",
            encoding="UTF-8",
        )
        await (wiki_dir / "map.jsonc").write_text("{}\n", encoding="UTF-8")
        return wiki_dir, lang_dir

    @pytest.mark.anyio
    async def test_mapping_rewrites_anchors_and_stems(
        self, tmp_path: PathLike[str]
    ) -> None:
        """A case-only colon mapping rewrites the anchor and the link stems."""
        wiki_dir, lang_dir = await self._make_wiki(tmp_path)

        plan = await plan_reprocess(
            _ReprocessRequest(
                mappings={"A: b": "a: b"},
                articles=("evidence",),
                update_links=False,
                dry_run=False,
                wiki_dir=wiki_dir,
                cache_path=wiki_dir / "cache.json",
                name_map_path=wiki_dir / "map.jsonc",
            ),
            base_map={},
        )

        assert plan.rename_actions == ()
        assert plan.base_map == {}
        report = await apply_reprocess_plan(plan, dry_run=False)
        assert report.articles_rewritten == 1
        assert await (lang_dir / "evidence.md").read_text(encoding="UTF-8") == (
            "# Evidence\n"
            "\n"
            "## a: b\n"
            "\n"
            "See [self](#a%20b), [page](a%5F%20b.md), and\n"
            "[section](a%5F%20b.md#a%20b).\n"
        )

    @pytest.mark.anyio
    async def test_article_already_at_its_final_name_is_rewritten(
        self, tmp_path: PathLike[str]
    ) -> None:
        """Typing the raw title resolves to the sanitised note already on disk."""
        wiki_dir, lang_dir = await self._make_wiki(tmp_path)

        plan = await plan_reprocess(
            _ReprocessRequest(
                mappings={"A: b": "a: b"},
                articles=("A: b",),
                update_links=False,
                dry_run=False,
                wiki_dir=wiki_dir,
                cache_path=wiki_dir / "cache.json",
                name_map_path=wiki_dir / "map.jsonc",
            ),
            base_map={},
        )

        assert plan.rename_actions == ()
        assert list(plan.heading_updates.values()) == ["a: b"]
        await apply_reprocess_plan(plan, dry_run=False)
        assert await (lang_dir / "A_ b.md").read_text(encoding="UTF-8") == ("# a: b\n")


class TestApplyFailureLeavesAReplannableState:
    """A failed apply must leave a state a second plan can finish."""

    @pytest.mark.anyio
    async def test_failed_rename_leaves_the_map_unchanged(
        self, tmp_path: PathLike[str], monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """The map is written last, so a rename that fails writes nothing."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        await (lang_dir / "modern physics.md").write_text(
            "# modern physics\n", encoding="UTF-8"
        )
        map_path = wiki_dir / "map.jsonc"
        original = '{"Modern physics": "modern physics"}\n'
        await map_path.write_text(original, encoding="UTF-8")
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
        assert len(plan.rename_actions) == 1

        async def _fail(*_args: object, **_kwargs: object) -> bool:
            """Stand in for a rename the filesystem refuses."""
            msg = "simulated rename failure"
            raise OSError(msg)

        monkeypatch.setattr("scripts.convert_wiki.reprocess.apply._apply_rename", _fail)

        with pytest.raises(OSError, match="simulated rename failure"):
            await apply_reprocess_plan(plan, dry_run=False)

        assert await map_path.read_text(encoding="UTF-8") == original
        # The map on disk still knows the rename, so re-planning finishes it.
        replanned = await plan_reprocess(
            request,
            base_map=json5.loads(await map_path.read_text(encoding="UTF-8")),
        )
        assert len(replanned.rename_actions) == 1

    @pytest.mark.anyio
    async def test_partial_apply_replans_only_the_work_left(
        self, tmp_path: PathLike[str], monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """A run that renames one article and fails on the next is re-plannable."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        await (lang_dir / "modern physics.md").write_text(
            "# modern physics\n", encoding="UTF-8"
        )
        await (lang_dir / "old topic.md").write_text("# old topic\n", encoding="UTF-8")
        map_path = wiki_dir / "map.jsonc"
        original = '{"Modern physics": "modern physics", "Old topic": "old topic"}\n'
        await map_path.write_text(original, encoding="UTF-8")
        request = _ReprocessRequest(
            mappings={
                "Modern physics": "modern-physics-note",
                "Old topic": "old-topic-note",
            },
            articles=("modern physics", "old topic"),
            update_links=False,
            dry_run=False,
            wiki_dir=wiki_dir,
            cache_path=wiki_dir / "cache.json",
            name_map_path=map_path,
        )

        plan = await plan_reprocess(
            request,
            base_map={"Modern physics": "modern physics", "Old topic": "old topic"},
        )
        assert [action.old_stem for action in plan.rename_actions] == [
            "modern physics",
            "old topic",
        ]

        real_apply_rename = reprocess_apply._apply_rename
        attempts: list[str] = []

        async def _fail_on_the_second(
            wiki_dir: AnyioPath,
            *,
            lang_dir_name: str,
            old_stem: str,
            new_stem: str,
        ) -> bool:
            """Rename the first article for real, then refuse the next one."""
            attempts.append(old_stem)
            if len(attempts) == 2:
                msg = "simulated rename failure"
                raise OSError(msg)
            return await real_apply_rename(
                wiki_dir,
                lang_dir_name=lang_dir_name,
                old_stem=old_stem,
                new_stem=new_stem,
            )

        monkeypatch.setattr(reprocess_apply, "_apply_rename", _fail_on_the_second)

        with pytest.raises(OSError, match="simulated rename failure"):
            await apply_reprocess_plan(plan, dry_run=False)

        assert await (lang_dir / "modern-physics-note.md").is_file()
        assert not await (lang_dir / "modern physics.md").exists()
        # The rename went through its temporary and left none behind.
        assert not [name for name in listdir(fspath(lang_dir)) if name.endswith("~")]
        assert await (lang_dir / "old topic.md").is_file()
        assert not await (lang_dir / "old-topic-note.md").exists()
        # Nothing recorded the moves, so a second pass names only the leftover.
        assert await map_path.read_text(encoding="UTF-8") == original
        replanned = await plan_reprocess(
            request,
            base_map=json5.loads(await map_path.read_text(encoding="UTF-8")),
        )
        assert [
            (action.lang_dir_name, action.old_stem, action.new_stem)
            for action in replanned.rename_actions
        ] == [("eng", "old topic", "old-topic-note")]

    @pytest.mark.anyio
    async def test_rename_refuses_to_overwrite_a_new_file(
        self, tmp_path: PathLike[str]
    ) -> None:
        """A file created after planning is never silently replaced."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        article = lang_dir / "modern physics.md"
        await article.write_text("# modern physics\n", encoding="UTF-8")
        await (wiki_dir / "map.jsonc").write_text("{}\n", encoding="UTF-8")
        request = _ReprocessRequest(
            mappings={"Modern physics": "modern physics 2"},
            articles=("modern physics",),
            update_links=False,
            dry_run=False,
            wiki_dir=wiki_dir,
            cache_path=wiki_dir / "cache.json",
            name_map_path=wiki_dir / "map.jsonc",
        )

        plan = await plan_reprocess(
            request,
            base_map={"Modern physics": "modern physics"},
        )
        assert plan.rename_actions[0].new_stem == "modern physics 2"
        target = lang_dir / "modern physics 2.md"
        await target.write_text("# a note written after planning\n", encoding="UTF-8")

        with pytest.raises(FileExistsError, match="rename target already exists"):
            await apply_reprocess_plan(plan, dry_run=False)

        assert await target.read_text(encoding="UTF-8") == (
            "# a note written after planning\n"
        )
        assert await article.read_text(encoding="UTF-8") == "# modern physics\n"

    @pytest.mark.anyio
    async def test_case_only_rename_leaves_target_under_new_case(
        self, tmp_path: PathLike[str]
    ) -> None:
        """Applying a case-only rename leaves the note under the new case."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        await (lang_dir / "modern physics.md").write_text(
            "# modern physics\n", encoding="UTF-8"
        )
        map_path = wiki_dir / "map.jsonc"
        await map_path.write_text(
            '{"Modern physics": "modern physics"}\n', encoding="UTF-8"
        )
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
        assert [
            (action.old_stem, action.new_stem) for action in plan.rename_actions
        ] == [("modern physics", "Modern physics")]

        await apply_reprocess_plan(plan, dry_run=False)

        assert listdir(fspath(lang_dir)) == ["Modern physics.md"]
        assert (
            await (lang_dir / "Modern physics.md").read_text(encoding="UTF-8")
            == "# Modern physics\n"
        )

    @pytest.mark.anyio
    async def test_case_only_rename_refuses_case_colliding_real_file(
        self, tmp_path: PathLike[str], monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """A real file colliding only by case blocks the rename."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        source = lang_dir / "archive note.md"
        await source.write_text("# archive note\n", encoding="UTF-8")
        real_iterdir = AnyioPath.iterdir

        async def fake_iterdir(self: AnyioPath) -> AsyncIterator[AnyioPath]:
            """Simulate a case-sensitive directory holding a sibling."""
            if self == lang_dir:
                yield source
                yield lang_dir / "ARCHIVE NOTE.md"
                return
            async for entry in real_iterdir(self):
                yield entry

        monkeypatch.setattr(AnyioPath, "iterdir", fake_iterdir)

        with pytest.raises(FileExistsError, match="rename target already exists"):
            await reprocess_apply._apply_rename(
                wiki_dir,
                lang_dir_name="eng",
                old_stem="archive note",
                new_stem="Archive note",
            )

        assert await source.read_text(encoding="UTF-8") == "# archive note\n"
        assert listdir(fspath(lang_dir)) == ["archive note.md"]


class TestReprocessReportCounts:
    """Every action is counted once, and only under what actually happened."""

    @pytest.mark.anyio
    async def test_failed_symlink_write_is_skipped_not_created(
        self, tmp_path: PathLike[str], monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """A CREATE whose write fails counts as skipped, never as created."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        await (lang_dir / "new title.md").write_text("# new title\n", encoding="UTF-8")
        await (wiki_dir / "cache.json").write_text(
            json.dumps(
                {
                    "old title": {
                        "to": "New title",
                        "tofragment": "",
                        "cached_at": "2099-01-01T00:00:00+00:00",
                    }
                }
            ),
            encoding="UTF-8",
        )
        map_path = wiki_dir / "map.jsonc"
        names_map = {"Old title": "old title", "New title": "new title"}
        await map_path.write_text(json.dumps(names_map), encoding="UTF-8")
        request = _ReprocessRequest(
            mappings={},
            articles=(),
            update_links=False,
            dry_run=False,
            wiki_dir=wiki_dir,
            cache_path=wiki_dir / "cache.json",
            name_map_path=map_path,
        )

        plan = await plan_reprocess(request, base_map=names_map)
        assert [action.kind for action in plan.symlink_actions] == [
            _SymlinkActionKind.CREATE
        ]

        async def _refuse(*_args: object, **_kwargs: object) -> bool:
            """Stand in for a write the occupied name refuses."""
            return False

        monkeypatch.setattr(
            "scripts.convert_wiki.reprocess.apply._create_redirect_symlinks", _refuse
        )
        report = await apply_reprocess_plan(plan, dry_run=False)

        assert report.symlinks_created == 0
        assert report.symlinks_retargeted == 0
        assert report.symlinks_skipped == 1

    @pytest.mark.anyio
    async def test_listed_article_without_a_heading_change_is_not_a_corpus_update(
        self, tmp_path: PathLike[str]
    ) -> None:
        """A listed --article is not a corpus update just because its links move."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        await (lang_dir / "modern physics.md").write_text(
            "# Modern physics\n\nSee [o](old%20title.md).\n", encoding="UTF-8"
        )
        await (lang_dir / "old title.md").write_text("# Old title\n", encoding="UTF-8")
        await (wiki_dir / "map.jsonc").write_text("{}\n", encoding="UTF-8")
        request = _ReprocessRequest(
            mappings={"Old title": "Old title"},
            articles=("modern physics",),
            update_links=False,
            dry_run=True,
            wiki_dir=wiki_dir,
            cache_path=wiki_dir / "cache.json",
            name_map_path=wiki_dir / "map.jsonc",
        )

        plan = await plan_reprocess(
            request,
            base_map={"Modern physics": "modern physics", "Old title": "old title"},
        )
        assert plan.heading_updates == {}
        report = await apply_reprocess_plan(plan, dry_run=True)

        assert report.articles_rewritten == 1
        assert report.links_updated_corpus == 0


class TestPlannedStemCollision:
    """Two redirects must never land on one stem unless they agree."""

    @pytest.mark.anyio
    async def test_duplicate_planned_stems_raise(self, tmp_path: PathLike[str]) -> None:
        """Planning refuses a collision instead of dropping one of the two."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        await (lang_dir / "alpha.md").symlink_to("Target.md", target_is_directory=False)
        await (lang_dir / "beta.md").symlink_to("Target.md", target_is_directory=False)
        await (wiki_dir / "map.jsonc").write_text("{}\n", encoding="UTF-8")

        with pytest.raises(ValueError, match="both plan the stem") as raised:
            await plan_reprocess(
                _ReprocessRequest(
                    mappings={"Alpha": "Same", "Beta": "Same"},
                    articles=(),
                    update_links=False,
                    dry_run=False,
                    wiki_dir=wiki_dir,
                    cache_path=wiki_dir / "cache.json",
                    name_map_path=wiki_dir / "map.jsonc",
                ),
                base_map={"Alpha": "alpha", "Beta": "beta"},
            )

        assert "'alpha'" in str(raised.value)
        assert "'beta'" in str(raised.value)

    @pytest.mark.anyio
    async def test_case_only_scanned_planned_stems_raise(
        self, tmp_path: PathLike[str]
    ) -> None:
        """Scanned symlinks planning case-only stems are rejected."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        await (lang_dir / "alpha.md").symlink_to("Target.md", target_is_directory=False)
        await (lang_dir / "beta.md").symlink_to("Target.md", target_is_directory=False)
        await (wiki_dir / "map.jsonc").write_text("{}\n", encoding="UTF-8")

        with pytest.raises(ValueError, match="both plan the stem") as raised:
            await plan_reprocess(
                _ReprocessRequest(
                    mappings={"Alpha": "Same", "Beta": "same"},
                    articles=(),
                    update_links=False,
                    dry_run=True,
                    wiki_dir=wiki_dir,
                    cache_path=wiki_dir / "cache.json",
                    name_map_path=wiki_dir / "map.jsonc",
                ),
                base_map={"Alpha": "alpha", "Beta": "beta"},
            )

        assert "'alpha'" in str(raised.value)
        assert "'beta'" in str(raised.value)

    @staticmethod
    async def _cache_two_redirects(
        wiki_dir: AnyioPath,
        *,
        foo_target: str,
        bar_target: str,
        foo_title: str = "Foo",
        bar_title: str = "Bar",
    ) -> None:
        """Write a cache whose two titles both resolve to the stem ``Same``."""
        await (wiki_dir / "eng").mkdir()
        await (wiki_dir / "cache.json").write_text(
            json.dumps(
                {
                    foo_title: {
                        "to": foo_target,
                        "tofragment": "",
                        "cached_at": "2099-01-01T00:00:00+00:00",
                    },
                    bar_title: {
                        "to": bar_target,
                        "tofragment": "",
                        "cached_at": "2099-01-01T00:00:00+00:00",
                    },
                }
            ),
            encoding="UTF-8",
        )
        await (wiki_dir / "map.jsonc").write_text("{}\n", encoding="UTF-8")

    @staticmethod
    def _request(wiki_dir: AnyioPath) -> _ReprocessRequest:
        """Build the redirect-cache-only reprocess request."""
        return _ReprocessRequest(
            mappings={},
            articles=(),
            update_links=False,
            dry_run=False,
            wiki_dir=wiki_dir,
            cache_path=wiki_dir / "cache.json",
            name_map_path=wiki_dir / "map.jsonc",
        )

    @pytest.mark.anyio
    async def test_two_titles_planning_one_stem_with_different_targets_raise(
        self, tmp_path: PathLike[str]
    ) -> None:
        """Two cache titles whose stems coincide need one target to be legal."""
        wiki_dir = AnyioPath(tmp_path)
        await self._cache_two_redirects(wiki_dir, foo_target="Alpha", bar_target="Beta")

        with pytest.raises(ValueError, match="plan one stem") as raised:
            await plan_reprocess(
                self._request(wiki_dir),
                base_map={
                    "Foo": "Same",
                    "Bar": "Same",
                    "Alpha": "alpha",
                    "Beta": "beta",
                },
            )

        assert "'Foo'" in str(raised.value)
        assert "'Bar'" in str(raised.value)
        assert "'alpha'" in str(raised.value)
        assert "'beta'" in str(raised.value)

    @pytest.mark.anyio
    async def test_two_titles_planning_one_stem_with_one_target_plan_one_write(
        self, tmp_path: PathLike[str]
    ) -> None:
        """Identical duplicate redirects stay legal and are written once."""
        wiki_dir = AnyioPath(tmp_path)
        await self._cache_two_redirects(
            wiki_dir, foo_target="Alpha", bar_target="Alpha"
        )

        plan = await plan_reprocess(
            self._request(wiki_dir),
            base_map={"Foo": "Same", "Bar": "Same", "Alpha": "alpha"},
        )
        created = [
            (action.from_stem, action.to_stem)
            for action in plan.symlink_actions
            if action.kind == _SymlinkActionKind.CREATE
        ]

        assert created == [("Same", "alpha")]
        report = await apply_reprocess_plan(plan, dry_run=True)
        assert report.symlinks_created == 1

    @pytest.mark.anyio
    async def test_case_only_titles_plan_one_stem_with_different_targets_raise(
        self, tmp_path: PathLike[str]
    ) -> None:
        """Case-only stems need one target to be legal."""
        wiki_dir = AnyioPath(tmp_path)
        await self._cache_two_redirects(
            wiki_dir,
            foo_target="Alpha",
            bar_target="Beta",
            foo_title="FOO",
            bar_title="foo",
        )

        with pytest.raises(ValueError, match="plan one stem") as raised:
            await plan_reprocess(self._request(wiki_dir), base_map={})

        assert "'FOO'" in str(raised.value)
        assert "'foo'" in str(raised.value)
        assert "'alpha'" in str(raised.value)
        assert "'beta'" in str(raised.value)

    @pytest.mark.anyio
    async def test_case_only_titles_plan_one_stem_with_one_target_plan_one_write(
        self, tmp_path: PathLike[str]
    ) -> None:
        """Identical targets across case-only stems stay idempotent."""
        wiki_dir = AnyioPath(tmp_path)
        await self._cache_two_redirects(
            wiki_dir,
            foo_target="Alpha",
            bar_target="Alpha",
            foo_title="FOO",
            bar_title="foo",
        )

        plan = await plan_reprocess(self._request(wiki_dir), base_map={})
        created = [
            (action.from_stem, action.to_stem)
            for action in plan.symlink_actions
            if action.kind == _SymlinkActionKind.CREATE
        ]

        assert created == [("FOO", "alpha")]
        report = await apply_reprocess_plan(plan, dry_run=True)
        assert report.symlinks_created == 1


class TestFoldedRemoveRedirect:
    """Folded-equal cache titles remove the on-disk spelling they matched."""

    @pytest.mark.anyio
    async def test_folded_remove_unlinks_stored_case_symlink(
        self, tmp_path: PathLike[str]
    ) -> None:
        """A cache title spelled ALPHA removes the symlink stored as alpha.md."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        await (lang_dir / "alpha.md").symlink_to("Target.md", target_is_directory=False)
        await (wiki_dir / "cache.json").write_text(
            json.dumps(
                {
                    "ALPHA": {
                        "to": "ALPHA",
                        "tofragment": "",
                        "cached_at": "2099-01-01T00:00:00+00:00",
                    }
                }
            ),
            encoding="UTF-8",
        )
        await (wiki_dir / "map.jsonc").write_text("{}\n", encoding="UTF-8")
        request = _ReprocessRequest(
            mappings={},
            articles=(),
            update_links=False,
            dry_run=True,
            wiki_dir=wiki_dir,
            cache_path=wiki_dir / "cache.json",
            name_map_path=wiki_dir / "map.jsonc",
        )

        plan = await plan_reprocess(request, base_map={})
        assert [(action.kind, action.from_stem) for action in plan.symlink_actions] == [
            (_SymlinkActionKind.REMOVE, "alpha")
        ]

        dry_report = await apply_reprocess_plan(plan, dry_run=True)
        apply_report = await apply_reprocess_plan(plan, dry_run=False)

        assert dry_report.symlinks_removed == apply_report.symlinks_removed == 1
        assert not await (lang_dir / "alpha.md").is_symlink()

    @pytest.mark.anyio
    async def test_folded_duplicate_self_redirects_plan_one_remove(
        self, tmp_path: PathLike[str]
    ) -> None:
        """Two self-redirect titles folding to one key plan one REMOVE action."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        await (lang_dir / "alpha.md").symlink_to("Target.md", target_is_directory=False)
        cache = {
            title: {
                "to": title,
                "tofragment": "",
                "cached_at": "2099-01-01T00:00:00+00:00",
            }
            for title in ("ALPHA", "alpha")
        }
        await (wiki_dir / "cache.json").write_text(json.dumps(cache), encoding="UTF-8")
        await (wiki_dir / "map.jsonc").write_text("{}\n", encoding="UTF-8")

        plan = await plan_reprocess(
            _ReprocessRequest(
                mappings={},
                articles=(),
                update_links=False,
                dry_run=True,
                wiki_dir=wiki_dir,
                cache_path=wiki_dir / "cache.json",
                name_map_path=wiki_dir / "map.jsonc",
            ),
            base_map={},
        )

        assert [(action.kind, action.from_stem) for action in plan.symlink_actions] == [
            (_SymlinkActionKind.REMOVE, "alpha")
        ]


class TestRenameTargetCollisions:
    """Rename targets must not fold onto each other before anything moves."""

    @pytest.mark.anyio
    async def test_folded_equal_rename_targets_raise(
        self, tmp_path: PathLike[str]
    ) -> None:
        """Two articles renaming to targets folding equal are refused."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        await (lang_dir / "alpha.md").write_text("# alpha\n", encoding="UTF-8")
        await (lang_dir / "beta.md").write_text("# beta\n", encoding="UTF-8")
        await (wiki_dir / "map.jsonc").write_text("{}\n", encoding="UTF-8")

        with pytest.raises(ValueError, match="collide") as raised:
            await plan_reprocess(
                _ReprocessRequest(
                    mappings={"Alpha": "Same", "Beta": "same"},
                    articles=("alpha", "beta"),
                    update_links=False,
                    dry_run=False,
                    wiki_dir=wiki_dir,
                    cache_path=wiki_dir / "cache.json",
                    name_map_path=wiki_dir / "map.jsonc",
                ),
                base_map={"Alpha": "alpha", "Beta": "beta"},
            )

        assert "'alpha'" in str(raised.value)
        assert "'beta'" in str(raised.value)
        assert await (lang_dir / "alpha.md").read_text(encoding="UTF-8") == "# alpha\n"
        assert await (lang_dir / "beta.md").read_text(encoding="UTF-8") == "# beta\n"

    @pytest.mark.anyio
    async def test_rename_target_folding_real_sibling_raises_in_planning(
        self, tmp_path: PathLike[str], monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """A folded-equal real sibling blocks the rename before apply."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        source = lang_dir / "archive note.md"
        await source.write_text("# archive note\n", encoding="UTF-8")
        await (wiki_dir / "map.jsonc").write_text("{}\n", encoding="UTF-8")
        real_iterdir = AnyioPath.iterdir

        async def fake_iterdir(self: AnyioPath) -> AsyncIterator[AnyioPath]:
            """Simulate a case-sensitive directory holding a folded sibling."""
            if self == lang_dir:
                yield source
                yield lang_dir / "ARCHIVE NOTE.md"
                return
            async for entry in real_iterdir(self):
                yield entry

        monkeypatch.setattr(AnyioPath, "iterdir", fake_iterdir)

        with pytest.raises(FileExistsError, match="rename target already exists"):
            await plan_reprocess(
                _ReprocessRequest(
                    mappings={"Archive note": "Archive note"},
                    articles=("archive note",),
                    update_links=False,
                    dry_run=False,
                    wiki_dir=wiki_dir,
                    cache_path=wiki_dir / "cache.json",
                    name_map_path=wiki_dir / "map.jsonc",
                ),
                base_map={"Archive note": "archive note"},
            )

        assert await source.read_text(encoding="UTF-8") == "# archive note\n"

    @pytest.mark.anyio
    async def test_rename_target_colliding_with_other_article_stem_raises(
        self, tmp_path: PathLike[str]
    ) -> None:
        """A rename target folding onto another article's stem is refused."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        await (lang_dir / "alpha.md").write_text("# alpha\n", encoding="UTF-8")
        await (lang_dir / "beta.md").write_text("# beta\n", encoding="UTF-8")
        await (wiki_dir / "map.jsonc").write_text("{}\n", encoding="UTF-8")

        with pytest.raises(ValueError, match="collide") as raised:
            await plan_reprocess(
                _ReprocessRequest(
                    mappings={"Alpha": "beta"},
                    articles=("alpha", "beta"),
                    update_links=False,
                    dry_run=False,
                    wiki_dir=wiki_dir,
                    cache_path=wiki_dir / "cache.json",
                    name_map_path=wiki_dir / "map.jsonc",
                ),
                base_map={"Alpha": "alpha", "Beta": "beta"},
            )

        assert "'alpha'" in str(raised.value)
        assert "'beta'" in str(raised.value)


class TestCollidingNameMap:
    """A name map that two titles claim differently stops the run early."""

    @pytest.mark.anyio
    async def test_planning_refuses_a_collision(self, tmp_path: PathLike[str]) -> None:
        """A collision raises while planning, before any action is decided."""
        wiki_dir = AnyioPath(tmp_path)
        lang_dir = wiki_dir / "eng"
        await lang_dir.mkdir()
        await (wiki_dir / "map.jsonc").write_text("{}\n", encoding="UTF-8")

        with pytest.raises(ValueError, match="name map collision"):
            await plan_reprocess(
                _ReprocessRequest(
                    mappings={"A: b": "x", "A b": "y"},
                    articles=(),
                    update_links=False,
                    dry_run=True,
                    wiki_dir=wiki_dir,
                    cache_path=wiki_dir / "cache.json",
                    name_map_path=wiki_dir / "map.jsonc",
                ),
                base_map={},
            )
