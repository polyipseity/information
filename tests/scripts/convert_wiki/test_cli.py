"""Tests for ``scripts.convert_wiki.cli``.

Covers argument parsing, the ``main`` entry point in various modes, and
error handling.
"""

from __future__ import annotations

import argparse
from os import PathLike
from pathlib import Path
from sys import stderr
from unittest.mock import AsyncMock, patch

import pytest
from anyio import Path as AnyioPath
from pyarchivist import ArchiveError, ArchiveResult

from scripts.convert_wiki import config as _cfg
from scripts.convert_wiki import pipeline
from scripts.convert_wiki.cli import build_parser, main
from scripts.convert_wiki.reconcile import _ReconcileReport
from scripts.convert_wiki.types import _ReprocessReport

"""Public API of this test module (empty: no symbols are exported)."""
__all__ = ()

# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------


@pytest.fixture
def minimal_html() -> str:
    """Return a minimal Wikipedia-style HTML snippet."""
    return "<html><body><p>Hello world</p></body></html>"


@pytest.fixture
def expected_markdown() -> str:
    """Expected Markdown output from converting *minimal_html*."""
    return "Hello world"


@pytest.fixture
def parser() -> argparse.ArgumentParser:
    """Return the real CLI parser."""
    return build_parser()


# ---------------------------------------------------------------------------
# Side-effect replacements
# ---------------------------------------------------------------------------


def _forbidden(*_args: object, **_kwargs: object) -> object:
    """Fail the test if a side effect that ``--dry-run`` forbids ever runs."""
    msg = "this side effect must not run under --dry-run"
    raise AssertionError(msg)


async def _archive_with_errors(*_args: object, **_kwargs: object) -> ArchiveResult:
    """Return an archive result in which every media item failed."""
    return ArchiveResult(
        downloaded=0,
        skipped=0,
        errors=(ArchiveError(phase="fetch", title="File:X.svg", message="boom"),),
    )


# ---------------------------------------------------------------------------
# Argument parsing tests
# ---------------------------------------------------------------------------


class TestArgumentParsing:
    """Verify argparse correctly parses CLI arguments."""

    def test_output_mode_stderr(self, parser: argparse.ArgumentParser) -> None:
        """--output-mode stderr should be recognised."""
        args = parser.parse_args(["--output-mode", "stderr"])
        assert args.output_mode == "stderr"

    def test_output_mode_append_with_file(
        self, parser: argparse.ArgumentParser
    ) -> None:
        """Append mode with a valid output file."""
        args = parser.parse_args(["-m", "append", "-f", "/tmp/out.md"])
        assert args.output_mode == "append"
        assert args.output_file == Path("/tmp/out.md")

    def test_invalid_output_mode(self, parser: argparse.ArgumentParser) -> None:
        """An invalid output mode should be rejected."""
        with pytest.raises(SystemExit):
            parser.parse_args(["-m", "invalid"])

    def test_input_file(self, parser: argparse.ArgumentParser) -> None:
        """--input-file should override the default stdin."""
        args = parser.parse_args(["-i", "/path/to/input.html"])
        assert args.input_file == Path("/path/to/input.html")

    def test_short_output_file(self, parser: argparse.ArgumentParser) -> None:
        """-f with short form should work."""
        args = parser.parse_args(["-f", "output.md"])
        assert args.output_file == Path("output.md")

    def test_dry_run_flag(self, parser: argparse.ArgumentParser) -> None:
        """--dry-run flag should be parsed."""
        args = parser.parse_args(["--dry-run"])
        assert args.dry_run is True

    def test_parser_accepts_repair_illegal_names(
        self, parser: argparse.ArgumentParser
    ) -> None:
        """--repair-illegal-names should be recognised by the real parser."""
        args = parser.parse_args(["--repair-illegal-names"])
        assert args.repair_illegal_names is True


# ---------------------------------------------------------------------------
# Main() entry point tests
# ---------------------------------------------------------------------------


class TestRunPipelinePatchTarget:
    """Pin that patching the CLI-bound run_pipeline prevents real transport."""

    @pytest.mark.anyio
    @patch("scripts.convert_wiki.cli.stdin", autospec=True)
    async def test_patched_run_pipeline_prevents_a_real_session(
        self,
        mock_stdin: AsyncMock,
        minimal_html: str,
        monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        """A patched pipeline must mean no HTTP client is ever built."""

        def _explode(*args: object, **kwargs: object) -> object:
            """Fail if the test reaches real transport construction."""
            msg = "a real transport was constructed"
            raise AssertionError(msg)

        mock_stdin.read.return_value = minimal_html
        monkeypatch.setattr("sys.argv", ["convert_wiki", "-m", "stdout"])

        async def _fake_run_pipeline(
            html: object, **kwargs: object
        ) -> tuple[str, set[str]]:
            """Return an empty pipeline result without network access."""
            return ("", set())

        monkeypatch.setattr(pipeline, "RetryClient", _explode)
        monkeypatch.setattr(
            "scripts.convert_wiki.cli.run_pipeline",
            _fake_run_pipeline,
        )

        await main()


class TestMainStdout:
    """Test ``main()`` with ``--output-mode stdout`` (no side effects)."""

    @pytest.mark.anyio
    @patch("scripts.convert_wiki.cli.stdin", autospec=True)
    async def test_stdout_output(
        self,
        mock_stdin: AsyncMock,
        minimal_html: str,
        expected_markdown: str,
        tmp_path: PathLike[str],
        monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        """Should print converted Markdown to stdout."""
        mock_stdin.read.return_value = minimal_html
        monkeypatch.setattr(
            "sys.argv",
            ["convert_wiki", "-m", "stdout"],
        )

        with (
            patch("scripts.convert_wiki.cli.print") as mock_print,
            patch("scripts.convert_wiki.cli.run_pipeline") as mock_run,
        ):
            mock_run.return_value = (expected_markdown, set())
            await main()

        mock_print.assert_called_once_with(expected_markdown)

    @pytest.mark.anyio
    @patch("scripts.convert_wiki.cli.stdin", autospec=True)
    async def test_stdout_with_no_refs(
        self,
        mock_stdin: AsyncMock,
        minimal_html: str,
        expected_markdown: str,
        monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        """--no-refs should be passed through to the pipeline."""
        mock_stdin.read.return_value = minimal_html
        monkeypatch.setattr("sys.argv", ["convert_wiki", "-m", "stdout", "--no-refs"])

        with patch("scripts.convert_wiki.cli.run_pipeline") as mock_run:
            mock_run.return_value = (expected_markdown, set())
            await main()

        mock_run.assert_called_once()
        _args, kwargs = mock_run.call_args
        assert kwargs.get("refs") is False


class TestMainStderr:
    """Test ``main()`` with ``--output-mode stderr``."""

    @pytest.mark.anyio
    @patch("scripts.convert_wiki.cli.stdin", autospec=True)
    async def test_stderr_output(
        self,
        mock_stdin: AsyncMock,
        minimal_html: str,
        expected_markdown: str,
        monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        """Should print converted Markdown to stderr."""
        mock_stdin.read.return_value = minimal_html
        monkeypatch.setattr("sys.argv", ["convert_wiki", "-m", "stderr"])

        with (
            patch("scripts.convert_wiki.cli.print") as mock_print,
            patch("scripts.convert_wiki.cli.run_pipeline") as mock_run,
        ):
            mock_run.return_value = (expected_markdown, set())
            await main()

        mock_print.assert_called_once_with(expected_markdown, file=stderr)


class TestMainAppend:
    """Test ``main()`` with ``--output-mode append``."""

    @pytest.mark.anyio
    async def test_append_to_file(
        self,
        minimal_html: str,
        expected_markdown: str,
        tmp_path: PathLike[str],
        monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        """Should append converted Markdown to the specified file."""
        out_file = AnyioPath(tmp_path) / "output.md"
        monkeypatch.setattr(
            "sys.argv",
            ["convert_wiki", "-m", "append", "-f", str(out_file)],
        )

        with (
            patch("scripts.convert_wiki.cli.stdin") as mock_stdin,
            patch("scripts.convert_wiki.cli.run_pipeline") as mock_run,
        ):
            mock_stdin.read.return_value = minimal_html
            mock_run.return_value = (expected_markdown, set())
            await main()

        content = await out_file.read_text()
        assert expected_markdown in content

    @pytest.mark.anyio
    async def test_dry_run_in_convert_mode_writes_nothing(
        self,
        minimal_html: str,
        expected_markdown: str,
        tmp_path: PathLike[str],
        monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        """--dry-run prints Markdown instead of archiving media or writing output."""
        out_file = AnyioPath(tmp_path) / "o.md"
        monkeypatch.setattr(
            "sys.argv",
            ["convert_wiki", "-m", "append", "-f", str(out_file), "--dry-run"],
        )

        with (
            patch("scripts.convert_wiki.cli.stdin") as mock_stdin,
            patch("scripts.convert_wiki.cli.run_pipeline") as mock_run,
            patch("scripts.convert_wiki.cli.pyarchivist_archive", _forbidden),
            patch("scripts.convert_wiki.cli.clip_copy", _forbidden),
            patch("scripts.convert_wiki.cli.print") as mock_print,
        ):
            mock_stdin.read.return_value = minimal_html
            mock_run.return_value = (
                expected_markdown,
                {"File:Modernphysicsfields.svg"},
            )
            await main()

        assert not Path(tmp_path, "o.md").exists()
        mock_print.assert_called_once_with(expected_markdown)

    @pytest.mark.anyio
    async def test_append_without_file_raises_error(
        self,
        monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        """Append mode without --output-file should raise SystemExit."""
        monkeypatch.setattr("sys.argv", ["convert_wiki", "-m", "append"])

        with pytest.raises(SystemExit):
            await main()

    @pytest.mark.anyio
    async def test_dry_run_append_without_file_does_not_raise(
        self,
        monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        """--dry-run -m append without -f must not demand a file the dry run never writes."""
        monkeypatch.setattr("sys.argv", ["convert_wiki", "-m", "append", "--dry-run"])

        with (
            patch("scripts.convert_wiki.cli.stdin") as mock_stdin,
            patch("scripts.convert_wiki.cli.run_pipeline") as mock_run,
        ):
            mock_stdin.read.return_value = "<html><body><p>hello</p></body></html>"
            mock_run.return_value = ("hello", set())
            await main()


class TestMainInput:
    """Test ``main()`` with different input sources."""

    @pytest.mark.anyio
    async def test_input_file(
        self,
        expected_markdown: str,
        tmp_path: PathLike[str],
        monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        """Should read HTML from a file specified via --input-file."""
        html_file = AnyioPath(tmp_path) / "input.html"
        await html_file.write_text("<html><body><p>File input</p></body></html>")
        monkeypatch.setattr(
            "sys.argv",
            ["convert_wiki", "-m", "stdout", "-i", str(html_file)],
        )

        with patch("scripts.convert_wiki.cli.run_pipeline") as mock_run:
            mock_run.return_value = (expected_markdown, set())
            await main()

        # Verify the pipeline received the converted HTML
        mock_run.assert_called_once()

    @pytest.mark.anyio
    async def test_clipboard_input(
        self,
        expected_markdown: str,
        monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        """Should read HTML from clipboard when --clipboard is set."""
        monkeypatch.setattr("sys.argv", ["convert_wiki", "-m", "stdout", "-c"])

        with (
            patch("scripts.convert_wiki.cli.paste_html") as mock_paste,
            patch("scripts.convert_wiki.cli.run_pipeline") as mock_run,
        ):
            mock_paste.return_value = "<html><body><p>Clipboard</p></body></html>"
            mock_run.return_value = (expected_markdown, set())
            await main()

        mock_paste.assert_called_once()
        mock_run.assert_called_once()


class TestMainArchive:
    """Test ``main()`` archives media to repo-root absolute paths."""

    @pytest.mark.anyio
    @patch("scripts.convert_wiki.cli.stdin", autospec=True)
    async def test_archive_uses_repo_root_paths(
        self,
        mock_stdin: AsyncMock,
        minimal_html: str,
        expected_markdown: str,
        monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        """pyarchivist should receive absolute archive paths under the repo."""
        mock_stdin.read.return_value = minimal_html
        monkeypatch.setattr("sys.argv", ["convert_wiki", "-m", "stdout"])
        out_to_archive = {"File:Modernphysicsfields.svg"}

        with (
            patch("scripts.convert_wiki.cli.print"),
            patch("scripts.convert_wiki.cli.run_pipeline") as mock_run,
            patch("scripts.convert_wiki.cli.pyarchivist_archive") as mock_archive,
        ):
            mock_run.return_value = (expected_markdown, out_to_archive)
            mock_archive.return_value = ArchiveResult(
                downloaded=1,
                skipped=0,
                errors=(),
            )
            await main()

        mock_archive.assert_called_once()
        args = mock_archive.call_args.args[0]
        assert args.dest == AnyioPath(_cfg._ARCHIVES_COMMONS_DIRECTORY)
        assert args.index == AnyioPath(_cfg._ARCHIVES_COMMONS_INDEX)

    @pytest.mark.anyio
    async def test_partial_archive_failure_exits_non_zero(
        self,
        minimal_html: str,
        expected_markdown: str,
        monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        """A run that archived nothing must not report success."""
        monkeypatch.setattr("sys.argv", ["convert_wiki", "-m", "stdout"])

        with (
            patch("scripts.convert_wiki.cli.stdin") as mock_stdin,
            patch("scripts.convert_wiki.cli.run_pipeline") as mock_run,
            patch("scripts.convert_wiki.cli.pyarchivist_archive", _archive_with_errors),
            patch("scripts.convert_wiki.cli.print"),
            pytest.raises(SystemExit) as excinfo,
        ):
            mock_stdin.read.return_value = minimal_html
            mock_run.return_value = (
                expected_markdown,
                {"File:Modernphysicsfields.svg"},
            )
            await main()

        assert excinfo.value.code != 0


class TestMainError:
    """Test error handling in ``main()``."""

    @pytest.mark.anyio
    async def test_clipboard_non_text_raises_type_error(
        self,
        monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        """Non-text clipboard content should raise TypeError."""
        monkeypatch.setattr("sys.argv", ["convert_wiki", "-m", "stdout", "-c"])

        with patch("scripts.convert_wiki.cli.paste_html") as mock_paste:
            mock_paste.return_value = None  # Not a string

            with pytest.raises(TypeError, match="Clipboard does not contain HTML text"):
                await main()


class TestMainUpdateRedirects:
    """Test ``main()`` with ``--update-redirects`` (maintenance mode)."""

    @pytest.mark.anyio
    async def test_update_redirects_runs_reconcile_and_skips_html(
        self,
        monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        """--update-redirects should run reconciliation and skip HTML input."""
        report = _ReconcileReport(
            scanned=2,
            retargeted=1,
            failed=0,
            dangling=0,
            removed=0,
            kept=1,
            changed=("A",),
        )
        monkeypatch.setattr(
            "sys.argv", ["convert_wiki", "--update-redirects", "-m", "stdout"]
        )

        with (
            patch("scripts.convert_wiki.cli.stdin") as mock_stdin,
            patch(
                "scripts.convert_wiki.cli.reconcile_redirect_symlinks"
            ) as mock_reconcile,
            patch("scripts.convert_wiki.cli.run_pipeline") as mock_run,
            patch("scripts.convert_wiki.cli.print") as mock_print,
        ):
            mock_reconcile.return_value = report
            await main()

        mock_reconcile.assert_called_once()
        _args, kwargs = mock_reconcile.call_args
        assert kwargs.get("dry_run") is False
        mock_stdin.read.assert_not_called()
        mock_run.assert_not_called()
        mock_print.assert_any_call(
            "Redirect reconciliation: scanned=2, retargeted=1, failed=0, "
            "dangling=0, removed=0, kept=1"
        )
        mock_print.assert_any_call("Changed: A")

    @pytest.mark.anyio
    async def test_update_redirects_dry_run_passthrough(
        self,
        monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        """--dry-run should be forwarded to the reconciliation engine."""
        report = _ReconcileReport(
            scanned=0,
            retargeted=0,
            failed=0,
            dangling=0,
            removed=0,
            kept=0,
            changed=(),
        )
        monkeypatch.setattr(
            "sys.argv", ["convert_wiki", "--update-redirects", "--dry-run"]
        )

        with patch(
            "scripts.convert_wiki.cli.reconcile_redirect_symlinks"
        ) as mock_reconcile:
            mock_reconcile.return_value = report
            await main()

        mock_reconcile.assert_called_once()
        _args, kwargs = mock_reconcile.call_args
        assert kwargs.get("dry_run") is True

    @pytest.mark.anyio
    async def test_update_redirects_rejects_reprocess_only_flags(
        self,
        monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        """--update-redirects combined with any reprocess-only flag raises SystemExit."""
        monkeypatch.setattr(
            "sys.argv", ["convert_wiki", "--update-redirects", "--article", "X"]
        )

        with pytest.raises(SystemExit):
            await main()

    @pytest.mark.anyio
    async def test_update_redirects_rejects_update_links(
        self,
        monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        """--update-redirects combined with --update-links raises SystemExit."""
        monkeypatch.setattr(
            "sys.argv", ["convert_wiki", "--update-redirects", "--update-links"]
        )

        with pytest.raises(SystemExit):
            await main()

    @pytest.mark.anyio
    async def test_redirect_maintenance_failed_exits_non_zero(
        self,
        monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        """redirect maintenance failed=1 raises SystemExit(1)."""
        report = _ReconcileReport(
            scanned=2,
            retargeted=1,
            failed=1,
            dangling=0,
            removed=0,
            kept=1,
            changed=(),
        )
        monkeypatch.setattr("sys.argv", ["convert_wiki", "--update-redirects"])

        with patch(
            "scripts.convert_wiki.cli.reconcile_redirect_symlinks"
        ) as mock_reconcile:
            mock_reconcile.return_value = report
            with pytest.raises(SystemExit) as excinfo:
                await main()

        assert excinfo.value.code == 1

    @pytest.mark.anyio
    async def test_dry_run_without_update_redirects_converts_markdown(
        self,
        minimal_html: str,
        expected_markdown: str,
        monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        """--dry-run outside maintenance modes converts and prints to stdout."""
        monkeypatch.setattr("sys.argv", ["convert_wiki", "--dry-run", "-m", "stdout"])

        with (
            patch("scripts.convert_wiki.cli.stdin") as mock_stdin,
            patch(
                "scripts.convert_wiki.cli.reconcile_redirect_symlinks"
            ) as mock_reconcile,
            patch("scripts.convert_wiki.cli.run_pipeline") as mock_run,
            patch("scripts.convert_wiki.cli.print") as mock_print,
        ):
            mock_stdin.read.return_value = minimal_html
            mock_run.return_value = (expected_markdown, set())
            await main()

        mock_reconcile.assert_not_called()
        mock_run.assert_called_once()
        mock_print.assert_called_once_with(expected_markdown)


class TestMainReprocess:
    """Test ``main()`` with ``--reprocess`` (maintenance mode)."""

    @pytest.mark.anyio
    async def test_reprocess_runs_and_skips_html(
        self,
        monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        """--reprocess should run reprocess_articles and skip HTML input."""
        report = _ReprocessReport(
            mappings_added=1,
            mappings_changed=0,
            symlinks_created=0,
            symlinks_removed=0,
            symlinks_retargeted=0,
            files_renamed=0,
            articles_rewritten=0,
            links_updated_corpus=0,
            dry_run=False,
            changed=("Modern physics",),
        )
        monkeypatch.setattr(
            "sys.argv",
            [
                "convert_wiki",
                "--reprocess",
                "--mapping",
                "Modern physics",
                "Modern physics",
            ],
        )

        with (
            patch("scripts.convert_wiki.cli.stdin") as mock_stdin,
            patch("scripts.convert_wiki.cli.reprocess_articles") as mock_reprocess,
            patch("scripts.convert_wiki.cli.run_pipeline") as mock_run,
            patch("scripts.convert_wiki.cli.print") as mock_print,
        ):
            mock_reprocess.return_value = report
            await main()

        mock_reprocess.assert_called_once()
        mock_stdin.read.assert_not_called()
        mock_run.assert_not_called()
        mock_print.assert_any_call(
            "Reprocess: mappings_added=1, mappings_changed=0, symlinks_created=0, "
            "symlinks_removed=0, symlinks_retargeted=0, files_renamed=0, "
            "articles_rewritten=0, links_updated_corpus=0, symlinks_skipped=0, "
            "names_repaired=0, dry_run=False"
        )
        mock_print.assert_any_call("Changed: Modern physics")

    @pytest.mark.anyio
    async def test_reprocess_dry_run_passthrough(
        self,
        monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        """--dry-run should be forwarded to the reprocess request."""
        report = _ReprocessReport(
            mappings_added=0,
            mappings_changed=0,
            symlinks_created=0,
            symlinks_removed=0,
            symlinks_retargeted=0,
            files_renamed=0,
            articles_rewritten=0,
            links_updated_corpus=0,
            dry_run=True,
            changed=(),
        )
        monkeypatch.setattr(
            "sys.argv",
            [
                "convert_wiki",
                "--reprocess",
                "--mapping",
                "Modern physics",
                "Modern physics",
                "--dry-run",
            ],
        )

        with patch("scripts.convert_wiki.cli.reprocess_articles") as mock_reprocess:
            mock_reprocess.return_value = report
            await main()

        request = mock_reprocess.call_args.args[0]
        assert request.dry_run is True

    @pytest.mark.anyio
    async def test_reprocess_rejects_mapping_and_mapping_file(
        self,
        monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        """--mapping and --mapping-file cannot be used together."""
        monkeypatch.setattr(
            "sys.argv",
            [
                "convert_wiki",
                "--reprocess",
                "--mapping",
                "Modern physics",
                "Modern physics",
                "--mapping-file",
                "fixes.jsonc",
            ],
        )

        with pytest.raises(SystemExit):
            await main()

    @pytest.mark.anyio
    async def test_reprocess_rejects_update_redirects_together(
        self,
        monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        """--reprocess cannot be combined with --update-redirects."""
        monkeypatch.setattr(
            "sys.argv",
            ["convert_wiki", "--reprocess", "--update-redirects"],
        )

        with pytest.raises(SystemExit):
            await main()

    @pytest.mark.anyio
    async def test_reprocess_no_action_names_repair_flag(
        self,
        monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        """--reprocess with no action raises ValueError naming --repair-illegal-names."""
        monkeypatch.setattr("sys.argv", ["convert_wiki", "--reprocess"])

        with pytest.raises(ValueError, match="--repair-illegal-names"):
            await main()

    @pytest.mark.anyio
    async def test_repair_illegal_names_runs_alone(
        self,
        monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        """--repair-illegal-names is a reprocess action in its own right."""
        args = build_parser().parse_args(["--reprocess", "--repair-illegal-names"])
        assert args.repair_illegal_names is True

        report = _ReprocessReport(
            mappings_added=0,
            mappings_changed=0,
            symlinks_created=0,
            symlinks_removed=0,
            symlinks_retargeted=0,
            files_renamed=0,
            articles_rewritten=0,
            links_updated_corpus=0,
            dry_run=False,
            changed=(),
            names_repaired=1,
        )
        monkeypatch.setattr(
            "sys.argv", ["convert_wiki", "--reprocess", "--repair-illegal-names"]
        )

        with (
            patch("scripts.convert_wiki.cli.reprocess_articles") as mock_reprocess,
            patch("scripts.convert_wiki.cli.print"),
        ):
            mock_reprocess.return_value = report
            await main()

        request = mock_reprocess.call_args.args[0]
        assert request.repair_illegal_names is True


class TestMainMaintenanceFlagGuards:
    """A flag whose mode is absent must be rejected, not silently ignored."""

    @pytest.mark.anyio
    @pytest.mark.parametrize(
        "argv",
        (
            ["--article", "X", "-i", "-"],
            ["--mapping", "A", "B", "-i", "-"],
            ["--mapping-file", "fixes.jsonc", "-i", "-"],
            ["--update-links", "-i", "-"],
            ["--repair-illegal-names", "-i", "-"],
        ),
    )
    async def test_maintenance_flag_without_mode_is_an_error(
        self,
        argv: list[str],
        monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        """A --reprocess-only flag given without --reprocess is a parser error."""
        monkeypatch.setattr("sys.argv", ["convert_wiki", *argv, "-m", "stdout"])

        with (
            patch("scripts.convert_wiki.cli.stdin") as mock_stdin,
            patch("scripts.convert_wiki.cli.run_pipeline") as mock_run,
            patch("scripts.convert_wiki.cli.print"),
            pytest.raises(SystemExit),
        ):
            mock_stdin.read.return_value = "<html><body><p>x</p></body></html>"
            mock_run.return_value = ("", set())
            await main()

        mock_stdin.read.assert_not_called()
