"""Validation rules for course notes.

This module contains a large collection of functions that enforce various
structural and content conventions for ``special/academia`` Markdown files.
Each rule is a self‑contained test that inspects the file text or parsed
frontmatter and returns zero or more ``ValidationMessage`` objects.  New
rules can be added by creating a function and registering it with the
``RULE_REGISTRY`` decorator; see the ``Extending the validator`` section of
`.agents/skills/academic-notes/SKILL.md` for a step‑by‑step workflow.

Rather than relying on a global registry the module provides its own
:class:`RuleRegistry` instance below; rules are registered with
``RULE_REGISTRY`` via a decorator.  The rules are pure functions returning a
list of ``ValidationMessage`` instances when violations are detected.

Each function is registered with the local ``RULE_REGISTRY`` instance using
its decorator.  The functions are pure: they accept a
:class:`ValidationContext` and return a sequence of
:class:`ValidationMessage` objects.
"""

import re
import unicodedata
from collections.abc import Iterator, Sequence
from pathlib import PurePosixPath
from string import punctuation
from typing import cast
from urllib.parse import unquote

from anyio import Path

from .models import (
    AstNode,
    SessionHeader,
    Severity,
    ValidationContext,
    ValidationMessage,
)
from .registry import RuleRegistry
from .utils import (
    _MD,
    FRONT_RE,
    SEMESTER_HEADER_RE,
    SEMESTER_RE,
    SESSION_HEADING_RE,
    _segment_paragraphs,
    ast_headings,
    filter_ast,
    has_flash_tag,
    html_cpt,
    is_recurrent_index,
    is_topic_note,
    iter_ast,
    iter_inline_links,
    iter_malformed_links,
    locate,
    locate_range,
    parse_list_link,
)

"""Public symbols exported by this module."""
__all__ = ("RULE_REGISTRY",)

# single registry used by this module; external code may import and merge it
"""Registry of all validation rules in this module; decorator-based registration."""
RULE_REGISTRY = RuleRegistry()

# AST helpers ----------------------------------------------------------------


def _normalize_heading_text(text: str) -> str:
    """Strip inline formatting markers for heading text comparison."""
    return re.sub(r"[*_`~]", "", text).strip().casefold()


def _iter_regex_headings_filtered_by_ast(
    text: str, ast: list[AstNode] | None, min_level: int = 1
) -> Iterator[re.Match[str]]:
    """Yield regex matches for headings validated by AST parsing.

    Uses the mistune AST to filter out false-positive header matches
    (e.g. ``#``-prefixed lines inside fenced code blocks, comments, etc.).
    Falls back to all regex matches when *ast* is ``None`` or empty.
    """
    valid: set[tuple[int, str]] = set()
    if ast:
        for h in ast_headings(ast):
            valid.add((h["level"], _normalize_heading_text(h["text"])))

    if not valid:
        yield from re.finditer(r"^(#{%d,6})\s+(.+)$" % min_level, text, re.MULTILINE)
        return

    for m in re.finditer(r"^(#{1,6})\s+(.+)$", text, re.MULTILINE):
        level = len(m.group(1))
        if level < min_level:
            continue
        raw_text = m.group(2).strip()
        normalized = _normalize_heading_text(raw_text)
        if (level, normalized) in valid:
            yield m


def _build_filtered_header_positions(
    text: str, ast: list[AstNode] | None
) -> list[tuple[int, int, re.Match[str]]]:
    """Build a list of (start_pos, level, match) for AST-validated headings.

    Uses the mistune AST to skip false-positive header matches
    (e.g. ``#``-prefixed lines inside fenced code blocks).
    Falls back to all regex matches when *ast* is ``None`` or empty.
    """
    result: list[tuple[int, int, re.Match[str]]] = []

    valid: set[tuple[int, str]] = set()
    if ast:
        for h in ast_headings(ast):
            valid.add((h["level"], _normalize_heading_text(h["text"])))

    for m in re.finditer(r"^(#{1,6})\s+(.+)$", text, re.MULTILINE):
        level = len(m.group(1))
        raw_text = m.group(2).strip()
        normalized = _normalize_heading_text(raw_text)
        if not valid or (level, normalized) in valid:
            result.append((m.start(), level, m))

    return result


def _own_body_end(
    headers: list[tuple[int, int, re.Match[str]]], i: int, text_len: int
) -> int:
    """Return where the heading at index *i* stops owning its text.

    A section's own body runs from its heading to the next heading of any
    level, so a subsection's flashcards never satisfy the parent. Returns
    *text_len* when the heading is the last one in the document.
    """
    return headers[i + 1][0] if i + 1 < len(headers) else text_len


def _build_code_block_ranges(
    text: str, ast: list[AstNode] | None
) -> list[tuple[int, int]]:
    """Build sorted list of (start_byte, end_byte) for code-block raw content.

    Uses AST ``block_code`` node ``raw`` content to locate the code block
    in the full source text.  The ranges cover only the code content (not
    the fence markers).  Falls back to an empty list when *ast* is ``None``.

    The search advances a cursor, as :func:`_build_inline_code_ranges` does.
    Searching from zero instead matched one block's ``raw`` inside another's
    text and produced overlapping ranges, which lost the skip for a whole
    block.
    """
    ranges: list[tuple[int, int]] = []
    if not ast:
        return ranges
    cursor = 0
    for node in filter_ast(ast, "block_code"):
        raw = node.get("raw", "")
        if not raw:
            continue
        idx = text.find(raw, cursor)
        if idx != -1:
            ranges.append((idx, idx + len(raw)))
            cursor = idx + len(raw)
    ranges.sort()
    return ranges


def _is_inside_code_block(pos: int, text: str, ast: list[AstNode] | None) -> bool:
    """Return ``True`` if byte position *pos* falls inside a code-block range.

    Uses AST ``block_code`` nodes for reliable code-block detection.
    Returns ``False`` when AST is unavailable.
    """
    for start, end in _build_code_block_ranges(text, ast):
        if start <= pos < end:
            return True
    return False


def _build_inline_code_ranges(
    text: str, ast: list[AstNode] | None
) -> list[tuple[int, int]]:
    """Return ``(start, end)`` ranges of inline code spans in *text*.

    Each AST ``codespan`` node is located by searching for its backtick-wrapped
    raw text with an advancing cursor (the same technique
    :func:`_find_math_spans_ast` uses for math).  Returns an empty list when the
    AST is unavailable, and misses multi-backtick spans, which is acceptable
    for rules that only need to skip code-ish text.
    """
    ranges: list[tuple[int, int]] = []
    if not ast:
        return ranges
    cursor = 0
    for node in filter_ast(ast, "codespan"):
        raw = node.get("raw", "")
        if not raw:
            continue
        search = f"`{raw}`"
        idx = text.find(search, cursor)
        if idx >= 0:
            ranges.append((idx, idx + len(search)))
            cursor = idx + len(search)
    return ranges


def _get_section_end(
    text: str, start_offset: int, hdr_text: str, ast: list[AstNode] | None
) -> int:
    """Find the end of a section beginning at *start_offset*.

    Scans forward from ``start_offset + len(hdr_text)`` for the next heading
    at the same level or higher: a level-2 section ends at the next ``##``,
    and a level-3 session ends at the next ``##`` or ``###``, so a recurrent
    course's session never swallows its siblings. Returns the position of
    that heading (or ``len(text)`` if none is found).  Uses
    ``_is_inside_code_block`` to skip headings that appear inside fenced
    code blocks.
    """
    level = max(2, len(hdr_text) - len(hdr_text.lstrip("#")))
    end = len(text)
    for m in re.finditer(
        rf"^#{{2,{level}}}\s+", text[start_offset + len(hdr_text) :], re.MULTILINE
    ):
        abs_pos = start_offset + len(hdr_text) + m.start()
        if not _is_inside_code_block(abs_pos, text, ast):
            end = abs_pos
            break
    return end


def _iter_semester_headers(
    text: str, ast: list[AstNode] | None
) -> Iterator[tuple[str, int]]:
    """Yield ``(YYYY term, byte offset)`` for each level-2 semester header.

    Term casing is lowered, so ``## 2026 Fall`` yields ``2026 fall``.  Matches
    inside fenced code blocks are skipped.
    """
    for m in SEMESTER_HEADER_RE.finditer(text):
        if _is_inside_code_block(m.start(), text, ast):
            continue
        yield f"{m.group(1)} {m.group(2).lower()}", m.start()


def _session_label(header: SessionHeader) -> str:
    """Return a human-readable ``<semester> week N type`` label for *header*."""
    week_type = f"{header.week} {header.type}"
    return (
        f"{header.semester} week {week_type}"
        if header.semester
        else f"week {week_type}"
    )


# metadata checks ------------------------------------------------------------


@RULE_REGISTRY.register()
def missing_yaml_frontmatter(ctx: ValidationContext) -> list[ValidationMessage]:
    """Rule: file must include YAML frontmatter.

    Returns an error if the file has no YAML frontmatter block.
    """
    errors: list[ValidationMessage] = []
    if not ctx.front:
        errors.append(
            ValidationMessage("missing_yaml_frontmatter", "missing YAML frontmatter")
        )
    return errors


@RULE_REGISTRY.register()
def metadata_aliases_present(ctx: ValidationContext) -> list[ValidationMessage]:
    """Rule: file must include an 'aliases:' field in YAML frontmatter.

    Returns a list containing an error message if the tag is missing.
    """
    errors: list[ValidationMessage] = []
    if "aliases:" not in ctx.front:
        errors.append(
            ValidationMessage(
                "metadata_aliases_present", "no 'aliases:' in frontmatter"
            )
        )
    return errors


@RULE_REGISTRY.register()
def metadata_tags_present(ctx: ValidationContext) -> list[ValidationMessage]:
    """Rule: YAML frontmatter must contain a 'tags:' entry.

    Produces an error message if the tags field is absent.
    """
    errors: list[ValidationMessage] = []
    if "tags:" not in ctx.front:
        errors.append(
            ValidationMessage("metadata_tags_present", "no 'tags:' in frontmatter")
        )
    return errors


@RULE_REGISTRY.register()
def metadata_flash_tag(ctx: ValidationContext) -> list[ValidationMessage]:
    """Ensure that the tags list includes a flashcard activation tag.

    Only checks when a tags section is present; emits an error if no flash tag
    is found.
    """
    errors: list[ValidationMessage] = []
    if "tags:" in ctx.front and not has_flash_tag(ctx.front):
        errors.append(
            ValidationMessage(
                "metadata_flash_tag", "missing flashcard activation tag in 'tags:'"
            )
        )
    return errors


@RULE_REGISTRY.register()
def flashcard_tag_state(ctx: ValidationContext) -> list[ValidationMessage]:
    """Require an inactive flash tag under the private tree and an active one elsewhere.

    Private content is not published, so its cards stay out of the review queue
    until the file moves to the public tree, where the tag flips back.
    """
    errors: list[ValidationMessage] = []
    parts = ctx.path.parts
    private = (
        "special" in parts
        and parts.index("special") > 0
        and (parts[parts.index("special") - 1] == "private")
    )
    wanted = "flashcard/inactive" if private else "flashcard/active"
    rejected = "flashcard/active" if private else "flashcard/inactive"
    tree = "private tree" if private else "public tree"
    for tag in ctx.data.tags or []:
        if tag.startswith(rejected):
            errors.append(
                ValidationMessage(
                    "flashcard_tag_state",
                    f"a file in the {tree} carries '{wanted}/...', not '{tag}'",
                )
            )
    return errors


@RULE_REGISTRY.register()
def flashcard_tag_unique(ctx: ValidationContext) -> list[ValidationMessage]:
    """Enforce that at most one flashcard activation tag exists.

    Multiple flashcard tags are redundant and likely caused by accidental
    duplication.
    """
    errors: list[ValidationMessage] = []
    tags: list[str] = ctx.data.tags or []
    flash_tags = [t for t in tags if t.startswith("flashcard/")]
    if len(flash_tags) > 1:
        errors.append(
            ValidationMessage(
                "flashcard_tag_unique",
                f"multiple flashcard activation tags found (expected 1, found {len(flash_tags)})",
            )
        )
    return errors


@RULE_REGISTRY.register()
def aliases_sorted(ctx: ValidationContext) -> list[ValidationMessage]:
    """Check that the aliases list in frontmatter is sorted alphabetically.

    Comparison is case-sensitive; an error is returned if ordering differs.
    """
    errors: list[ValidationMessage] = []
    aliases = ctx.data.aliases
    if aliases != sorted(aliases):
        errors.append(
            ValidationMessage(
                "aliases_sorted", "'aliases' list is not alphabetically sorted"
            )
        )
    return errors


@RULE_REGISTRY.register()
def tag_language(ctx: ValidationContext) -> list[ValidationMessage]:
    """Require a language tag of 'language/in/English' in the tags list.

    This ensures all notes are explicitly marked as English-language content.
    """
    errors: list[ValidationMessage] = []
    tags: list[str] = ctx.data.tags or []
    if "language/in/English" not in tags:
        errors.append(
            ValidationMessage("tag_language", "missing 'language/in/English' tag")
        )
    return errors


@RULE_REGISTRY.register()
def tag_index_function(ctx: ValidationContext) -> list[ValidationMessage]:
    """Ensure that index.md files include the 'function/index' tag.

    Only applies when the filename is literally 'index.md'.
    Skips assignment-specific indexes (``assignments/*/index.md``).
    """
    errors: list[ValidationMessage] = []
    tags: list[str] = ctx.data.tags or []
    if (
        ctx.path.name.lower() == "index.md"
        and not _is_assignment_index(ctx)
        and "function/index" not in tags
    ):
        errors.append(
            ValidationMessage(
                "tag_index_function", "index page missing 'function/index' tag"
            )
        )
    return errors


@RULE_REGISTRY.register()
def tag_path_flash(ctx: ValidationContext) -> list[ValidationMessage]:
    """Verify that the tags include a flashcard tag matching the file path.

    Constructs a path-derived string and checks whether any tag contains it.
    Errors if no such tag is present.  Only runs when some tags exist.
    """
    errors: list[ValidationMessage] = []
    tags: list[str] = ctx.data.tags or []
    if tags:
        pstr = str(ctx.path.as_posix())
        marker = "special/academia/"
        if marker in pstr:
            rel = pstr.split(marker, 1)[1]
            rel = rel.replace(".md", "")

            # convert spaces, single quotes, and double quotes to underscores
            def _clean(part: str) -> str:
                """Normalize a path segment: spaces, quotes and `#` to underscores, collapse/trim."""
                s = re.sub(r"[ \"'#]+", "_", part)
                s = re.sub(r"_+", "_", s)
                return s.strip("_")

            rel = "/".join(_clean(part) for part in rel.split("/"))
            found = any(rel in t for t in tags)
            if not found:
                errors.append(
                    ValidationMessage(
                        "tag_path_flash",
                        f"tags do not include flash tag matching file path '{rel}'",
                    )
                )
    return errors


# index structure -----------------------------------------------------------


@RULE_REGISTRY.register()
def index_heading(ctx: ValidationContext) -> list[ValidationMessage]:
    """Check that an index.md contains a top-level '# index' heading.

    Only applicable to files named 'index.md'.
    Skips assignment-specific indexes (``assignments/*/index.md``).
    """
    errors: list[ValidationMessage] = []
    if ctx.path.name.lower() == "index.md" and not _is_assignment_index(ctx):
        if "# index" not in ctx.text:
            errors.append(
                ValidationMessage("index_heading", "index.md missing '# index' heading")
            )
    return errors


def _is_assignment_index(ctx: ValidationContext) -> bool:
    """Check if *file* is an assignment-specific index (``assignments/*/index.md``).

    Returns ``True`` for files like ``assignments/problem_set_N/index.md``
    so that course-level index rules (heading, children, function/index tag)
    can skip them.  The master ``assignments/index.md`` is **not** affected.
    """
    if ctx.path.name.lower() != "index.md":
        return False
    return ctx.path.parent.parent.name == "assignments"


def _extract_named_h2_section(text: str, heading: str) -> list[tuple[int, str]]:
    """Return the lines contained within a named `## <heading>` section.

    The section begins after a matching level-2 heading and ends at the next
    header of the same or higher level (i.e. a line starting with `#`).

    Returns a list of (line_number, line_text) tuples.
    """

    lines = text.splitlines()
    start_line = None
    for idx, line in enumerate(lines):
        if re.match(rf"^##\s+{re.escape(heading)}\s*$", line, re.IGNORECASE):
            start_line = idx + 1
            break
    if start_line is None:
        return []

    section: list[tuple[int, str]] = []
    for idx in range(start_line, len(lines)):
        if re.match(r"^#{1,2}\s+", lines[idx]):
            break
        section.append((idx + 1, lines[idx]))
    return section


def _extract_children_section(text: str) -> list[tuple[int, str]]:
    """Return the lines contained within the `## children` section."""

    return _extract_named_h2_section(text, "children")


def _extract_canvas_metadata_block(text: str) -> list[tuple[int, str]]:
    """Return the lines of the first `---`-delimited block after frontmatter.

    Canvas-derived leaf indexes keep the Canvas metadata bullets in a
    ``---``-bounded block directly after the parent line instead of under a
    ``## description`` heading, so those bullets need to be inspected too.
    """
    front = FRONT_RE.match(text)
    first_line = text.count("\n", 0, front.end()) if front else 0
    lines = text.splitlines()

    start: int | None = None
    for index in range(first_line, len(lines)):
        if lines[index].strip() != "---":
            continue
        if start is None:
            start = index + 1
        else:
            return [(i + 1, lines[i]) for i in range(start, index)]
    return []


def _mirror_base(base: Path) -> Path:
    """Return the mirrored counterpart of *base* across the public/private trees.

    ``private/`` mirrors the repository root, so the mirror of a directory in
    one tree is the same directory in the other: strip a ``private`` segment
    that sits immediately before ``special``, or insert one when absent.
    Paths with no ``special`` segment have no mirror and are returned as-is.
    """
    parts = base.parts
    for i, part in enumerate(parts):
        if part != "special":
            continue
        if i > 0 and parts[i - 1] == "private":
            return Path(*parts[: i - 1], *parts[i:])
        prefix: tuple[str, ...] = () if i == 0 else parts[:i]
        return Path(*prefix, "private", *parts[i:])
    return base


async def _path_exists(href: str, base: Path) -> bool:
    """Check if a linked file/directory exists on disk.

    Decodes percent-encoded components and checks for directory or file
    existence. Returns False for external URLs or invalid paths. The
    mirrored tree counts: a target missing beside the linking file is tried
    again against the mirror of its base directory (see ``_mirror_base``).
    """
    # Decode percent-encoded components (e.g. %20 → space)
    unquoted = unquote(href)
    # Remove any fragment/query portion
    unquoted = re.split(r"[#?]", unquoted, maxsplit=1)[0]
    if not unquoted:
        return False

    # Skip external URLs
    if re.match(r"^[a-zA-Z]+://", unquoted):
        return True  # Consider external URLs as "existing" (not our responsibility)

    # anyio Path methods are async; use them directly.
    for candidate_base in (base, _mirror_base(base)):
        candidate = await (candidate_base / unquoted).resolve()
        if await candidate.is_dir() or await candidate.is_file():
            return True
    return False


async def _is_folder_without_index_md(href: str, base: Path) -> bool:
    """Check if href links to index.md in a folder that exists but lacks index.md.

    Returns True if:
    - href ends with /index.md or is index.md
    - The parent folder exists
    - The index.md file does not exist

    This detects the case where a children link may need the index.md file created
    or should be changed to link to the folder instead.
    """
    # Decode percent-encoded components
    unquoted = unquote(href)
    unquoted = re.split(r"[#?]", unquoted, maxsplit=1)[0]
    if not unquoted:
        return False

    # Check if this is a link to index.md
    if not (unquoted.endswith("/index.md") or unquoted.endswith("index.md")):
        return False

    # Get the parent directory (remove index.md from the path)
    if unquoted.endswith("/index.md"):
        parent_path = unquoted[:-9]  # Remove "/index.md" (9 characters)
    else:
        parent_path = unquoted[:-8]  # Remove "index.md" (8 characters)

    # Ensure parent path is not empty
    if not parent_path or parent_path == "/":
        return False

    # Check if a parent folder exists but index.md doesn't. The mirrored
    # tree counts, so the first base whose parent exists decides the answer.
    for candidate_base in (base, _mirror_base(base)):
        candidate_parent = await (candidate_base / parent_path).resolve()
        if await candidate_parent.is_dir():
            return not await (candidate_parent / "index.md").is_file()
    return False


@RULE_REGISTRY.register()
def index_children(ctx: ValidationContext) -> list[ValidationMessage]:
    """Ensure index.md includes a 'children' section or heading.

    Looks for either '## children' (AST-validated) or a literal 'children:'
    string.  Skips assignment-specific indexes (``assignments/*/index.md``).
    """
    errors: list[ValidationMessage] = []
    if ctx.path.name.lower() == "index.md" and not _is_assignment_index(ctx):
        has_children_heading = False
        if ctx.ast:
            for h in ast_headings(ctx.ast):
                if h["level"] == 2 and _normalize_heading_text(h["text"]) == "children":
                    has_children_heading = True
                    break
        if not has_children_heading and "children:" not in ctx.text:
            errors.append(
                ValidationMessage(
                    "index_children", "index.md missing 'children' section"
                )
            )
    return errors


# assignment index structure -------------------------------------------------


@RULE_REGISTRY.register()
def assignment_index_heading(ctx: ValidationContext) -> list[ValidationMessage]:
    """Check that an assignment index has a ``# problem set N`` heading.

    The expected heading is derived from the parent folder name (e.g. a file
    at ``assignments/problem set 3/index.md`` must contain
    ``# problem set 3``).  Only fires on ``assignments/*/index.md``.
    """
    errors: list[ValidationMessage] = []
    if not _is_assignment_index(ctx):
        return errors
    folder = ctx.path.parent.name  # e.g. "problem set 3"
    expected = f"# {folder}"
    if expected not in ctx.text:
        errors.append(
            ValidationMessage(
                "assignment_index_heading",
                f"missing heading '{expected}' for assignment index",
            )
        )
    return errors


@RULE_REGISTRY.register()
def assignment_index_metadata(ctx: ValidationContext) -> list[ValidationMessage]:
    """Check that an assignment index has a metadata block with key fields.

    Expects a ``---``-delimited block containing fields for
    ``title:`` / ``**title:**``, ``due:`` / ``**due:**``, ``points:`` /
    ``**points:**``, and ``submitting:`` / ``**submitting:**``.
    Only fires on ``assignments/*/index.md``.
    """
    errors: list[ValidationMessage] = []
    if not _is_assignment_index(ctx):
        return errors
    for field in ("title:", "due:", "points:", "submitting:"):
        if field not in ctx.text:
            errors.append(
                ValidationMessage(
                    "assignment_index_metadata",
                    f"missing '{field}' in metadata block",
                )
            )
    return errors


@RULE_REGISTRY.register()
def assignment_index_sections(ctx: ValidationContext) -> list[ValidationMessage]:
    """Check that an assignment index has the required subsections.

    Expects ``## attachments``, ``## submission``, and ``## solution``
    headings.  Only fires on ``assignments/*/index.md``.
    """
    errors: list[ValidationMessage] = []
    if not _is_assignment_index(ctx):
        return errors
    for section in ("attachments", "submission", "solution"):
        if f"## {section}" not in ctx.text:
            errors.append(
                ValidationMessage(
                    "assignment_index_sections",
                    f"missing '## {section}' section",
                )
            )
    return errors


@RULE_REGISTRY.register()
async def index_children_agents_link(ctx: ValidationContext) -> list[ValidationMessage]:
    """Require a precise AGENTS link in index children when AGENTS.md exists.

    If ``AGENTS.md`` exists in the same folder as ``index.md``, the
    ``## children`` section must contain exactly one entry
    ``- [AGENTS](AGENTS.md)``.
    """

    errors: list[ValidationMessage] = []
    if ctx.path.name.lower() != "index.md":
        return errors

    agents_path = ctx.path.parent / "AGENTS.md"
    if not await agents_path.is_file():
        return errors

    section = _extract_children_section(ctx.text)
    if not section:
        return errors

    heading_match = re.search(
        r"^##\s+children\s*$", ctx.text, re.IGNORECASE | re.MULTILINE
    )
    heading_line = None
    if heading_match:
        heading_line, _ = locate(ctx.text, heading_match.start())

    entries: list[tuple[int, str, str]] = []
    for line_no, line in section:
        stripped = line.strip()
        if not stripped or stripped.startswith("<!--"):
            continue
        link = parse_list_link(stripped)
        if link is None:
            continue
        display = link.text.strip()
        href = link.destination.strip()
        href_clean = re.split(r"[#?]", href, maxsplit=1)[0]
        if href_clean.casefold() == "agents.md":
            entries.append((line_no, display, href_clean))

    if not entries:
        errors.append(
            ValidationMessage(
                "index_children_agents_link",
                "AGENTS.md exists but children section is missing '- [AGENTS](AGENTS.md)'",
                line=heading_line,
                col=1 if heading_line is not None else None,
            )
        )
        return errors

    if len(entries) > 1:
        line_no = entries[1][0]
        errors.append(
            ValidationMessage(
                "index_children_agents_link",
                "children section contains multiple AGENTS links; keep exactly one '- [AGENTS](AGENTS.md)' entry",
                line=line_no,
                col=1,
            )
        )

    line_no, display, href_clean = entries[0]
    if display != "AGENTS" or href_clean != "AGENTS.md":
        errors.append(
            ValidationMessage(
                "index_children_agents_link",
                "AGENTS link must be exactly '- [AGENTS](AGENTS.md)'",
                line=line_no,
                col=1,
            )
        )
    return errors


@RULE_REGISTRY.register()
def index_non_suppression_html_comments(
    ctx: ValidationContext,
) -> list[ValidationMessage]:
    """Disallow non-suppression HTML comments in index.md.

    Course-local agent guidance should live in ``AGENTS.md``. The only HTML
    comments allowed in ``index.md`` are validator suppression directives such
    as ``<!-- check: ignore-line[...] -->``.
    """

    errors: list[ValidationMessage] = []
    if ctx.path.name.lower() != "index.md":
        return errors

    for m in re.finditer(r"<!--(.*?)-->", ctx.text, re.DOTALL):
        body = m.group(1).strip()
        if re.match(r"^check:\s*ignore-(line|next-line|file)\[", body, re.IGNORECASE):
            continue
        line_no, col_no, col_end = locate_range(ctx.text, m.start(), len(m.group(0)))
        errors.append(
            ValidationMessage(
                "index_non_suppression_html_comments",
                "non-suppression HTML comments are not allowed in index.md; move agent instructions/context to AGENTS.md",
                line=line_no,
                col=col_no,
                col_end=col_end,
            )
        )
    return errors


@RULE_REGISTRY.register()
def index_canvas_metadata_iso_datetime(
    ctx: ValidationContext,
) -> list[ValidationMessage]:
    """Require ISO datetime and duration values in Canvas-derived leaf indexes.

    Applies to assignment-style leaf ``index.md`` pages under ``assignments`` or
    ``labs``. The rule inspects metadata bullets in ``## description`` and
    ``## logistics`` sections and in the ``---``-delimited metadata block, and
    requires ISO 8601 values for due timestamps, availability endpoints or
    ranges, and durations.
    """

    errors: list[ValidationMessage] = []
    if ctx.path.name.lower() != "index.md":
        return errors

    path_str = ctx.path.as_posix().casefold()
    if not re.search(r"/(assignments|labs)/[^/]+/index\.md$", path_str):
        return errors

    iso_datetime = r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}[+-]\d{2}:\d{2}"
    iso_duration = (
        r"P(?!$)(?:\d+Y)?(?:\d+M)?(?:\d+W)?(?:\d+D)?(?:T(?:\d+H)?(?:\d+M)?(?:\d+S)?)?"
    )
    iso_range = rf"{iso_datetime}/{iso_datetime}(?:,\s*{iso_duration})?"

    def _push(line_no: int, line: str, msg: str) -> None:
        """Add a validation error message for ISO datetime validation.

        Args:
            line_no: Line number of the error.
            line: The line content.
            msg: The error message.
        """
        errors.append(
            ValidationMessage(
                "index_canvas_metadata_iso_datetime",
                msg,
                line=line_no,
                col=1,
                col_end=len(line) if line else 1,
            )
        )

    sections = (
        _extract_named_h2_section(ctx.text, "description")
        + _extract_named_h2_section(ctx.text, "logistics")
        + _extract_canvas_metadata_block(ctx.text)
    )
    for line_no, line in dict.fromkeys(sections):
        stripped = line.strip()
        m = re.match(r"^-\s*([^:]+):\s*(.+)$", stripped)
        if not m:
            continue
        key = m.group(1).strip().casefold()
        value = m.group(2).strip()

        if key == "due":
            if value.casefold() == "tbd":
                continue
            if not re.fullmatch(iso_datetime, value):
                _push(
                    line_no,
                    stripped,
                    "Canvas-derived due metadata must use one ISO datetime with timezone",
                )
        elif key in {"available until", "locked at", "start", "end"}:
            if not re.fullmatch(iso_datetime, value):
                _push(
                    line_no,
                    stripped,
                    f"Canvas-derived '{key}' metadata must use one ISO datetime with timezone",
                )
        elif key == "available":
            if not (
                re.fullmatch(rf"until\s+{iso_datetime}", value)
                or re.fullmatch(iso_range, value)
            ):
                _push(
                    line_no,
                    stripped,
                    "Canvas-derived availability metadata must use 'until <ISO datetime>' or '<ISO start>/<ISO end>, <ISO duration>'",
                )
        elif "duration" in key and not re.fullmatch(iso_duration, value):
            _push(
                line_no,
                stripped,
                "Canvas-derived duration metadata must use ISO duration syntax",
            )

    return errors


@RULE_REGISTRY.register()
def index_children_format(ctx: ValidationContext) -> list[ValidationMessage]:
    """Validate the format of the `## children` list in an index.md file.

    The children section must be an unordered list of Markdown links (no
    nested bulleted lists). This rule enforces a strict bullet format and
    rejects any item that is not a single Markdown link.
    """
    errors: list[ValidationMessage] = []
    if ctx.path.name.lower() != "index.md":
        return errors

    section = _extract_children_section(ctx.text)
    if not section:
        return errors

    for line_no, line in section:
        stripped = line.strip()
        if not stripped or stripped.startswith("<!--"):
            continue
        # Disallow nested list entries (indentation implies nesting)
        indent = len(line) - len(line.lstrip(" \t"))
        if indent > 0:
            errors.append(
                ValidationMessage(
                    "index_children_format",
                    "children list items must be top-level bullets (no nested sub-lists)",
                    line=line_no,
                    col=1,
                )
            )
            continue
        # Must be a simple markdown link list item (- [text](href))
        if parse_list_link(stripped) is None:
            errors.append(
                ValidationMessage(
                    "index_children_format",
                    "children list must consist of top-level bullet points each containing a single Markdown link",
                    line=line_no,
                    col=1,
                )
            )
    return errors


@RULE_REGISTRY.register()
async def index_children_order(ctx: ValidationContext) -> list[ValidationMessage]:
    """Ensure the `## children` list is ordered folders first, then files.

    Within each group (folders vs files), entries must be sorted using Python
    string ordering. Missing files/directories are skipped and handled by
    the dedicated index_children_missing.
    """
    errors: list[ValidationMessage] = []
    if ctx.path.name.lower() != "index.md":
        return errors

    section = _extract_children_section(ctx.text)
    if not section:
        return errors

    entries: list[tuple[bool, str, int]] = []
    base_dir = ctx.path.parent
    for line_no, line in section:
        stripped = line.strip()
        if not stripped or stripped.startswith("<!--"):
            continue
        link = parse_list_link(stripped)
        if link is None:
            # ignore formatting errors; those are handled by other rules
            continue
        href = link.destination.strip()
        # Skip entries where the path doesn't exist
        if not await _path_exists(href, base_dir):
            continue
        # Default to file unless the path actually resolves to a folder (or an index.md)
        is_folder = await _is_folder_link(href, base_dir, allow_index_as_folder=True)
        entries.append((is_folder, href, line_no))

    # Ensure all folders come before any files
    seen_file = False
    for is_folder, href, line_no in entries:
        if seen_file and is_folder:
            errors.append(
                ValidationMessage(
                    "index_children_order",
                    "folder entries in children section must come before file entries",
                    line=line_no,
                    col=1,
                )
            )
            # Only report once for the first violation
            break
        if not is_folder:
            seen_file = True

    # Check alphabetical ordering within each subgroup (folders and files)
    for group_name, group_entries in (
        ("folder", [e for e in entries if e[0]]),
        (
            "file",
            [e for e in entries if not e[0]],
        ),
    ):
        keys = [href for _, href, _ in group_entries]
        sorted_keys = sorted(keys)
        if keys != sorted_keys and keys:
            # Find the first out-of-order entry
            for (is_folder, href, line_no), expected in zip(group_entries, sorted_keys):
                if href != expected:
                    errors.append(
                        ValidationMessage(
                            "index_children_order",
                            f"{group_name.capitalize()} entries in children section must be in Python alphabetical order; expected '{expected}'",
                            line=line_no,
                            col=1,
                        )
                    )
                    break
            break
    return errors


async def _is_folder_link(
    href: str, base: Path, *, allow_index_as_folder: bool = True
) -> bool:
    """Return True if *href* refers to a folder (or folder index) on disk.

    A link is treated as a folder link if it points to an existing directory.
    If *allow_index_as_folder* is True, a link that resolves to an existing
    ``index.md`` file is also treated as a folder (useful for sorting in
    children sections).  Otherwise, ``index.md`` is treated as a regular file.
    """

    # Decode percent-encoded components (e.g. %20 → space)
    unquoted = unquote(href)
    # Remove any fragment/query portion
    unquoted = re.split(r"[#?]", unquoted, maxsplit=1)[0]
    if not unquoted:
        return False

    # Skip obvious external URLs
    if re.match(r"^[a-zA-Z]+://", unquoted):
        return False

    # If the link explicitly has a trailing slash, treat as folder
    if unquoted.endswith("/"):
        return True

    # anyio Path methods are async; use them directly. The mirrored tree
    # counts: a folder that exists only across the mirror is still a folder.
    for candidate_base in (base, _mirror_base(base)):
        candidate = await (candidate_base / unquoted).resolve()
        if await candidate.is_dir():
            return True
        if (
            allow_index_as_folder
            and await candidate.is_file()
            and candidate.name == "index.md"
        ):
            return True
    return False


@RULE_REGISTRY.register()
async def index_children_missing(
    ctx: ValidationContext,
) -> list[ValidationMessage]:
    """Check for missing files/directories in the `## children` list.

    Identifies links in the children section that do not exist on disk and
    suggests either removing the link (if not wanted) or creating the file/
    directory (if wanted). Excludes folders without index.md (handled by
    index_children_missing_index).
    """
    errors: list[ValidationMessage] = []
    if ctx.path.name.lower() != "index.md":
        return errors

    section = _extract_children_section(ctx.text)
    if not section:
        return errors

    base_dir = ctx.path.parent
    for line_no, line in section:
        stripped = line.strip()
        if not stripped or stripped.startswith("<!--"):
            continue
        link = parse_list_link(stripped)
        if link is None:
            # ignore formatting errors; those are handled by other rules
            continue
        href = link.destination.strip()
        # Skip this if it's a folder-without-index case (handled by another rule)
        if await _is_folder_without_index_md(href, base_dir):
            continue
        # Check if the path exists
        if not await _path_exists(href, base_dir):
            errors.append(
                ValidationMessage(
                    "index_children_missing",
                    f"linked file/directory not found: '{href}'; either remove the link if not wanted or create the file/directory if desired",
                    line=line_no,
                    col=1,
                    severity=Severity.WARNING,
                )
            )
    return errors


@RULE_REGISTRY.register()
async def index_children_missing_index(
    ctx: ValidationContext,
) -> list[ValidationMessage]:
    """Check for links to index.md in folders that lack index.md.

    Detects when a children link points to index.md in a folder that exists
    but does not contain an index.md file. Suggests either creating the
    index.md file or changing the link to point to the folder instead.
    Note: attachments/ typically should not have index.md.
    """
    errors: list[ValidationMessage] = []
    if ctx.path.name.lower() != "index.md":
        return errors

    section = _extract_children_section(ctx.text)
    if not section:
        return errors

    base_dir = ctx.path.parent
    for line_no, line in section:
        stripped = line.strip()
        if not stripped or stripped.startswith("<!--"):
            continue
        link = parse_list_link(stripped)
        if link is None:
            continue
        href = link.destination.strip()
        # Check if this is a folder-without-index case
        if await _is_folder_without_index_md(href, base_dir):
            errors.append(
                ValidationMessage(
                    "index_children_missing_index",
                    f"folder '{href}' exists but lacks index.md; either create index.md "
                    "or change the link to the folder without /index.md "
                    "(note: attachments/ folders typically should not have index.md)",
                    line=line_no,
                    col=1,
                    severity=Severity.WARNING,
                )
            )
    return errors


@RULE_REGISTRY.register()
async def index_courses_missing(ctx: ValidationContext) -> list[ValidationMessage]:
    """Check for missing directories in the `## courses` section of an index.md.

    Course entries link to a course directory only while that directory
    exists, so a link whose target is gone (or was never created) is reported
    to be either unlinked or completed by ingesting the course.  Only
    ``index.md`` files are checked, and fragment-only, mail, and external
    links are ignored.  Links inside `## children` stay the children rules'
    responsibility, so nothing is reported twice.
    """
    errors: list[ValidationMessage] = []
    if ctx.path.name.lower() != "index.md":
        return errors

    section = _extract_named_h2_section(ctx.text, "courses")
    if not section:
        return errors

    base_dir = ctx.path.parent
    for line_no, line in section:
        if line.strip().startswith("<!--"):
            continue
        for link in iter_inline_links(line):
            href = link.destination.strip()
            if not href or href.startswith(("#", "mailto:")) or "://" in href:
                continue
            if not await _path_exists(href, base_dir):
                errors.append(
                    ValidationMessage(
                        "index_courses_missing",
                        f"linked course directory not found: '{href}'; either remove the link if not wanted or create the directory if desired",
                        line=line_no,
                        col=1,
                        severity=Severity.WARNING,
                    )
                )
    return errors


@RULE_REGISTRY.register()
async def folder_link_trailing_slash(
    ctx: ValidationContext,
) -> list[ValidationMessage]:
    """Ensure markdown links to folders end with a trailing slash.

    This applies to any file, not just index.md, and helps keep links
    consistent between folder-style references and file-style references.
    """
    errors: list[ValidationMessage] = []
    base_dir = ctx.path.parent

    for link in iter_inline_links(ctx.text):
        display = link.text.strip()
        href = link.destination.strip()
        if not href or href.startswith("#"):
            continue
        if re.match(r"^[a-zA-Z]+://", href):
            continue
        if await _is_folder_link(href, base_dir, allow_index_as_folder=False):
            if not href.endswith("/"):
                line_no, col, col_end = locate_range(
                    ctx.text, link.destination_start, len(link.destination)
                )
                errors.append(
                    ValidationMessage(
                        "folder_link_trailing_slash",
                        "links to folders must end with a trailing slash",
                        line=line_no,
                        col=col,
                        col_end=col_end,
                    )
                )
            elif not display.endswith("/"):
                line_no, col, col_end = locate_range(
                    ctx.text, link.text_start, len(link.text)
                )
                errors.append(
                    ValidationMessage(
                        "folder_link_trailing_slash",
                        "folder link display text should end with a trailing slash",
                        line=line_no,
                        col=col,
                        col_end=col_end,
                    )
                )
    return errors


@RULE_REGISTRY.register()
def index_semester_order(ctx: ValidationContext) -> list[ValidationMessage]:
    """Verify chronological ordering of semester headings in index.md.

    Parses '### YYYY term' headings and ensures each is later than the
    previous.  Emits an error on the first out-of-order heading.
    """
    errors: list[ValidationMessage] = []
    if ctx.path.name.lower() != "index.md":
        return errors
    semesters: list[tuple[int, int, str]] = []
    # Within one semester year the terms run spring, summer, fall, then winter,
    # so `### 2023 winter` follows `### 2023 fall` rather than preceding it.
    term_map = {"spring": 1, "summer": 2, "fall": 3, "winter": 4}
    # A recurrent course puts the semester in a level-2 header and repeats it in
    # every session heading; a one-off course has no semester headers at all.
    level = "##" if is_recurrent_index(ctx.text) else "###"
    pattern = re.compile(rf"^{level}\s+(\d{{4}})\s+([A-Za-z]+)")
    for line in ctx.text.splitlines():
        m = pattern.match(line)
        if m:
            year = int(m.group(1))
            term = m.group(2).lower()
            order = term_map.get(term)
            if order:
                semesters.append((year, order, line))
    for i in range(1, len(semesters)):
        if semesters[i][:2] < semesters[i - 1][:2]:
            msg = f"semester headings are not in chronological order ({semesters[i][2]} comes before {semesters[i - 1][2]})"
            lines = ctx.text.splitlines()
            try:
                line_no = lines.index(semesters[i][2]) + 1
            except ValueError:
                line_no = None
            col_no = 1 if line_no is not None else None
            errors.append(
                ValidationMessage("index_semester_order", msg, line=line_no, col=col_no)
            )
            break
    return errors


# session-related -----------------------------------------------------------

"""Expected session-heading shape for a one-off course."""
_SESSION_HEADING_EXPECTED = (
    "## week N type number (e.g. week 1 lecture 1, week 1 lecture 2)"
)

"""Expected session-heading shape for a recurrent course."""
_RECURRENT_HEADING_EXPECTED = (
    "### YYYY term week N type number (e.g. ### 2026 fall week 1 tutorial 1)"
)

"""Regex matching any heading that looks like a session heading, valid or not.

Requires the heading to start with ``week N`` once an optional ``YYYY term``
prefix is stripped, so an unrelated heading that merely mentions a week
(e.g. ``## revision week 2 plan``) is never mistaken for a session heading.
"""
_SESSION_HEADING_CANDIDATE = re.compile(
    r"^#{2,3}\s+(?:(?:" + SEMESTER_RE + r")\s+)?week\s+\d+.*$",
    re.IGNORECASE | re.MULTILINE,
)


@RULE_REGISTRY.register()
def session_heading_format(ctx: ValidationContext) -> list[ValidationMessage]:
    """Require session headings to match the course's session-heading format.

    A one-off course uses ``## week N type number``; a recurrent course
    (``- status: recurrent``) uses ``### YYYY term week N type number``,
    one level deeper and carrying the semester.  Allowed types are lecture,
    lab, and tutorial, each always followed by its ordinal inside the week,
    so the first session of a week carries ``1`` rather than being left
    unnumbered.

    Invalid: ``## week 3 no class``, ``## week 3 (Lunar New Year)``, ``## week 3``
    (no type), ``## week 1 lecture`` (no ordinal), and either shape used at
    the wrong level, with a semester the course does not use, or without the
    semester it does.  Status belongs in the metadata only.  Uses the mistune
    AST to skip matches inside code blocks.
    """
    errors: list[ValidationMessage] = []
    text = ctx.text
    ast = ctx.ast
    recurrent = is_recurrent_index(text)
    expected = _RECURRENT_HEADING_EXPECTED if recurrent else _SESSION_HEADING_EXPECTED
    for m in _SESSION_HEADING_CANDIDATE.finditer(text):
        if _is_inside_code_block(m.start(), text, ast):
            continue
        line = m.group(0).rstrip()
        shape = SESSION_HEADING_RE.fullmatch(line)
        if shape is not None:
            level_ok = shape.group("level") == ("###" if recurrent else "##")
            semester_ok = bool(shape.group("semester")) == recurrent
            if level_ok and semester_ok:
                continue
        line_no, col, col_end = locate_range(text, m.start(), len(line))
        errors.append(
            ValidationMessage(
                "session_heading_format",
                f"invalid session heading; use {expected}; status has no bearing on heading",
                line=line_no,
                col=col,
                col_end=col_end,
            )
        )
    return errors


@RULE_REGISTRY.register()
def session_semester_match(ctx: ValidationContext) -> list[ValidationMessage]:
    """Require a recurrent course's sessions to sit under their own semester header.

    Each ``### YYYY term week N type`` heading must follow a ``## YYYY term``
    header naming the same semester.  A session heading that omits its semester
    is left to ``session_heading_format``, which already reports it.
    """
    errors: list[ValidationMessage] = []
    text = ctx.text
    if not is_recurrent_index(text):
        return errors
    semesters = list(_iter_semester_headers(text, ctx.ast))
    cursor = 0
    current: str | None = None
    for header in ctx.session_headers:
        while cursor < len(semesters) and semesters[cursor][1] < header.pos:
            current = semesters[cursor][0]
            cursor += 1
        if not header.semester:
            continue
        if current is None:
            msg = (
                f"session {header.heading!r} is not under a '## <YYYY term>' "
                "semester header"
            )
        elif current != header.semester:
            msg = (
                f"session {header.heading!r} names {header.semester!r} but sits "
                f"under '## {current}'"
            )
        else:
            continue
        line, col, col_end = locate_range(ctx.text, header.pos, len(header.heading))
        errors.append(
            ValidationMessage(
                "session_semester_match",
                msg,
                line=line,
                col=col,
                col_end=col_end,
            )
        )
    return errors


@RULE_REGISTRY.register()
def session_duplicate_heading(ctx: ValidationContext) -> list[ValidationMessage]:
    """Detect duplicate session headings within a file.

    If the same (semester, week, type) combination appears more than once,
    emit an error pointing at the repeated header.  The semester is part of the
    key, so a recurrent course may reuse week numbers across its terms.
    """
    errors: list[ValidationMessage] = []
    seen_pairs: dict[tuple[str, str, str], int] = {}
    for header in ctx.session_headers:
        pair = (header.semester, header.week, header.type)
        if pair in seen_pairs:
            line, col, col_end = locate_range(ctx.text, header.pos, len(header.heading))
            errors.append(
                ValidationMessage(
                    "session_duplicate_heading",
                    f"duplicate session heading {header.heading!r} ({_session_label(header)})",
                    line=line,
                    col=col,
                    col_end=col_end,
                )
            )
        seen_pairs[pair] = header.pos
    return errors


@RULE_REGISTRY.register()
def session_datetime_order(ctx: ValidationContext) -> list[ValidationMessage]:
    """Check that session datetimes are strictly increasing.

    Iterates through session headers in file order, parsing any ``datetime:``
    field and ensuring it is later than the previous session's datetime.
    """
    errors: list[ValidationMessage] = []
    last_datetime = None
    text = ctx.text
    ast = ctx.ast
    for header in ctx.session_headers:
        end = _get_section_end(text, header.pos, header.heading, ast)
        section = text[header.pos : end]
        mdt = re.search(r"^\s*-\s*datetime:\s*(\S+)", section, re.MULTILINE)
        if mdt:
            dt = mdt.group(1)
            if last_datetime and dt < last_datetime:
                line, col, col_end = locate_range(
                    ctx.text, header.pos, len(header.heading)
                )
                errors.append(
                    ValidationMessage(
                        "session_datetime_order",
                        f"session {header.heading!r} has datetime {dt} not after previous session",
                        line=line,
                        col=col,
                        col_end=col_end,
                    )
                )
            last_datetime = dt
    return errors


# session topic rules -------------------------------------------------------


@RULE_REGISTRY.register()
def session_missing_topic(ctx: ValidationContext) -> list[ValidationMessage]:
    """Flag sessions that have a datetime but are missing a topic.

    This rule applies only when the session is not marked 'unscheduled' and
    not a no-class day (status: no class, or status: public holiday / public
    holiday: <name>).  No-class days omit topic per skill conventions.
    """
    errors: list[ValidationMessage] = []
    text = ctx.text
    ast = ctx.ast
    for header in ctx.session_headers:
        end = _get_section_end(text, header.pos, header.heading, ast)
        section = text[header.pos : end]
        if re.search(r"^\s*-\s*datetime:", section, re.MULTILINE):
            # skip unscheduled sessions
            if "status:" in section and re.search(
                r"status:\s*unscheduled", section, re.IGNORECASE
            ):
                continue
            # skip no-class days (topic omitted per skill)
            if "status:" in section and (
                re.search(r"status:\s*no\s+class", section, re.IGNORECASE)
                or re.search(r"status:\s*public\s+holiday", section, re.IGNORECASE)
            ):
                continue
            if "topic:" not in section:
                line, col, col_end = locate_range(
                    ctx.text, header.pos, len(header.heading)
                )
                errors.append(
                    ValidationMessage(
                        "session_missing_topic",
                        f"session {header.heading!r} has a datetime but no topic field",
                        line=line,
                        col=col,
                        col_end=col_end,
                    )
                )
    return errors


"""Phrases that name the material a class used rather than what it taught.

A ``- topic:`` records the subject of a session. ``class note 5``, ``notes #5
and #6``, ``handout``, ``slides``, and ``the remaining material`` all narrate
the source instead, which is the defect the notes forbid, and a topic written
that way usually hides a session whose content was never mapped onto notes.
"""
_TOPIC_SOURCE_UNIT_RE = re.compile(
    r"class\s*notes?"
    r"|notes?\s*#"
    r"|remaining\s+material"
    r"|\bhandouts?\b"
    r"|\bslides?\b"
    r"|\blecture\s+deck\b"
    r"|\blecture\s+recording\b",
    re.IGNORECASE,
)


@RULE_REGISTRY.register()
def session_topic_source_unit(ctx: ValidationContext) -> list[ValidationMessage]:
    """Flag a topic that names the source material instead of the subject.

    The course ``index.md`` records what each class taught. Naming the unit
    that carried the material states where the knowledge came from, and a
    session described only that way usually lists no notes or sections either,
    which is how a note's content ends up credited to a single class.
    """
    errors: list[ValidationMessage] = []
    text = ctx.text
    for header in ctx.session_headers:
        end = _get_section_end(text, header.pos, header.heading, ctx.ast)
        section = text[header.pos : end]
        m = re.search(r"^(\s*-\s*topic:\s*)(.+?)\s*$", section, re.MULTILINE)
        if m is None or not _TOPIC_SOURCE_UNIT_RE.search(m.group(2)):
            continue
        line, col, col_end = locate_range(
            ctx.text, header.pos + m.start(2), len(m.group(2))
        )
        errors.append(
            ValidationMessage(
                "session_topic_source_unit",
                f"session {header.heading!r} names the source material in its "
                "topic; state what the class taught",
                line=line,
                col=col,
                col_end=col_end,
            )
        )
    return errors


@RULE_REGISTRY.register()
def session_unscheduled_with_topic(ctx: ValidationContext) -> list[ValidationMessage]:
    """Detect sessions marked unscheduled that nevertheless declare a topic.

    Before the refactor this was handled inside ``session_topic_presence``
    alongside the missing-topic check.  Splitting it makes the validator's
    output and any automated commit messages far easier to interpret.
    """
    errors: list[ValidationMessage] = []
    text = ctx.text
    ast = ctx.ast
    for header in ctx.session_headers:
        end = _get_section_end(text, header.pos, header.heading, ast)
        section = text[header.pos : end]
        if re.search(r"^\s*-\s*datetime:", section, re.MULTILINE):
            if "status:" in section and re.search(
                r"status:\s*unscheduled", section, re.IGNORECASE
            ):
                if "topic:" in section:
                    line, col, col_end = locate_range(
                        ctx.text, header.pos, len(header.heading)
                    )
                    errors.append(
                        ValidationMessage(
                            "session_unscheduled_with_topic",
                            f"session {header.heading!r} has status unscheduled but also a topic",
                            line=line,
                            col=col,
                            col_end=col_end,
                        )
                    )
    return errors


@RULE_REGISTRY.register()
def session_venue_presence(ctx: ValidationContext) -> list[ValidationMessage]:
    """Flag sessions with a datetime but missing a venue field.

    Applies to any session entry; location absence is considered an error.
    """
    errors: list[ValidationMessage] = []
    text = ctx.text
    ast = ctx.ast
    for header in ctx.session_headers:
        end = _get_section_end(text, header.pos, header.heading, ast)
        section = text[header.pos : end]
        if (
            re.search(r"^\s*-\s*datetime:", section, re.MULTILINE)
            and "venue:" not in section
        ):
            line, col, col_end = locate_range(ctx.text, header.pos, len(header.heading))
            errors.append(
                ValidationMessage(
                    "session_venue_presence",
                    f"session {header.heading!r} has a datetime but no venue",
                    line=line,
                    col=col,
                    col_end=col_end,
                )
            )
    return errors


"""Regex matching the statuses a session of a recurrent course may carry.

Every session of a recurrent course is optional; a meeting that did not take
place keeps a gap marker instead.
"""
_OPTIONAL_STATUS_RE = re.compile(
    r"optional|unscheduled|no\s+class|public\s+holiday|canceled", re.IGNORECASE
)


@RULE_REGISTRY.register()
def session_optional_status(ctx: ValidationContext) -> list[ValidationMessage]:
    """Require a recurrent course's sessions to be marked optional.

    Every lecture, lab, and tutorial of a recurrent course is optional and none
    is assumed to be attended, so its ``status:`` must read ``optional``.  A
    meeting that did not take place keeps its gap marker instead: unscheduled,
    no class, public holiday, or canceled.
    """
    errors: list[ValidationMessage] = []
    text = ctx.text
    if not is_recurrent_index(text):
        return errors
    for header in ctx.session_headers:
        end = _get_section_end(text, header.pos, header.heading, ctx.ast)
        section = text[header.pos : end]
        m = re.search(r"^\s*-\s*status:\s*(.+?)\s*$", section, re.MULTILINE)
        if m is None:
            msg = (
                f"session {header.heading!r} has no status; a recurrent "
                "course's sessions are optional"
            )
        elif not _OPTIONAL_STATUS_RE.search(m.group(1)):
            msg = (
                f"session {header.heading!r} has status {m.group(1)!r}; a "
                "recurrent course's sessions are optional (or use a gap marker)"
            )
        else:
            continue
        line, col, col_end = locate_range(text, header.pos, len(header.heading))
        errors.append(
            ValidationMessage(
                "session_optional_status", msg, line=line, col=col, col_end=col_end
            )
        )
    return errors


@RULE_REGISTRY.register()
def session_next_lecture_remark(ctx: ValidationContext) -> list[ValidationMessage]:
    """Warn when a session entry mentions 'next lecture/week/class'.

    Such remarks are discouraged except for major grading events.
    """
    errors: list[ValidationMessage] = []
    text = ctx.text
    ast = ctx.ast
    for header in ctx.session_headers:
        end = _get_section_end(text, header.pos, header.heading, ast)
        section = text[header.pos : end]
        if re.search(r"next\s+(lecture|week|class)", section, re.IGNORECASE):
            line, col, col_end = locate_range(ctx.text, header.pos, len(header.heading))
            errors.append(
                ValidationMessage(
                    "session_next_lecture_remark",
                    f"session {header.heading!r} contains a 'next lecture/next week' remark; remove unless major grading event",
                    line=line,
                    col=col,
                    col_end=col_end,
                )
            )
    return errors


@RULE_REGISTRY.register()
def session_exam_order(ctx: ValidationContext) -> list[ValidationMessage]:
    """Enforce that midterm/final sections come after other sessions.

    Scans for the first exam heading and flags any later session entries that
    occur before it in the file order.  Uses the mistune AST to skip false-
    positive matches inside code blocks.
    """
    errors: list[ValidationMessage] = []
    text = ctx.text
    ast = ctx.ast
    exam_idx = None
    for m in re.finditer(
        r"^##\s+(midterm|final)\b", text, re.IGNORECASE | re.MULTILINE
    ):
        if _is_inside_code_block(m.start(), text, ast):
            continue
        exam_idx = m.start()
        break
    if exam_idx is not None:
        for header in ctx.session_headers:
            if header.pos > exam_idx:
                line, col = locate(ctx.text, header.pos)
                errors.append(
                    ValidationMessage(
                        rule_id="session_exam_order",
                        msg="exam section appears before some lecture/lab/tutorial entries — exams should be placed after other sessions",
                        line=line,
                        col=col,
                    )
                )
                break
    return errors


# header and flashcard style --------------------------------------------------

"""Submission content pages, which hold Canvas metadata rather than concepts."""
_SUBMISSION_CONTENT_FILES = frozenset({"lab.md", "tutorial.md", "lecture.md"})


def _flashcard_rule_exempt(path: Path) -> bool:
    """Return whether *path* is out of scope for the flashcard rules.

    Index and AGENTS pages list or instruct rather than teach, and a question
    page records a question with its solution rather than stating cards.
    """
    name = path.name.lower()
    parent_parts = [part.casefold() for part in path.parts[:-1]]
    return (
        name in {"index.md", "questions.md", "agents.md"} or "questions" in parent_parts
    )


"""A blockquote list item labelled solution, explanation or annotation, the QA answer slot.

`re.MULTILINE` lets a caller search a whole paragraph for such a line, which
is how a question block is recognized; a caller matching one line gets the
same result with or without it.
"""
_SOLUTION_LABEL_RE = re.compile(
    r"^[ \t]*>[ \t]*(?:-[ \t]*)?_?"
    r"(?P<label>solution|explanation|annotation|answer)"
    r"(?:\._|[ \t]*:)(?=[ \t]|$)",
    re.IGNORECASE | re.MULTILINE,
)
"""A blockquote opening display math or an aligned environment, not a question."""
_DISPLAY_MATH_BLOCK_RE = re.compile(
    r"^[ \t]*>[ \t]*(?:\$\$|\\\[|\\begin\{(?:aligned|align|gathered|split)\})"
)

"""An HTML comment inside a line, which states nothing to the reader."""
_HTML_COMMENT_RE = re.compile(r"<!--.*?-->")


def _mask_html_comments(text: str) -> str:
    """Return *text* with each HTML comment blanked to spaces of its own length.

    A comment on an answer line is a suppression directive or a Markdown
    separator, and a card never shows it, so no rule that measures the line's
    prose may read it.  The replacement keeps the text's length, since a cloze
    span and a reported column are measured against the whole line and would
    shift if the comment were cut out.
    """
    return _HTML_COMMENT_RE.sub(lambda match: " " * len(match.group(0)), text)


def _iter_blockquote_blocks(text: str) -> Iterator[tuple[int, str]]:
    """Yield ``(start_offset, block_text)`` for each run of blockquote lines.

    A block is a maximal run of consecutive lines beginning with ``>``. The
    offset is where the run starts in *text*, so a caller can hand it to
    :func:`locate` to report a position.
    """
    offset = 0
    block_start: int | None = None
    for line in text.splitlines(keepends=True):
        if line.startswith(">"):
            if block_start is None:
                block_start = offset
        elif block_start is not None:
            yield block_start, text[block_start:offset]
            block_start = None
        offset += len(line)
    if block_start is not None:
        yield block_start, text[block_start:offset]


def _block_has_solution(block_text: str) -> bool:
    """Return whether a blockquote block carries a solution or explanation item."""
    return any(_SOLUTION_LABEL_RE.match(line) for line in block_text.splitlines())


def _split_answer_label(line: str) -> tuple[str | None, str]:
    """Split a blockquoted answer line into its label and its own words.

    A question block's answer line opens with ``- solution:``,
    ``- explanation:`` or ``- annotation:``. That label, with the quote marker
    and the list marker around it, names the answer slot and hides nothing, so
    it is markup rather than content. Returns ``(label, text)``: *label* is the
    lowercased slot name when the line carries one, and *text* is what follows
    its colon, with any HTML comment in it blanked. A line without a label
    comes back unchanged, with ``None``.

    The older shapes are judged in the same slot: ``> Solution:`` and
    ``> Answer:`` are the solution, and ``> Explanation:`` or
    ``> _Explanation._`` is the explanation, so a lead-in left in a note
    answers to the rules that shape its slot.
    """
    match = _SOLUTION_LABEL_RE.match(line)
    if match is None:
        return None, line
    label = match.group("label").lower()
    if label == "answer":
        label = "solution"
    return label, _mask_html_comments(line[match.end() :])


"""A line indented past the quote marker, which continues the item above it."""
_ANSWER_CONTINUATION_RE = re.compile(r"^>(?P<gap>[ \t]{2,})(?P<content>\S.*)$")

"""A blockquoted list item of any label, such as ``- note:``.

Only three labels are answer slots, but a block may carry other labelled items
beside them, and one of those starts a new item rather than continuing the one
above it.
"""
_ANY_LABEL_RE = re.compile(r"^[ \t]*>[ \t]*(?:-[ \t]*)?[A-Za-z][\w /-]*[ \t]*:")

"""A line break inside an answer item, written as the tag itself."""
_BR_TAG_RE = re.compile(r"<br\s*/?>", re.IGNORECASE)


"""One line of an answer item.

Its offset, its raw line, the text it contributes, that text's column in the raw
line, and whether a blank quote line precedes it.
"""
AnswerLine = tuple[int, str, str, int, bool]


def _answer_item_records(
    lines: Sequence[tuple[int, str]],
) -> Iterator[tuple[str, list[AnswerLine]]]:
    """Yield ``(label, records)`` for each answer item of a blockquote block.

    *records* holds the item's own line and every continuation line below it.
    A continuation is a line indented past the quote marker, or a blank quote
    line that an indented line follows; a line at the marker's own margin
    carries no label and states nothing about the item, so the item ends there.
    Only the labelled line and its continuations are one item, which is why a
    step never needs a second ``- explanation:``.
    """
    index = 0
    while index < len(lines):
        offset, line = lines[index]
        label, text = _split_answer_label(line)
        if label is None:
            index += 1
            continue
        records: list[AnswerLine] = [(offset, line, text, len(line) - len(text), False)]
        index += 1
        blank = False
        while index < len(lines):
            offset, line = lines[index]
            if _split_answer_label(line)[0] is not None or _ANY_LABEL_RE.match(line):
                break
            match = _ANSWER_CONTINUATION_RE.match(line)
            if match is None:
                if line.strip() == ">":
                    blank = True
                    index += 1
                    continue
                break
            content = match.group("content")
            records.append(
                (
                    offset,
                    line,
                    _mask_html_comments(content),
                    line.index(content),
                    blank,
                )
            )
            blank = False
            index += 1
        yield label, records


def _answer_items(
    lines: Sequence[tuple[int, str]],
) -> Iterator[tuple[int, str, str, int]]:
    """Yield ``(offset, label, text, line_count)`` for each answer item.

    *text* joins the item's lines with one space, the way a reader sees them,
    with each ``<br/>`` dropped since it is the break rather than a word of
    it.  *line_count* counts the item's content lines, so a caller can tell a
    single-line answer from one written across lines; a paragraph break does
    not make a line of its own.
    """
    for label, records in _answer_item_records(lines):
        pieces = [_BR_TAG_RE.sub(" ", text).strip() for _, _, text, _, _ in records]
        pieces = [piece for piece in pieces if piece]
        yield records[0][0], label, " ".join(pieces), len(pieces)


def _answer_line_labels(text: str) -> dict[int, tuple[str, str, int]]:
    """Return ``line_no -> (label, text, text_start)`` for every answer item line.

    A continuation line carries no label of its own, so a rule reporting on a
    line needs the label of the item it belongs to.  *text* is the line's own
    text after its label or its indent, and *text_start* is that text's
    column, which keeps a reported column on the line it belongs to.
    """
    labelled: dict[int, tuple[str, str, int]] = {}
    block: list[tuple[int, str]] = []
    for index, raw in enumerate(text.splitlines(), start=1):
        if raw.startswith(">"):
            block.append((index, raw))
            continue
        if block:
            _collect_answer_lines(block, labelled)
            block = []
    if block:
        _collect_answer_lines(block, labelled)
    return labelled


def _collect_answer_lines(
    block: list[tuple[int, str]], labelled: dict[int, tuple[str, str, int]]
) -> None:
    """Fill *labelled* with the answer lines of one blockquote block.

    *block* pairs each line with its own line number, which is the key the
    records carry, so a continuation line is labelled under the number it
    actually sits on.
    """
    for _label, records in _answer_item_records(block):
        for line_no, _raw, line_text, text_start, _blank in records:
            labelled[line_no] = (_label, line_text, text_start)


def _clozes_answer_whole(line: str, text: str) -> bool:
    """Return whether one cloze holds *text* whole, punctuation and all.

    *line* is the whole line and *text* the words after an answer's label, so
    the cloze's span is measured against the line.  Only whitespace may sit
    around the cloze: the item is then one card with nothing visible to prompt
    it.  A line with text outside the cloze, a visible lead-in or a trailing
    word, leaves that text for the reader to recall without a blank.
    """
    _, spans, _, _, _ = _scan_cloze_tokens(line)
    return len(spans) == 1 and text.strip() == line[spans[0][0] : spans[0][1] + 3]


def _block_is_display_math(block_text: str) -> bool:
    """Return whether a blockquote block opens with display math or an align environment."""
    first = block_text.splitlines()[0] if block_text.splitlines() else ""
    return bool(_DISPLAY_MATH_BLOCK_RE.match(first))


"""A rule, a markdownlint comment, or the flashcard marker line: no content of its own."""
_NON_QA_IGNORED_RE = re.compile(
    r"^\s*(?:---|<!--.*-->|Flashcards for this section are as follows:)\s*$",
    re.IGNORECASE,
)


def _section_has_non_qa_content(section: str) -> bool:
    """Return whether *section* holds anything besides its question blocks.

    Every blockquote block is a question block, so all of them come out and
    only the surrounding text is judged. Blank lines, ``---``,
    ``<!-- markdownlint ... -->`` comments, and the flashcard marker line
    carry no content of their own, so they do not count either. Whatever is
    left is prose, a list, a table, an image, or a code fence, and it needs a
    flashcard block of its own.
    """
    residue: list[str] = []
    cursor = 0
    for offset, block in _iter_blockquote_blocks(section):
        residue.append(section[cursor:offset])
        cursor = offset + len(block)
    residue.append(section[cursor:])
    return any(
        line.strip() and not _NON_QA_IGNORED_RE.match(line)
        for line in "".join(residue).splitlines()
    )


"""One front-matter-style line of a submission note's title block."""
_METADATA_LINE_RE = re.compile(
    r"^[ \t]*(?:-[ \t]*)?(?:HKUST .*|parent:.*|title:.*|due:.*|points:.*|grade:.*"
    r"|submitting:.*|No additional details were added.*)$"
)


def _section_is_metadata_only(section: str) -> bool:
    """Return whether a heading body holds only submission metadata.

    A submission note opens with a title block listing the course and session
    identifier, a parent link, and whatever the LMS recorded about the
    assignment. None of that is a fact a reader is asked to recall, and a card
    built from it would test whether the note knows its own file name. Such a
    heading groups the sections beneath it, the same role as a blank one.
    """
    lines = [line for line in section.splitlines() if line.strip()]
    if not lines:
        return False
    return all(
        line.strip() == "---" or _METADATA_LINE_RE.match(line.strip()) for line in lines
    )


# This rule was originally added in response to a validator failure when
# a user created a 'numerical examples' section in ELEC 1100.  The
# accompanying SKILL.md documentation now points back to this clause as a
# worked example of how to extend the validator.
@RULE_REGISTRY.register()
def section_example_heading(ctx: ValidationContext) -> list[ValidationMessage]:
    """Error when a section heading contains "example".
    Integrate examples into relevant conceptual sections instead.
    """
    errors: list[ValidationMessage] = []
    for m in _iter_regex_headings_filtered_by_ast(ctx.text, ctx.ast):
        hdr_text = m.group(2)
        if re.search(r"\bexamples?\b(?!-)", hdr_text, re.IGNORECASE):
            start = m.start()
            hdr = m.group(0)
            line, col, col_end = locate_range(ctx.text, start, len(hdr))
            errors.append(
                ValidationMessage(
                    "section_example_heading",
                    "section heading contains the word 'example' (e.g. an isolated Examples subsection). "
                    "Stand‑alone example sections are discouraged – integrate the illustrative material into the relevant conceptual "
                    "paragraphs rather than copying the course layout verbatim.  Do *not* suppress two_sided_calc_warning or one_sided_calc_warning when the word "
                    "example appears; the presence of examples signals numeric context that the calculator rules should enforce. "
                    "If you genuinely require a separate examples block, add a clear justification using a suppression comment.",
                    line=line,
                    col=col,
                    col_end=col_end,
                )
            )
    return errors


"""Characters after which a sentence-initial capital is not a name."""
_NOT_A_NAME_PRECEDERS = frozenset(".!?:;»”'\")]*_-|")

"""A word with a letter or digit and optionally an internal capital or hyphen."""
_HEADING_WORD = re.compile(r"[^\W\d_][\w'\u2019-]*", re.UNICODE)


def _opens_with_capital_that_is_not_a_name(word: str, text: str) -> bool:
    """True when a heading's first word is an ordinary word in capitals.

    An acronym or initialism (``PWM``, ``AI``) is capitalized by nature, and a
    word built with an internal capital or digit (``IPv4``, ``ExifTool``) is a
    name by construction, so both are accepted.  Any other capitalized first
    word has to earn it: the note must never write the word lowercase in plain
    prose, and it must capitalize it somewhere other than a line's or a
    sentence's start.  Anything short of that is reported, because a warning an
    author suppresses is cheaper than a title-case heading that slips through.
    """
    if len(word) >= 2 and word.isupper():
        return False
    if re.search(r"[A-Z0-9]", word[1:]):
        return False
    base = re.sub(r"['\u2019]s$", "", word.split("-")[0])
    if not base or not base[0].isupper():
        return False
    prose = "\n".join(line for line in text.splitlines() if not line.startswith("#"))
    # Code spans, link destinations, and bare URLs hold identifiers rather than
    # prose: ``numpy`` inside backticks is a package name, not a lowercase use.
    prose = re.sub(r"`[^`]*`", " ", prose)
    prose = re.sub(r"\]\([^)]*\)", " ", prose)
    prose = re.sub(r"<?https?://\S+>?", " ", prose)
    if re.search(rf"(?<![\w'\u2019]){re.escape(base.lower())}(?![\w])", prose):
        return True
    for m in re.finditer(rf"(?<![\w'\u2019]){re.escape(base)}(?![\w])", prose):
        before = prose[: m.start()].rstrip()
        if before and before[-1] not in _NOT_A_NAME_PRECEDERS:
            return False
    return True


@RULE_REGISTRY.register()
def header_style(ctx: ValidationContext) -> list[ValidationMessage]:
    """Warn when a non-index header opens on an ordinary capitalized word.

    Proper nouns and acronyms keep their capital, so they pass; non-cased
    scripts (CJK, etc.) are exempt.
    """
    errors: list[ValidationMessage] = []
    if ctx.path.name.lower() == "index.md":
        return errors
    for m in _iter_regex_headings_filtered_by_ast(ctx.text, ctx.ast, min_level=2):
        hdr_text = m.group(2)
        if hdr_text:
            first_char = hdr_text[0]
            # Skip rule for non-cased letters (CJK, Cyrillic, Arabic, etc.)
            # Unicode category 'Lu' = uppercase letter, 'Ll' = lowercase letter
            # For non-cased scripts (e.g. CJK 'Lo' = other letter), skip the check
            char_category = unicodedata.category(first_char)

            # Only apply the rule to cased letters (uppercase/lowercase distinction)
            # Skip if it's a digit, or a non-cased letter (CJK, etc.)
            if char_category in ("Lu", "Ll"):
                word = _HEADING_WORD.match(hdr_text)
                if first_char.isupper() and (
                    word is None
                    or _opens_with_capital_that_is_not_a_name(word.group(0), ctx.text)
                ):
                    start = m.start()
                    hdr_text_full = m.group(0)
                    line, col, col_end = locate_range(
                        ctx.text, start, len(hdr_text_full)
                    )
                    errors.append(
                        ValidationMessage(
                            rule_id="header_style",
                            msg="header normally starts lowercase; proper nouns and acronyms keep their capital and need no suppression. Write an ordinary title in lowercase.",
                            severity=Severity.WARNING,
                            line=line,
                            col=col,
                            col_end=col_end,
                        )
                    )
    return errors


# Heading structure ---------------------------------------------------------
#
# The three hierarchy rules share one metric.  ``width`` is the largest number
# of sibling sections that a reader must scan at one level with none of them
# opening a subsection: seven is comfortable, nine is the limit, and ten means
# the note has grown a list where it needed a structure.

"""Articles that turn a section name into a phrase pointing elsewhere."""
_HEADING_ARTICLES = (
    "the",
    "a",
    "an",
    "this",
    "that",
    "these",
    "those",
    "its",
    "their",
)

"""Question words that make a section name ask rather than name."""
_HEADING_QUESTION_WORDS = (
    "what",
    "why",
    "how",
    "when",
    "where",
    "which",
    "who",
    "whom",
    "whose",
    "is",
    "are",
    "was",
    "were",
    "do",
    "does",
    "did",
    "can",
    "could",
    "should",
    "would",
    "will",
)

"""Finite verbs whose presence turns a section name into a clause.

The list holds the auxiliaries plus the common lexical verbs that show up in
headings written as sentences.  It grows only when a real heading carries a
clause that the auxiliaries alone do not catch.
"""
_HEADING_FINITE_VERB_RE = re.compile(
    r"\b(?:is|are|was|were|has|have|had|does|do|did|can|could|will|would|should|"
    r"must|may|might|keeps|underlies|predicts|applies|depends|comes|goes|makes|"
    r"gives|shows|means|becomes|remains)\b",
    re.IGNORECASE,
)

"""Sections a reader takes in before reaching the next level, comfortably."""
_COMFORTABLE_WIDTH = 3

"""Fewest section-less siblings worth one grouping section."""
_MINIMUM_WIDTH = 4

"""Widest section run a note may keep without nesting anything."""
_MAXIMUM_WIDTH = 6


def _heading_entries(
    ctx: ValidationContext,
) -> list[tuple[int, str, re.Match[str]]]:
    """Return ``(level, title, match)`` for every H2..H6 heading.

    Inline ``<!-- ... -->`` comments are dropped from *title* so a suppression
    comment cannot make a heading look like a sentence.
    """
    entries: list[tuple[int, str, re.Match[str]]] = []
    for match in _iter_regex_headings_filtered_by_ast(ctx.text, ctx.ast, min_level=2):
        title = re.sub(r"<!--.*?-->", "", match.group(2)).strip()
        entries.append((len(match.group(1)), title, match))
    return entries


def _first_word(title: str) -> str | None:
    """Return the heading's first word, or ``None`` when it opens on code.

    A heading that begins with a code span, such as `` `Do` ``, names a token
    rather than describing anything, so the article and question tests skip it.
    """
    words = title.split()
    if not words or words[0].startswith("`"):
        return None
    return words[0].strip(punctuation)


def _terminal_flags(entries: list[tuple[int, str, re.Match[str]]]) -> list[bool]:
    """Mark each heading that carries no subsection of its own."""
    return [
        not (index + 1 < len(entries) and entries[index + 1][0] > level)
        for index, (level, _, _) in enumerate(entries)
    ]


def _widest_terminal_block(
    entries: list[tuple[int, str, re.Match[str]]],
) -> tuple[int, int | None]:
    """Return ``(width, owner)`` for the widest run of section-less siblings.

    *owner* is the index of the parent heading, or ``None`` for the note's top
    level.  A heading's direct children are the members of its child block that
    sit at the block's shallowest level.
    """
    if not entries:
        return (0, None)
    flags = _terminal_flags(entries)
    shallowest = min(level for level, _, _ in entries)
    widest, owner = 0, None
    blocks: list[tuple[int | None, list[int]]] = [
        (
            None,
            [
                index
                for index, (level, _, _) in enumerate(entries)
                if level == shallowest
            ],
        )
    ]
    for index, (level, _, _) in enumerate(entries):
        depth: list[int] = []
        for member in range(index + 1, len(entries)):
            if entries[member][0] <= level:
                break
            depth.append(member)
        if not depth:
            continue
        child_level = min(entries[member][0] for member in depth)
        blocks.append(
            (index, [member for member in depth if entries[member][0] == child_level])
        )
    for block_owner, members in blocks:
        width = sum(1 for member in members if flags[member])
        if width > widest:
            widest, owner = width, block_owner
    return (widest, owner)


def _hierarchy_message(
    ctx: ValidationContext,
    rule_id: str,
    severity: Severity,
    entries: list[tuple[int, str, re.Match[str]]],
    width: int,
    owner: int | None,
    advice: str,
) -> list[ValidationMessage]:
    """Build the one message the hierarchy rules report."""
    if owner is None:
        where = "the note's top level"
        anchor = entries[0][2] if entries else None
    else:
        where = f"'{entries[owner][1]}'"
        anchor = entries[owner][2]
    if anchor is None:  # pragma: no cover - guarded by the width thresholds
        return []
    line, col, col_end = locate_range(ctx.text, anchor.start(), len(anchor.group(0)))
    msg = (
        f"{width} of the sections under {where} carry no subsection "
        f"(flatness {width / _COMFORTABLE_WIDTH:.2f}; {_COMFORTABLE_WIDTH} is comfortable, "
        f"{_MAXIMUM_WIDTH} is the limit). {advice}"
    )
    return [
        ValidationMessage(
            rule_id=rule_id,
            msg=msg,
            severity=severity,
            line=line,
            col=col,
            col_end=col_end,
        )
    ]


@RULE_REGISTRY.register()
def header_hierarchy_flat(ctx: ValidationContext) -> list[ValidationMessage]:
    """Error when a note lists seven or more section-less siblings."""
    if not is_topic_note(ctx):
        return []
    entries = _heading_entries(ctx)
    width, owner = _widest_terminal_block(entries)
    if width <= _MAXIMUM_WIDTH:
        return []
    return _hierarchy_message(
        ctx,
        "header_hierarchy_flat",
        Severity.ERROR,
        entries,
        width,
        owner,
        (
            "Group these sections under headings that name real parts of the "
            "concept, or demote the members to '###'."
        ),
    )


@RULE_REGISTRY.register()
def header_hierarchy_thin(ctx: ValidationContext) -> list[ValidationMessage]:
    """Warn when four to six section-less siblings sit side by side."""
    if not is_topic_note(ctx):
        return []
    entries = _heading_entries(ctx)
    width, owner = _widest_terminal_block(entries)
    if not _MINIMUM_WIDTH <= width <= _MAXIMUM_WIDTH:
        return []
    return _hierarchy_message(
        ctx,
        "header_hierarchy_thin",
        Severity.WARNING,
        entries,
        width,
        owner,
        (
            "Nest the related entries under one grouping section, so the reader "
            "scans fewer things at once."
        ),
    )


@RULE_REGISTRY.register()
def header_generic_article(ctx: ValidationContext) -> list[ValidationMessage]:
    """Error when a section name opens on an article or demonstrative."""
    if not is_topic_note(ctx):
        return []
    messages: list[ValidationMessage] = []
    for _, title, match in _heading_entries(ctx):
        first = _first_word(title)
        if first is None or first.lower() not in _HEADING_ARTICLES:
            continue
        line, col, col_end = locate_range(ctx.text, match.start(), len(match.group(0)))
        messages.append(
            ValidationMessage(
                rule_id="header_generic_article",
                msg=(
                    f"section name opens on '{first}', which points at "
                    "something the reader is assumed to hold. A section name is a "
                    "term: drop the article, and when a clause follows, rename it "
                    "to the concept ('the state it keeps' becomes 'hysteresis')."
                ),
                severity=Severity.ERROR,
                line=line,
                col=col,
                col_end=col_end,
            )
        )
    return messages


@RULE_REGISTRY.register()
def header_question_form(ctx: ValidationContext) -> list[ValidationMessage]:
    """Warn when a section name asks a question instead of naming a topic.

    A single word is a term even when it is spelled like a question word: a
    section named ``Do`` or ``Will`` names a keyword, so the question-word
    branch needs at least two words.  A question mark is decisive on its own.
    """
    if not is_topic_note(ctx):
        return []
    messages: list[ValidationMessage] = []
    for _, title, match in _heading_entries(ctx):
        first = _first_word(title)
        asks = title.rstrip().endswith("?") or (
            len(title.split()) >= 2
            and first is not None
            and first.lower() in _HEADING_QUESTION_WORDS
        )
        if not asks:
            continue
        line, col, col_end = locate_range(ctx.text, match.start(), len(match.group(0)))
        messages.append(
            ValidationMessage(
                rule_id="header_question_form",
                msg=(
                    "section name is a question. Name the concept the answer "
                    "delivers: 'why the amplitude falls' becomes 'amplitude "
                    "falloff', and the sentence that answers it stays in the "
                    "paragraph below."
                ),
                severity=Severity.WARNING,
                line=line,
                col=col,
                col_end=col_end,
            )
        )
    return messages


@RULE_REGISTRY.register()
def header_sentence_like(ctx: ValidationContext) -> list[ValidationMessage]:
    """Warn when a section name reads as a sentence rather than as a term."""
    if not is_topic_note(ctx):
        return []
    messages: list[ValidationMessage] = []
    for _, title, match in _heading_entries(ctx):
        words = title.split()
        if not words:
            continue
        remainder = " ".join(words[1:])
        reads_as_sentence = (
            title.rstrip().endswith(".")
            or len(words) > 9
            or (
                len(words) >= 6
                and _HEADING_FINITE_VERB_RE.search(remainder) is not None
            )
        )
        if not reads_as_sentence:
            continue
        line, col, col_end = locate_range(ctx.text, match.start(), len(match.group(0)))
        messages.append(
            ValidationMessage(
                rule_id="header_sentence_like",
                msg=(
                    f"section name has {len(words)} words and reads as a "
                    "sentence. Name the concept instead ('a stimulus that "
                    "predicts a temperature change' becomes 'conditioned "
                    "stimulus'), and keep the clause in the paragraph."
                ),
                severity=Severity.WARNING,
                line=line,
                col=col,
                col_end=col_end,
            )
        )
    return messages


@RULE_REGISTRY.register()
def agents_title(ctx: ValidationContext) -> list[ValidationMessage]:
    """Require AGENTS.md to begin with '# <course code> agent instructions'."""

    errors: list[ValidationMessage] = []
    if ctx.path.name.lower() != "agents.md":
        return errors

    expected = f"{ctx.path.parent.name} agent instructions"
    expected_header = f"# {expected}"
    body_start = len(ctx.text) - len(ctx.body)
    offset = body_start
    for line in ctx.body.splitlines(keepends=True):
        stripped = line.strip()
        if not stripped:
            offset += len(line)
            continue
        if stripped != expected_header:
            line_no, col_no, col_end = locate_range(
                ctx.text, offset, len(line.rstrip("\n"))
            )
            errors.append(
                ValidationMessage(
                    "agents_title",
                    f"AGENTS.md title must be exactly '{expected_header}'",
                    line=line_no,
                    col=col_no,
                    col_end=col_end,
                )
            )
        return errors

    errors.append(
        ValidationMessage(
            "agents_title",
            f"AGENTS.md is empty; add title '{expected_header}'",
        )
    )
    return errors


@RULE_REGISTRY.register()
def agents_no_flashcard_markup(ctx: ValidationContext) -> list[ValidationMessage]:
    """Disallow flashcard syntax in AGENTS.md files."""

    errors: list[ValidationMessage] = []
    if ctx.path.name.lower() != "agents.md":
        return errors

    m = re.search(r"\{@\{|::@::|(?<!:):@:(?!:)", ctx.text)
    if m:
        line_no, col_no, col_end = locate_range(ctx.text, m.start(), len(m.group(0)))
        errors.append(
            ValidationMessage(
                "agents_no_flashcard_markup",
                "AGENTS.md must not contain flashcard markup ({@{ }@}, :@:, ::@::)",
                line=line_no,
                col=col_no,
                col_end=col_end,
            )
        )
    return errors


@RULE_REGISTRY.register()
def header_flashcard_presence(ctx: ValidationContext) -> list[ValidationMessage]:
    """Require that each non-index, non-questions header carries its own flashcards.

    A heading's cards have to sit in its own body, the text between it and the
    next heading of any level. Cards written under a child heading do not
    satisfy the parent, whatever the two levels are. A heading whose own body is
    blank is a grouping heading that owns nothing to card, so it is exempt, and
    so is one holding only a submission note's metadata block or a suppression
    comment, for the same reason: a comment is not read and cannot be carded.
    Index and questions pages are exempt, and so is a level-2 references
    header, which cites sources instead of stating cards.

    A section of question blocks passes without a flashcard block of its own,
    since each block answers itself. Question blocks alongside anything else do
    not: the prose, lists, tables, or images around them are content the reader
    is asked to recall, so they need their own block. The two requirements are
    independent, and this rule holds only the second.
    """
    errors: list[ValidationMessage] = []
    if _flashcard_rule_exempt(ctx.path):
        return errors
    headers = _build_filtered_header_positions(ctx.text, ctx.ast)
    for i, (hdr_pos, lvl, h) in enumerate(headers):
        if lvl == 2 and _normalize_heading_text(h.group(2)) == "references":
            continue
        hdr_end = h.end()
        end = _own_body_end(headers, i, len(ctx.text))
        section = ctx.text[hdr_end:end]
        visible = re.sub(r"<!--.*?-->", "", section, flags=re.DOTALL)
        if not visible.strip():
            continue
        if _section_is_metadata_only(section):
            continue
        # A section passes on QA markers, or on question blocks that answer
        # themselves and leave nothing else behind. Question blocks next to
        # prose are the case that used to slip through, because the block
        # alone counted as coverage for the whole section.
        has_question_block = any(
            _block_has_solution(block)
            for _off, block in _iter_blockquote_blocks(section)
        )
        question_blocks_cover_section = has_question_block and (
            not _section_has_non_qa_content(section)
        )
        if not question_blocks_cover_section and not re.search(
            r"::@::|:@:|Flashcards for", section
        ):
            start = hdr_pos
            # report the heading as it reads, without any suppression comment
            body = h.group(2)
            heading = f"{h.group(1)} {re.sub(r'<!--.*?-->', '', body).strip()}"
            span = len(heading) if h.group(0).startswith(heading) else len(h.group(0))
            line, col, col_end = locate_range(ctx.text, start, span)
            errors.append(
                ValidationMessage(
                    rule_id="header_flashcard_presence",
                    msg=(
                        f"header {heading!r} has no flashcard markers in its own body, "
                        "the text between it and the first heading below it, and "
                        "carries content that is not a question block. Convert that "
                        "content into cards and include any relevant diagrams or "
                        "images from the paragraph above. Cards under a child heading "
                        "do not count towards this one, whatever the two levels are. "
                        "A section made up of question blocks alone needs no flashcard "
                        "block, since each block answers itself. DO NOT suppress this "
                        "error with the reason 'cards in parent section flashcard "
                        "block' or any similar reason. Add a '---' separator and a "
                        "'Flashcards for this section are as follows:' block instead."
                    ),
                    line=line,
                    col=col,
                    col_end=col_end,
                )
            )
    return errors


@RULE_REGISTRY.register()
def header_flashcard_separator(ctx: ValidationContext) -> list[ValidationMessage]:
    """Enforce a '---' separator before flashcard markers under headers.

    Index and questions pages are exempt. When flashcards appear in a section,
    there should be a horizontal rule separating them from preceding text.
    Only the cards in the heading's own body are judged, so a missing separator
    is blamed on the heading that actually holds them.

    This rule applies to headers at any level (e.g. #, ##, ###, etc.).
    """
    errors: list[ValidationMessage] = []
    if _flashcard_rule_exempt(ctx.path):
        return errors
    headers = _build_filtered_header_positions(ctx.text, ctx.ast)
    for i, (hdr_pos, _lvl, h) in enumerate(headers):
        hdr_end = h.end()
        end = _own_body_end(headers, i, len(ctx.text))
        section = ctx.text[hdr_end:end]
        m2 = re.search(r"(::@::|:@:|Flashcards for)", section)
        if m2:
            prefix = section[: m2.start()]
            if "---" not in prefix:
                start = hdr_pos
                line, col, col_end = locate_range(ctx.text, start, len(h.group(0)))
                errors.append(
                    ValidationMessage(
                        rule_id="header_flashcard_separator",
                        msg=f"flashcards under header {h.group(0).strip()!r} should be preceded by a '---' separator",
                        line=line,
                        col=col,
                        col_end=col_end,
                    )
                )
    return errors


"""A prose card marker on a line of a blockquote that answers a question."""
_CARD_MARKER_ON_QUOTE_RE = re.compile(
    r"^[ \t]*>.*(?:::@::|(?<!:):@:(?!:))", re.MULTILINE
)


@RULE_REGISTRY.register()
def qa_card_inside_question(ctx: ValidationContext) -> list[ValidationMessage]:
    """Disallow a prose card marker inside a blockquote question block.

    A question block carries its clozes on ``- solution:`` / ``- explanation:``
    lines, so a ``::@::`` or ``:@:`` marker on one of its lines puts a card
    where the answer belongs. A blockquote that answers nothing is a quoted
    passage or a quoted card list, and this rule stays off it. A section may
    hold prose cards and question blocks side by side, each with its own block,
    so what this catches is the card sitting inside the question, not the two
    meeting in one section; see "Flashcard style per section" in
    `academic-ingest`.
    """
    errors: list[ValidationMessage] = []
    if _flashcard_rule_exempt(ctx.path):
        return errors

    for offset, block in _iter_blockquote_blocks(ctx.text):
        if not _block_has_solution(block):
            continue
        for match in _CARD_MARKER_ON_QUOTE_RE.finditer(block):
            start = offset + match.start()
            line, col, col_end = locate_range(
                ctx.text, start, match.end() - match.start()
            )
            errors.append(
                ValidationMessage(
                    rule_id="qa_card_inside_question",
                    msg=(
                        "a card marker sits inside a question block: put the clozes on "
                        "its '- solution:' / '- explanation:' lines, or move the card "
                        "out of the blockquote into the section's own 'Flashcards for "
                        "this section are as follows:' block"
                    ),
                    line=line,
                    col=col,
                    col_end=col_end,
                )
            )
    return errors


@RULE_REGISTRY.register()
def header_flashcard_sections_duplicate(
    ctx: ValidationContext,
) -> list[ValidationMessage]:
    """Disallow duplicate flashcard section markers within a single header block."""
    errors: list[ValidationMessage] = []
    if (
        _flashcard_rule_exempt(ctx.path)
        or ctx.path.name.lower() in _SUBMISSION_CONTENT_FILES
    ):
        return errors

    marker_re = re.compile(
        r"^\s*Flashcards for this section are as follows:\s*$",
        re.IGNORECASE | re.MULTILINE,
    )

    headers = _build_filtered_header_positions(ctx.text, ctx.ast)
    for i, (hdr_pos, _lvl, h) in enumerate(headers):
        hdr_end = h.end()
        # Nested subsections are validated independently.
        section = ctx.text[hdr_end : _own_body_end(headers, i, len(ctx.text))]
        occurrences = list(marker_re.finditer(section))
        if len(occurrences) >= 2:
            dup = occurrences[1]
            abs_start = hdr_end + dup.start()
            line, col, col_end = locate_range(ctx.text, abs_start, len(dup.group(0)))
            hdr = h.group(0).strip()
            errors.append(
                ValidationMessage(
                    rule_id="header_flashcard_sections_duplicate",
                    msg=(
                        f"header {hdr!r} contains multiple flashcard section blocks; "
                        "merge duplicate flashcard sections into one '---' + "
                        "'Flashcards for this section are as follows:' block and "
                        "deduplicate cards when the flashcards overlap significantly, "
                        "instead of deleting an entire duplicate section"
                    ),
                    line=line,
                    col=col,
                    col_end=col_end,
                )
            )

    return errors


# source-layout heading detection -----------------------------------------------

"""Match numbered source units such as ``part 2``, ``chapter 3:``, or ``slide 12``.
A source unit is a delivery format, not a concept, so it must not name a section."""
_SOURCE_UNIT_HEADING_RE = re.compile(
    r"^(?:part|chapter|section|unit|slide|slides|page|pages|lecture|tutorial|lab|week)\s*\d",
    re.IGNORECASE,
)

"""Standalone headings that carry no concept of their own.

Conservative by design: only pure lecture scaffolding and bare catch-all labels
are listed. Nouns such as ``definitions``, ``references``, or ``introduction``
are legitimate section names in concept notes (essays, definition notes), so a
warning there would be noise. Prose guidance is stricter than this rule.
"""
_BARE_SOURCE_LABELS = frozenset(
    {
        "summary",
        "recap",
        "objectives",
        "outline",
        "appendix",
        "misc",
        "miscellaneous",
        "other",
        "other topics",
    }
)


def _source_layout_exempt(ctx: ValidationContext) -> bool:
    """Return whether a file legitimately groups its content by source structure.

    Index pages, AGENTS files, session files (``lab``/``tutorial``/``lecture``),
    ``questions.md``, and question directories mirror or quote their source, so
    source-shaped headings are allowed there. Concept files are not exempt.
    """
    name = ctx.path.name.lower()
    parent_parts = [part.casefold() for part in ctx.path.parts[:-1]]
    return (
        name
        in {
            "index.md",
            "agents.md",
            "lab.md",
            "tutorial.md",
            "lecture.md",
            "questions.md",
        }
        or "questions" in parent_parts
    )


@RULE_REGISTRY.register()
def header_source_layout(ctx: ValidationContext) -> list[ValidationMessage]:
    """Warn when a heading names a source unit instead of a sub-concept.

    Notes are grouped by concept: a chapter, lecture, slide, or page number is a
    delivery format, not a section. Headings must name the sub-concept they carry,
    and lecture apparatus (objectives, recaps, summaries) belongs to the course
    index instead.
    """
    errors: list[ValidationMessage] = []
    if _source_layout_exempt(ctx):
        return errors
    for m in _iter_regex_headings_filtered_by_ast(ctx.text, ctx.ast, min_level=2):
        raw_text = m.group(2).strip()
        label = _normalize_heading_text(raw_text).rstrip(".:-–— ").strip()
        if not (_SOURCE_UNIT_HEADING_RE.match(label) or label in _BARE_SOURCE_LABELS):
            continue
        line, col, col_end = locate_range(ctx.text, m.start(), len(m.group(0)))
        errors.append(
            ValidationMessage(
                rule_id="header_source_layout",
                msg=(
                    f"heading {raw_text!r} names a source unit, not a sub-concept; "
                    "name the section after the concept it carries, and move lecture "
                    "apparatus (objectives, recaps, summaries) to the "
                    "course index — see 'Grouping: concepts, not source layout' in "
                    "academic-crud-topic-note"
                ),
                severity=Severity.WARNING,
                line=line,
                col=col,
                col_end=col_end,
            )
        )
    return errors


@RULE_REGISTRY.register()
def header_deep_nesting(ctx: ValidationContext) -> list[ValidationMessage]:
    """Warn when a heading nests four or more levels deep without justification.

    A fourth level is expected whenever a ``###`` carries sub-concepts of its
    own, and is preferred over splitting one concept across files, but the depth
    still states its reason: a justified level uses a
    ``check: ignore-line[header_deep_nesting]`` suppression comment, which the
    validator applies centrally. Unjustified depth usually means the file
    boundary is wrong, so split the note instead.
    """
    errors: list[ValidationMessage] = []
    if _source_layout_exempt(ctx):
        return errors
    for m in _iter_regex_headings_filtered_by_ast(ctx.text, ctx.ast, min_level=4):
        line, col, col_end = locate_range(ctx.text, m.start(), len(m.group(0)))
        errors.append(
            ValidationMessage(
                rule_id="header_deep_nesting",
                msg=(
                    f"heading {m.group(2).strip()!r} is nested four or more levels deep; "
                    "keep the depth if the sub-concepts belong to this note and justify it with "
                    + html_cpt("check: ignore-line[header_deep_nesting]: <reason>")
                    + ", or split the note if they answer a question of their own"
                ),
                severity=Severity.WARNING,
                line=line,
                col=col,
                col_end=col_end,
            )
        )
    return errors


# flashcard calculation sanity -------------------------------------------------


@RULE_REGISTRY.register()
def two_sided_calc_warning(ctx: ValidationContext) -> list[ValidationMessage]:
    """Warn when a two-sided card has LaTeX only on the right side.
    Prompts need supporting data to be answerable. Suppress only for conceptual cards.
    """
    errors: list[ValidationMessage] = []
    for idx, line in enumerate(ctx.text.splitlines(), start=1):
        if "::@::" in line:
            # skip malformed cases with multiple separators
            if line.count("::@::") != 1:
                continue
            left, right = line.split("::@::", 1)

            # simple LaTeX detection: dollar signs or \( \[ delimiters
            def has_latex(s: str) -> bool:
                """Return True if *s* contains LaTeX-style delimiters or dollar signs."""
                return bool(re.search(r"\$|\\\(|\\\[", s))

            # warn when the answer side contains math but the prompt side has
            # no LaTeX.  Suppressions for purely conceptual cards are still
            # supported.
            if has_latex(right) and not has_latex(left):
                col = line.find("::@::") + 1
                col_end = len(line) + 1
                errors.append(
                    ValidationMessage(
                        rule_id="two_sided_calc_warning",
                        msg=(
                            "Right-hand side contains numeric or symbolic data but the left prompt "
                            "(before `::@::`) has none. Copy or repeat the necessary values/parameters "
                            "on the left so the card is answerable, and include any related "
                            "diagrams or images if needed for clarity, and include any related diagrams or "
                            "images from the original paragraph if they help provide context. These warnings "
                            "target example-style calculation cards, which should never be suppressed; if the word 'example' appears anywhere in the line, the check must fire. For example:\n"
                            R"before: - Ohm's law example ::@:: If $I = 2\,\text{A}, R = 5\,\Omega$, then by Ohm's law $V = IR = 10\,\text{V}$.\n"
                            R"after:  - Ohm's law example: Given $I = 2\,\text{A}$ and $R = 5\,\Omega$, calculate the voltage $V$ using Ohm's law. ::@:: If $I = 2\,\text{A}, R = 5\,\Omega$, then by Ohm's law $V = IR = 10\,\text{V}$. "
                            "Long prompts (even full derivations) are fine – the rule warns only "
                            "about missing context, not verbosity. To suppress for a purely "
                            "conceptual card use `<!-- check: ignore-line[two_sided_calc_warning]: conceptual -->` (do not apply to example cards)."
                        ),
                        severity=Severity.WARNING,
                        line=idx,
                        col=col,
                        col_end=col_end,
                    )
                )
    return errors


@RULE_REGISTRY.register()
def one_sided_calc_warning(ctx: ValidationContext) -> list[ValidationMessage]:
    """Warn when a one-sided card has LaTeX on the answer side only.
    Same as two_sided_calc_warning for ``:@:`` cards. Suppress only for conceptual cards.
    """
    errors: list[ValidationMessage] = []
    for idx, line in enumerate(ctx.text.splitlines(), start=1):
        if ":@:" in line:
            # ignore any line that also contains a two-sided separator
            if "::@::" in line:
                continue
            # earlier versions skipped lines with multiple ":@:" separators,
            # but tests rely on parsing the first occurrence. drop the guard and
            # split at the first separator instead.
            # (two-sided separators are already handled above.)
            left, right = line.split(":@:", 1)

            def has_latex(s: str) -> bool:
                """Return True if *s* contains LaTeX-style delimiters or dollar signs."""
                return bool(re.search(r"\$|\\\(|\\\[", s))

            if has_latex(right) and not has_latex(left):
                col = line.find(":@:") + 1
                col_end = len(line) + 1
                errors.append(
                    ValidationMessage(
                        rule_id="one_sided_calc_warning",
                        msg=(
                            "Right-hand side has numeric or symbolic data but the prompt before `:@:` is blank. "
                            "Include or duplicate the needed values in the left prompt. These warnings target example cards and must not be suppressed. For example:\n"
                            R"before: - Ohm's law example :@: If $I = 2\,\text{A}, R = 5\,\Omega$, then by Ohm's law $V = IR = 10\,\text{V}$.\n"
                            R"after:  - Ohm's law example: Given $I = 2\,\text{A}$ and $R = 5\,\Omega$, calculate the voltage $V$ using Ohm's law. :@: If $I = 2\,\text{A}, R = 5\,\Omega$, then by Ohm's law $V = IR = 10\,\text{V}$. "
                            "Long equations are allowed; this check simply ensures answerable context. "
                            "For conceptual-only cards suppress with `<!-- check: ignore-line[one_sided_calc_warning]: conceptual -->` (not for example cards)."
                        ),
                        severity=Severity.WARNING,
                        line=idx,
                        col=col,
                        col_end=col_end,
                    )
                )
    return errors


@RULE_REGISTRY.register()
def misplaced_suppression_comment(ctx: ValidationContext) -> list[ValidationMessage]:
    """Warn when a suppression comment appears between the flashcard separator
    and the card content, rather than at the end of the line.

    Suppression comments (``<!-- check: ignore-line[...]: rationale -->``)
    must be placed at the very end of the flashcard line, after all visible
    content.  Placing them immediately after ``::@::`` or ``:@:`` before the
    content is incorrect.
    """
    errors: list[ValidationMessage] = []
    for idx, line in enumerate(ctx.text.splitlines(), start=1):
        # determine which separator applies
        if "::@::" in line:
            sep = "::@::"
        elif ":@:" in line:
            sep = ":@:"
        else:
            continue

        left, right = line.split(sep, 1)

        # find the first suppression HTML comment on the right side
        m = re.search(r"<!--\s*check:\s*ignore-(?:line|next-line|file)\[", right)
        if not m:
            continue  # no suppression comment

        comment_start = m.start()
        # content before the comment (excluding leading whitespace)
        before_comment = right[:comment_start].strip()
        # content after the comment (find closing -->)
        close_m = re.search(r"-->", right[comment_start:])
        if not close_m:
            continue  # malformed, skip
        after_comment = right[comment_start + close_m.end() :].strip()

        # Comment is misplaced if it's at the very start of the right side
        # (no non-whitespace content before it) and there IS content after it.
        if not before_comment and after_comment:
            col = line.find(sep) + 1
            col_end = len(line) + 1
            errors.append(
                ValidationMessage(
                    rule_id="misplaced_suppression_comment",
                    msg=(
                        "Suppression comment placed before card content on a "
                        "flashcard line (after ``" + sep + "``). "
                        "Move the comment to the end of the line, after all "
                        "visible content. For example:\n"
                        "before: ``- term ::@:: "
                        + html_cpt("check: ignore-line[...]")
                        + " $value$``\n"
                        "after:  ``- term ::@:: $value$ "
                        + html_cpt("check: ignore-line[...]: rationale")
                        + "``\n"
                    ),
                    severity=Severity.ERROR,
                    line=idx,
                    col=col,
                    col_end=col_end,
                )
            )
    return errors


# math and unit rules --------------------------------------------------------


def find_math_spans(
    text: str, ast: list[AstNode] | None = None
) -> list[tuple[int, int]]:
    """Find LaTeX math spans ``$…$`` and ``$$…$$``.

    When *ast* is provided (a mistune AST), uses the AST's
    ``inline_math`` and ``block_math`` nodes to locate math spans.
    This is the primary detection path used by rules.

    Without *ast*, falls back to a state machine that correctly handles
    adjacent ``$…$`` expressions (unlike a naive regex).  The fallback
    exists for convenience (e.g. tests that call this function directly
    without a full AST).

    Returns ``(start, end)`` tuples for each span, where *end* is the
    index **after** the closing delimiters.
    """
    if ast is not None:
        return _find_math_spans_ast(text, ast)
    return _find_math_spans_fallback(text)


def _find_math_spans_fallback(text: str) -> list[tuple[int, int]]:
    """State machine fallback for :func:`find_math_spans`.

    Correctly handles adjacent ``$…$`` expressions by treating the closing
    ``$`` of one expression strictly as a delimiter, never as the potential
    start of a new match.

    Edge cases:

    - An unpaired ``$`` is treated as a literal dollar sign.
    - ``$$`` display math is matched with the next ``$$``.
    - A single ``$`` immediately before ``$$`` (e.g. ``$…$$$``) is not valid
      display math so the algorithm attempts to pair it with a plain
      ``$`` first.
    """
    spans: list[tuple[int, int]] = []
    i = 0
    n = len(text)
    while i < n:
        if text[i] != "$":
            i += 1
            continue
        if i + 1 < n and text[i + 1] == "$":
            end = text.find("$$", i + 2)
            if end != -1:
                spans.append((i, end + 2))
                i = end + 2
            else:
                i += 1
        else:
            end = text.find("$", i + 1)
            if end != -1:
                spans.append((i, end + 1))
                i = end + 1
            else:
                i += 1
    return spans


def _find_math_spans_ast(text: str, ast: list[AstNode]) -> list[tuple[int, int]]:
    """AST-based math span detection using mistune.

    Walks the AST for ``inline_math`` / ``block_math`` nodes and locates
    each span in *text* by searching for the reconstructed
    ``$…$``/``$$…$$`` string with an advancing cursor.  Produces
    identical results to the state machine for well-formed input; the only
    known difference is ``$$a$$$``, where mistune consumes the trailing
    ``$`` as part of the ``block_math`` raw content.
    """
    spans: list[tuple[int, int]] = []
    cursor = 0
    for node in iter_ast(ast):
        if node.get("type") == "inline_math":
            raw = node["raw"]
            search = f"${raw}$"
            idx = text.find(search, cursor)
            if idx >= 0:
                spans.append((idx, idx + len(search)))
                cursor = idx + len(search)
        elif node.get("type") == "block_math":
            raw = node["raw"]
            # mistune strips leading/trailing whitespace from
            # block_math.raw, so use a regex that allows flexible
            # whitespace around the raw content.
            pat = re.compile(r"\$\$\s*" + re.escape(raw) + r"\s*\$\$")
            m = pat.search(text, cursor)
            if m:
                spans.append((m.start(), m.end()))
                cursor = m.end()
    return spans


@RULE_REGISTRY.register()
def unit_outside_math(ctx: ValidationContext) -> list[ValidationMessage]:
    """Warn when units appear immediately after math without delimiters.

    After a dollar‑delimited math expression that ends in a number, a
    measurement unit such as ``V`` or ``Hz`` should itself be wrapped in
    ``$…$``.  This rule scans for such patterns and reports the first
    occurrence it finds.  It is conservative: it only triggers when the math
    expression ends in a digit, reducing false positives (e.g. the letter
    ``A`` used as an article).
    """
    errors: list[ValidationMessage] = []
    text = ctx.text

    unit_pat = re.compile(r"^(?:V|A|Ω|W|mW|kΩ|C|Hz)\b")

    for start_idx, end_idx in find_math_spans(text, ctx.ast):
        # only flag units when the math expression ends in a numeric value;
        # otherwise the following 'A' is more likely an English article.
        inner = text[start_idx:end_idx]
        # strip delimiters ($ or $$) and trailing whitespace
        inner_content = inner.strip("$ ").rstrip()
        if not re.search(r"\d$", inner_content):
            continue
        idx = end_idx
        # skip whitespace
        while idx < len(text) and text[idx].isspace():
            idx += 1
        # optional numeric prefix
        num = re.match(r"\d+(?:\.\d+)?", text[idx:])
        if num:
            idx += num.end()
            while idx < len(text) and text[idx].isspace():
                idx += 1
        mu = unit_pat.match(text[idx:])
        if mu:
            start_pos = idx + mu.start()
            length = mu.end() - mu.start()
            line, col, col_end = locate_range(text, start_pos, length)
            errors.append(
                ValidationMessage(
                    rule_id="unit_outside_math",
                    msg="found a unit (e.g. V, A, Ω, W, mW, kΩ, C, Hz) outside math delimiters; enclose units in $...$",
                    line=line,
                    col=col,
                    col_end=col_end,
                )
            )
            break
    return errors


# additional rules ---------------------------------------------------------


@RULE_REGISTRY.register()
def numeric_text_not_latex(ctx: ValidationContext) -> list[ValidationMessage]:
    """Warn when numeric expressions appear as plain text instead of math.
    Numbers with units and variable assignments should use LaTeX delimiters.
    """
    errors: list[ValidationMessage] = []

    unit_re = re.compile(
        r"""
        \b
        \d+(?:\.\d+)?
        (?:
            \s+(?:V|A|Ω|Ohm|Hz|W|mW|kΩ|mV|kV|mA|kA|C)
            |
            (?:V|A|Ω|Ohm|Hz|W|mW|kΩ|mV|kV|mA|kA)
        )
        \b
        """,
        re.VERBOSE,
    )
    var_eq_re = re.compile(r"\b[IiRrVv]\d+\s*=\s*\d")
    # Course codes such as `COMP 1029V`, `EMIA 2010A`, and `LANG 1403A` read as
    # a number followed by a unit to `unit_re`, but they are identifiers.
    course_code_re = re.compile(r"\b[A-Z]{2,5}\s?\d{3,4}[A-Z]\b")

    def _mask_match(match: re.Match[str]) -> str:
        """Replace a matched span with spaces to preserve column positions."""

        return " " * len(match.group(0))

    def _mask_link_target(match: re.Match[str]) -> str:
        """Mask only the target portion of a Markdown link, not its label."""

        full = match.group(0)
        target = match.group(1)
        return full.replace(target, " " * len(target), 1)

    in_fence = False
    for idx, line in enumerate(ctx.text.splitlines(keepends=True), start=1):
        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        stripped = line.rstrip("\n")
        if "$" in stripped:
            continue

        masked = re.sub(r"<!--.*?-->", _mask_match, stripped)
        masked = re.sub(r"`[^`]*`", _mask_match, masked)
        masked = re.sub(r"\[[^\]]*\]\(([^)]+)\)", _mask_link_target, masked)
        masked = course_code_re.sub(_mask_match, masked)

        if unit_re.search(masked) or var_eq_re.search(masked):
            m = unit_re.search(masked) or var_eq_re.search(masked)
            assert m is not None
            col = m.start() + 1
            col_end = m.end() + 1
            errors.append(
                ValidationMessage(
                    rule_id="numeric_text_not_latex",
                    msg=(
                        "numeric expression detected outside math delimiters; "
                        "wrap quantities such as 5\u202fV or I2=0.04\u202fA in `$…$` "
                        "so they render correctly and obey spacing rules"
                    ),
                    severity=Severity.WARNING,
                    line=idx,
                    col=col,
                    col_end=col_end,
                )
            )
    return errors


# additional rules ---------------------------------------------------------


@RULE_REGISTRY.register()
def math_in_code_fence(ctx: ValidationContext) -> list[ValidationMessage]:
    """Flag LaTeX-style math found inside fenced code blocks.

    Authors should not include dollar signs within code fences. One message
    per offending fence, at its first dollar sign, rather than one per file.
    A file-level report leaves the author guessing how many fences to fix and
    leaves a scoped suppression looking unused when it is not. Uses the
    mistune AST ``block_code`` nodes for reliable code-block detection instead
    of raw regex fences. Falls back to a no-op when AST is unavailable.
    """
    errors: list[ValidationMessage] = []
    if not ctx.ast:
        return errors
    # The AST nodes carry no position, so the raw text is looked up in the
    # source instead. The cursor keeps two identical fences apart: without it
    # both would resolve to the first one's offset.
    cursor = 0
    for node in filter_ast(ctx.ast, "block_code"):
        raw = node.get("raw", "")
        dollar_idx = raw.find("$")
        if dollar_idx == -1:
            continue
        src_idx = ctx.text.find(raw, cursor)
        if src_idx == -1:
            continue
        cursor = src_idx + len(raw)
        abs_idx = src_idx + dollar_idx
        line, col = locate(ctx.text, abs_idx)
        errors.append(
            ValidationMessage(
                rule_id="math_in_code_fence",
                msg="math expression found inside a code fence; use inline or display math instead",
                line=line,
                col=col,
            )
        )
    return errors


@RULE_REGISTRY.register()
def latex_disallowed_delimiters(ctx: ValidationContext) -> list[ValidationMessage]:
    r"""Disallow alternative LaTeX delimiters \[ \] or \( \) in favour of $.

    Search the text for the deprecated delimiters and flag their locations.
    Excludes repo data-convention patterns ``\[missing\]``, ``\(none\)``,
    and ``\[redacted\]`` which use the same escape sequences but are not
    LaTeX.
    """
    errors: list[ValidationMessage] = []
    # match the four deprecated delimiter sequences: \[, \], \(, or \)
    # the previous implementation also accidentally matched any ``\\`` which
    # is common in TeX macros (\Omega, line breaks, etc.) and produced
    # spurious warnings.  Restricting the pattern to the exact four sequences
    # resolves those false positives.
    #
    # Exclusion: \[missing\], \(none\) (see special.instructions.md
    # § missing-data) and \[redacted\] (the redaction of an announcement
    # signature, see the announcement convention in academic-crud-course-index)
    # are repo data-convention tokens, not LaTeX.  Skip any
    _EXCLUDED_TOKENS = (r"\[missing\]", r"\(none\)", r"\[redacted\]")
    excluded: list[tuple[int, int]] = []
    for tok in _EXCLUDED_TOKENS:
        pos = 0
        while True:
            idx = ctx.text.find(tok, pos)
            if idx == -1:
                break
            excluded.append((idx, idx + len(tok)))
            pos = idx + 1

    def _in_excluded(start: int, end: int) -> bool:
        """Return True if the ``[start, end)`` span is inside an excluded token."""
        for ex_s, ex_e in excluded:
            if start >= ex_s and end <= ex_e:
                return True
        return False

    for m in re.finditer(r"(?<!\\)(?:\\\[|\\\]|\\\(|\\\))", ctx.text):
        if _in_excluded(m.start(), m.end()):
            continue
        length = m.end() - m.start()
        line, col, col_end = locate_range(ctx.text, m.start(), length)
        errors.append(
            ValidationMessage(
                rule_id="latex_disallowed_delimiters",
                msg="use dollar delimiters ($ or $$) instead of \\[ \\] or \\( \\)",
                line=line,
                col=col,
                col_end=col_end,
            )
        )
    return errors


@RULE_REGISTRY.register()
def latex_single_line(ctx: ValidationContext) -> list[ValidationMessage]:
    """Enforce that *inline* LaTeX expressions do not span multiple lines.

    The previous implementation also checked display math (``$$...$$``) which
    should instead be handled by a dedicated rule.  Here we match only single
    dollar delimiters and warn if the contents contain a literal newline
    character.  Block math is addressed by :func:`latex_block_no_newline`.

    Fenced code blocks are ignored entirely since their contents are not
    rendered as math.
    """
    errors: list[ValidationMessage] = []
    text = ctx.text

    def in_code_fence(idx: int) -> bool:
        """Return True if byte offset *idx* is inside a fenced code block."""
        return text[:idx].count("```") % 2 == 1

    # match a single-dollar expression but not $$
    for m in re.finditer(r"(?<!\$)\$.*?\$(?!\$)", text, re.DOTALL):
        if in_code_fence(m.start()):
            continue
        if "\n" in m.group(0):
            length = len(m.group(0))
            line, col, col_end = locate_range(text, m.start(), length)
            errors.append(
                ValidationMessage(
                    rule_id="latex_single_line",
                    msg="inline LaTeX spans multiple lines; keep it on one line",
                    line=line,
                    col=col,
                    col_end=col_end,
                )
            )
    return errors


# new rules for LaTeX handling ------------------------------------------------


@RULE_REGISTRY.register()
def latex_environment_not_wrapped(ctx: ValidationContext) -> list[ValidationMessage]:
    """Detect LaTeX environments that are not enclosed in math delimiters.

    Authors often copy-paste multi-line equations using ``\\begin{align*}``
    (or other environments) directly into notes.  These blocks will not be
    processed as math unless wrapped in display delimiters like ``$$ ... $$``.
    This rule looks for a ``\\begin{...}``/``\\end{...}`` pair that spans
    multiple lines and emits a warning unless the ``\\begin`` line already
    contains a dollar sign (which usually indicates it is already wrapped).
    """
    errors: list[ValidationMessage] = []
    text = ctx.text
    # locate each \begin{env} and ensure a matching \end{env} later
    for m in re.finditer(r"^\\begin\{([^}]+)\}", text, re.MULTILINE):
        env = m.group(1)
        end_re = re.compile(r"^\\end\{" + re.escape(env) + r"\}", re.MULTILINE)
        m2 = end_re.search(text, m.end())
        if not m2:
            continue
        # if the begin line already contains a dollar sign it is probably
        # wrapped in $$ or inline math; skip in that case
        line_start = text.rfind("\n", 0, m.start()) + 1
        begin_line = text[line_start : text.find("\n", line_start)]
        if "$" in begin_line:
            continue
        # otherwise emit a warning pointing at the \begin keyword
        length = len(m.group(0))
        line, col, col_end = locate_range(text, m.start(), length)
        errors.append(
            ValidationMessage(
                rule_id="latex_environment_not_wrapped",
                msg="LaTeX environment found outside math delimiters; wrap in $$",
                line=line,
                col=col,
                col_end=col_end,
            )
        )
    return errors


@RULE_REGISTRY.register()
def latex_block_no_newline(ctx: ValidationContext) -> list[ValidationMessage]:
    """Ensure block (``$$``) LaTeX expressions contain no literal newlines.

    Authors should not break the source across physical lines; use ``\\`` or
    ``\newline`` if an internal line break is required.  This rule is similar
    to :func:`latex_single_line` but applies only to ``$$`` delimited sections
    and provides a more specific message.
    """
    errors: list[ValidationMessage] = []
    for m in re.finditer(r"\$\$(.*?)\$\$", ctx.text, re.DOTALL):
        inner = m.group(1)
        if "\n" in inner:
            length = m.end() - m.start()
            line, col, col_end = locate_range(ctx.text, m.start(), length)
            errors.append(
                ValidationMessage(
                    rule_id="latex_block_no_newline",
                    msg="block LaTeX should not contain literal newline; use '\\\\' or '\\newline' instead",
                    line=line,
                    col=col,
                    col_end=col_end,
                )
            )
    return errors


@RULE_REGISTRY.register()
def latex_not_standalone(ctx: ValidationContext) -> list[ValidationMessage]:
    """Warn when a LaTeX equation is the only content on its line.

    Authors are encouraged to embed equations within prose rather than
    leaving them as standalone lines.
    """
    errors: list[ValidationMessage] = []
    text = ctx.text
    for start_idx, end_idx in find_math_spans(text, ctx.ast):
        line_start = text.rfind("\n", 0, start_idx) + 1
        line_end = text.find("\n", end_idx)
        if line_end == -1:
            line_end = len(text)
        line = text[line_start:line_end].strip()
        if line == text[start_idx:end_idx]:
            length = end_idx - start_idx
            line_no, col_no, col_end = locate_range(ctx.text, start_idx, length)
            errors.append(
                ValidationMessage(
                    rule_id="latex_not_standalone",
                    msg="LaTeX equation should not occupy an entire line; embed it in prose",
                    line=line_no,
                    col=col_no,
                    col_end=col_end,
                )
            )
    return errors


@RULE_REGISTRY.register()
def latex_spacing_before(ctx: ValidationContext) -> list[ValidationMessage]:
    """Warn when there is no space before an opening dollar math delimiter.

    This rule scans each LaTeX segment and checks the character immediately
    preceding the start; if it is not whitespace, an error is produced.

    Ignore any math that appears inside fenced code blocks.
    """
    errors: list[ValidationMessage] = []
    text = ctx.text

    def in_code_fence(idx: int) -> bool:
        """Return True if byte offset *idx* is inside a fenced code block."""
        return text[:idx].count("```") % 2 == 1

    for start_idx, _ in find_math_spans(text, ctx.ast):
        if in_code_fence(start_idx):
            continue
        if start_idx > 0:
            prev_char = text[start_idx - 1]
            # opening parenthesis or opening brace is acceptable
            # (common in e.g. "($x$" or "{@{ $x$"), so we treat it
            # as a non-error even though there is no space.
            if (
                prev_char not in " \n"
                and not prev_char.isspace()
                and prev_char not in punctuation
            ):
                line, col, col_end = locate_range(ctx.text, start_idx, 1)
                errors.append(
                    ValidationMessage(
                        rule_id="latex_spacing_before",
                        msg="no space before opening dollar sign; add a space when text comes before math",
                        line=line,
                        col=col,
                        col_end=col_end,
                    )
                )
    return errors


@RULE_REGISTRY.register()
def latex_spacing_after(ctx: ValidationContext) -> list[ValidationMessage]:
    """Warn when there is no space after a closing dollar math delimiter.

    Similar to :func:`latex_spacing_before`, but checks the character immediately
    following each math expression.

    We skip any match that lies inside a fenced code block.
    """
    errors: list[ValidationMessage] = []
    text = ctx.text

    def in_code_fence(idx: int) -> bool:
        """Return True if byte offset *idx* is inside a fenced code block."""
        return text[:idx].count("```") % 2 == 1

    for start_idx, end_idx in find_math_spans(text, ctx.ast):
        if in_code_fence(start_idx):
            continue
        if end_idx < len(text):
            next_char = text[end_idx]
            if (
                next_char not in " \n"
                and not next_char.isspace()
                and next_char not in punctuation
                and next_char != "}"
            ):
                line, col, col_end = locate_range(ctx.text, end_idx, 1)
                errors.append(
                    ValidationMessage(
                        rule_id="latex_spacing_after",
                        msg="no space after closing dollar sign; use '$x$-th' pattern (hyphen between math and text) when an ordinal suffix follows math e.g. '$n$-th' not '$n$th'",
                        line=line,
                        col=col,
                        col_end=col_end,
                    )
                )
    return errors


@RULE_REGISTRY.register()
def link_malformed(ctx: ValidationContext) -> list[ValidationMessage]:
    """Detect inline links whose destination is never closed by ``)``.

    A destination that reaches a raw line break is not a link, so
    :func:`iter_inline_links` skips it: a truncated link such as
    ``[x](path.md_`` silently resolves to nothing.  This rule reports those
    truncations instead.  Positions inside math spans, fenced code, and inline
    code are ignored because they contain no real links, and frontmatter is
    skipped so YAML can never produce a finding.
    """
    errors: list[ValidationMessage] = []
    text = ctx.text
    ast = ctx.ast
    body_offset = len(text) - len(ctx.body)
    math_spans = find_math_spans(text, ast)
    inline_code = _build_inline_code_ranges(text, ast)
    for link in iter_malformed_links(text):
        if link.start < body_offset:
            continue
        if _is_inside_code_block(link.start, text, ast):
            continue
        if any(start <= link.start < end for start, end in math_spans):
            continue
        if any(start <= link.start < end for start, end in inline_code):
            continue
        line, col, col_end = locate_range(text, link.start, link.end - link.start)
        errors.append(
            ValidationMessage(
                rule_id="link_malformed",
                msg=(
                    "link destination is not terminated by ')'; "
                    "restore the missing closing parenthesis"
                ),
                line=line,
                col=col,
                col_end=col_end,
            )
        )
    return errors


@RULE_REGISTRY.register()
def link_unencoded_space(ctx: ValidationContext) -> list[ValidationMessage]:
    """Detect markdown links whose target contains a raw space character.

    Authors should use ``%20`` encoding in link URLs; this rule reports
    the first offending link it finds.  Uses the mistune AST to skip
    matches inside code blocks.
    """
    errors: list[ValidationMessage] = []
    text = ctx.text
    ast = ctx.ast
    for link in iter_inline_links(text):
        if _is_inside_code_block(link.start, text, ast):
            continue
        if " " not in link.destination:
            continue
        line, col, col_end = locate_range(text, link.start, link.end - link.start)
        errors.append(
            ValidationMessage(
                rule_id="link_unencoded_space",
                msg="link target contains unencoded space; use %20 encoding",
                line=line,
                col=col,
                col_end=col_end,
            )
        )
        break
    return errors


def _anchor_key(text: str) -> str:
    """Return the key that lets an anchor fragment and a heading be compared.

    A heading becomes an anchor by lowercasing its text and encoding spaces as
    ``%20``, so the key decodes percent escapes, drops the characters that only
    mark inline formatting (``:`*_~``) and casefolds.  A dash is left alone: it
    is a real character of the heading, never an encoded space, which is what
    separates a dash-slug from an anchor.
    """
    return re.sub(r"[`:*_~]", "", unquote(text)).casefold()


def _heading_anchors(ast: list[AstNode] | None) -> set[str]:
    """Return the key of every heading anchor in *ast*.

    An HTML comment is dropped, since a heading's suppression comment is not
    part of its text and so cannot appear in an anchor.
    """
    return {
        _anchor_key(re.sub(r"<!--.*?-->", "", h["text"]).strip())
        for h in ast_headings(ast or [])
    }


def _html_id_anchors(text: str) -> set[str]:
    """Return the key of every HTML ``id`` anchor in *text*.

    A fragment may point at an element other than a heading: a Wikipedia
    citation ref or an equation label is written as an ``id`` attribute, and
    those anchors resolve the same way.
    """
    return {_anchor_key(m) for m in re.findall(r'id="([^"]*)"', text)}


async def _cross_file_anchors(base: Path, file_part: str) -> set[str] | None:
    """Return the anchor keys of the markdown file *file_part* links to.

    The keys cover the target's headings and its HTML ``id`` anchors.  The
    destination is decoded and resolved against *base*, and a folder resolves to
    its ``index.md``.  ``None`` means the destination is not a readable markdown
    file, so no anchor of it can be resolved.
    """
    decoded = unquote(file_part)
    decoded = re.split(r"[#?]", decoded, maxsplit=1)[0]
    if not decoded:
        return None

    candidate = base / decoded
    if not await candidate.is_file():
        index = candidate / "index.md"
        if not await index.is_file():
            return None
        candidate = index
    try:
        body = await candidate.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return None
    # Mistune returns untyped node dicts whose runtime shape is AstNode.
    headings = _heading_anchors(cast("list[AstNode]", _MD(body)))
    return headings | _html_id_anchors(body)


def _is_markdown_target(file_part: str) -> bool:
    """Return whether *file_part* names a file whose fragment is an anchor.

    A destination without an extension (a folder resolves to its ``index.md``)
    or ending in ``.md`` carries heading anchors; a paper, an image, or another
    attachment does not, so its fragment is left alone.
    """
    decoded = unquote(re.split(r"[#?]", file_part, maxsplit=1)[0])
    suffix = PurePosixPath(decoded).suffix
    return not suffix or suffix.casefold() == ".md"


def _looks_like_dash_slug(frag: str) -> bool:
    """Return whether *frag* has the shape of a dash-slugified heading.

    A dash-slug lowercases the heading and replaces spaces with dashes, so it
    carries a dash, no uppercase letter, and no ``%20``.
    """
    return "-" in frag and frag == frag.lower() and "%20" not in frag


def _anchor_mismatch_msg(frag: str, file_part: str = "") -> str:
    """Return the message for a fragment that names no anchor.

    *file_part* names the link target when it is another file.
    """
    where = f" in '{file_part}'" if file_part else " in this file"
    return (
        f"anchor fragment '#{frag}' names no anchor{where} (heading or HTML id); "
        "a heading becomes an anchor by lowercasing its text and encoding spaces "
        "as %20 (e.g., '#section%20name'), never as dashes ('#section-name')"
    )


def _unresolved_target_msg(frag: str, file_part: str) -> str:
    """Return the message for a fragment whose target cannot be resolved."""
    return (
        f"anchor fragment '#{frag}' cannot be resolved: '{file_part}' is not a "
        "readable markdown file, so it carries no anchor"
    )


@RULE_REGISTRY.register()
async def link_anchor_slug(ctx: ValidationContext) -> list[ValidationMessage]:
    """Require every anchor fragment to name a heading of the file it targets.

    Headings become anchors by lowercasing the heading text and encoding spaces
    as ``%20`` (e.g. ``#section%20name``); the dash-slug form a model reaches for
    by habit (``#section-name``) names nothing here and is therefore wrong.  A
    dash the heading itself contains stays in its anchor (``### self-plagiarism``
    is ``#self-plagiarism``), which is why a cross-file fragment is checked
    against the target file's headings instead of its shape.  A markdown target
    that cannot be resolved is reported as well: nothing about its fragment can
    be checked, and a fragment on a file that does not exist resolves nowhere.
    """
    errors: list[ValidationMessage] = []
    text = ctx.text
    ast = ctx.ast
    filename = ctx.path.name
    base_dir = ctx.path.parent

    expected = _heading_anchors(ast) | _html_id_anchors(text)

    for link in iter_inline_links(text):
        if _is_inside_code_block(link.start, text, ast):
            continue
        target = link.destination
        # Skip external URLs.
        if "://" in target:
            continue
        # Split on # to get (filename_part, fragment).
        parts = target.split("#", 1)
        if len(parts) < 2 or not parts[1]:
            continue
        frag = parts[1]
        if not frag:
            continue
        file_part = parts[0]
        is_same_file = (not file_part) or (file_part == filename)
        msg = ""
        if is_same_file:
            # Same-file: check against actual heading anchors.
            if _anchor_key(frag) not in expected:
                msg = _anchor_mismatch_msg(frag)
        elif not _is_markdown_target(file_part):
            # A paper or an image defines no heading, so a fragment on it is not
            # an anchor; the dash-slug form still resolves nowhere.
            if _looks_like_dash_slug(frag):
                msg = (
                    "anchor fragment uses dash-slug format; use %20 encoding "
                    "for spaces (e.g., '#section%20name' not '#section-name')"
                )
        else:
            anchors = await _cross_file_anchors(base_dir, file_part)
            if anchors is None:
                msg = _unresolved_target_msg(frag, file_part)
            elif _anchor_key(frag) not in anchors:
                msg = _anchor_mismatch_msg(frag, file_part)
        if msg:
            length = link.end - link.start
            line, col, col_end = locate_range(text, link.start, length)
            errors.append(
                ValidationMessage(
                    rule_id="link_anchor_slug",
                    msg=msg,
                    line=line,
                    col=col,
                    col_end=col_end,
                )
            )
    return errors


# new rule to prohibit lecture summary sections ---------------------------------------------


@RULE_REGISTRY.register()
def no_lecture_summary(ctx: ValidationContext) -> list[ValidationMessage]:
    """Error if a "lecture summary" section or list item appears.
    Merge summary content into regular sessions; summary flashcards are also discouraged.
    """
    errors: list[ValidationMessage] = []
    # match "## lecture summary" or deeper headings using AST validation
    text = ctx.text
    ast = ctx.ast
    for m in _iter_regex_headings_filtered_by_ast(text, ast, min_level=2):
        raw_text = m.group(2).strip()
        if re.search(r"lecture summary", raw_text, re.IGNORECASE):
            line, col, col_end = locate_range(text, m.start(), len(m.group(0)))
            errors.append(
                ValidationMessage(
                    "no_lecture_summary",
                    "lecture summary sections are not allowed; remove or merge into main notes",
                    line=line,
                    col=col,
                    col_end=col_end,
                )
            )
    # also detect "- lecture summary" list items (paragraph level, not a heading)
    for m in re.finditer(r"^-\s*lecture summary\b", text, re.IGNORECASE | re.MULTILINE):
        # skip matches that are inside code blocks
        if _is_inside_code_block(m.start(), text, ast):
            continue
        line, col, col_end = locate_range(text, m.start(), len(m.group(0)))
        errors.append(
            ValidationMessage(
                "no_lecture_summary",
                "lecture summary sections are not allowed; remove or merge into main notes",
                line=line,
                col=col,
                col_end=col_end,
            )
        )
    # also detect summary-sentence flashcards
    for m in re.finditer(
        r"^-\s*summary sentence\b", text, re.IGNORECASE | re.MULTILINE
    ):
        if _is_inside_code_block(m.start(), text, ast):
            continue
        line, col, col_end = locate_range(text, m.start(), len(m.group(0)))
        errors.append(
            ValidationMessage(
                "no_lecture_summary",
                "summary-sentence flashcards are not allowed; rephrase or remove",
                line=line,
                col=col,
                col_end=col_end,
            )
        )
    return errors


# control character detection ------------------------------------------------


@RULE_REGISTRY.register()
def no_control_characters(ctx: ValidationContext) -> list[ValidationMessage]:
    """Error if the file contains invisible control characters.

    Control characters (U+0000–U+001F and U+007F) except for newline (\n),
    carriage return (\r) and tab (\t) are almost always introduced by copy-
    paste mistakes or encoding glitches.  They cause problems in Markdown and
    the flashcard generator, so we treat their presence as an error and point
    at the first offending character.
    """
    errors: list[ValidationMessage] = []
    # allow common whitespace control characters (LF, CR, TAB)
    # everything else in the C0 and DEL range is disallowed
    m = re.search(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]", ctx.text)
    if m:
        code = ord(m.group(0))
        hexcode = f"U+{code:04X}"
        line, col, col_end = locate_range(ctx.text, m.start(), 1)
        errors.append(
            ValidationMessage(
                rule_id="no_control_characters",
                msg=f"control character {hexcode} detected; remove or replace it",
                line=line,
                col=col,
                col_end=col_end,
            )
        )
    return errors


@RULE_REGISTRY.register()
def no_smart_double_quotes(ctx: ValidationContext) -> list[ValidationMessage]:
    """Ban smart double quotes; require normal ASCII double quotes."""
    errors: list[ValidationMessage] = []
    for m in re.finditer(r"[\u201C\u201D]", ctx.text):
        line, col, col_end = locate_range(ctx.text, m.start(), 1)
        errors.append(
            ValidationMessage(
                rule_id="no_smart_double_quotes",
                msg='smart double quotes are not allowed; use normal ASCII double quotes (").',
                line=line,
                col=col,
                col_end=col_end,
            )
        )
    return errors


@RULE_REGISTRY.register()
def no_smart_single_quotes(ctx: ValidationContext) -> list[ValidationMessage]:
    """Ban smart single quotes/apostrophes; require normal ASCII single quote."""
    errors: list[ValidationMessage] = []
    for m in re.finditer(r"[\u2018\u2019]", ctx.text):
        line, col, col_end = locate_range(ctx.text, m.start(), 1)
        errors.append(
            ValidationMessage(
                rule_id="no_smart_single_quotes",
                msg="smart single quotes are not allowed; use normal ASCII single quote (').",
                line=line,
                col=col,
                col_end=col_end,
            )
        )
    return errors


@RULE_REGISTRY.register()
def nested_list_path(ctx: ValidationContext) -> list[ValidationMessage]:
    """Ensure nested list items include the full course path.

    When a lecture list is nested under its parent course, each item should
    include the course name (e.g. ``- ELEC 1100 / topic``).  This rule scans
    the body of the note and emits a warning for the first violation.  Uses
    the mistune AST to skip false-positive matches inside code blocks.
    """
    errors: list[ValidationMessage] = []
    body = ctx.body
    ast = ctx.ast
    course = None
    offset = 0
    for line in body.splitlines(keepends=True):
        m2 = re.match(r"^\s*-\s+(.+?)\s*$", line)
        if m2:
            course = m2.group(1)
            break
        offset += len(line)
    seen_course = False
    offset = 0
    for line in body.splitlines(keepends=True):
        if not seen_course and course and line.strip().startswith(f"- {course}"):
            seen_course = True
            offset += len(line)
            continue
        if not seen_course:
            offset += len(line)
            continue
        # skip lines inside code blocks
        if _is_inside_code_block(offset, body, ast):
            offset += len(line)
            continue
        if line.lstrip().startswith("## "):
            # verify this is a real heading via AST
            if not ast or any(
                h["level"] >= 2 for h in ast_headings(ast) if body.find(h["text"]) != -1
            ):
                break
        if re.match(r"^ {2,}- ", line) and "/" not in line:
            line_no, col_no = locate(body, offset)
            errors.append(
                ValidationMessage(
                    rule_id="nested_list_path",
                    msg="nested list item does not include full path (e.g. 'ELEC 1100 / ...')",
                    line=line_no,
                    col=col_no,
                )
            )
            break
        offset += len(line)
    return errors


@RULE_REGISTRY.register()
def qa_hierarchical_path(ctx: ValidationContext) -> list[ValidationMessage]:
    """Ensure nested QA glosses include the full hierarchical parent path.
    QA labels should start with ``<parent> /``, not rely on indentation for context.
    """
    errors: list[ValidationMessage] = []
    body = ctx.body
    lines = body.splitlines(keepends=True)
    # stack holds (indent_width, label_text) for non-QA bullets
    stack: list[tuple[int, str]] = []
    offset = 0

    for line in lines:
        m = re.match(r"^(?P<indent>\s*)-\s+(?P<rest>.+)$", line)
        if not m:
            offset += len(line)
            continue

        indent = len(m.group("indent"))
        rest = m.group("rest").rstrip()
        is_qa = "::@::" in rest or ":@:" in rest

        if is_qa:
            # determine left-hand gloss label
            sep_idx = rest.find("::@::")
            if sep_idx == -1:
                sep_idx = rest.find(":@:")
            if sep_idx == -1:
                offset += len(line)
                continue
            label_left = rest[:sep_idx].rstrip()
            # skip section-link style cards (e.g. '[§ section](...)') which use
            # a different, anchor-based hierarchy rather than course-path
            # prefixes.  The hierarchical-path requirement only applies to
            # course-path glosses like 'ELEC 1100 / topic / ...'.
            if label_left.lstrip().startswith("[§"):
                offset += len(line)
                continue
            # ignore cards that do not use path-style labels at all
            if "/" not in label_left:
                offset += len(line)
                continue

            # find nearest less-indented parent bullet
            parent_label: str | None = None
            for p_indent, p_label in reversed(stack):
                if p_indent < indent:
                    parent_label = p_label.strip()
                    break

            if parent_label and "/" in parent_label:
                expected_prefix = f"{parent_label} /"
                if not label_left.startswith(expected_prefix):
                    line_no, col_no = locate(ctx.body, offset)
                    errors.append(
                        ValidationMessage(
                            rule_id="qa_hierarchical_path",
                            msg=(
                                "nested QA gloss does not start with its parent path; "
                                f"expected prefix '{expected_prefix}' but found '{label_left}'"
                            ),
                            line=line_no,
                            col=col_no,
                        )
                    )
                    break
        else:
            # plain bullet defines or updates the current parent stack
            label = rest
            # only treat plain course-path bullets (no markdown links) as
            # hierarchical parents; other bullets (e.g. section links or
            # descriptive labels) should not affect the path stack
            while stack and stack[-1][0] >= indent:
                stack.pop()
            if "/" in label and "[" not in label:
                stack.append((indent, label))

        offset += len(line)

    return errors


@RULE_REGISTRY.register()
def qa_nested_indentation(ctx: ValidationContext) -> list[ValidationMessage]:
    """Ensure nested flashcard bullets use consistent two-space indentation.

    Nested flashcard structures in academic notes should indent by exactly two
    spaces per level. This applies to both grouping bullets and nested QA
    bullets, so a child bullet should be indented exactly two spaces more than
    its nearest less-indented parent.
    """

    errors: list[ValidationMessage] = []
    lines = ctx.body.splitlines(keepends=True)
    offset = 0
    in_flashcards = False
    indent_stack: list[int] = []

    for line in lines:
        stripped = line.strip()

        if stripped == "Flashcards for this section are as follows:":
            in_flashcards = True
            indent_stack = []
            offset += len(line)
            continue

        if in_flashcards and line.lstrip().startswith("##"):
            in_flashcards = False
            indent_stack = []

        if not in_flashcards:
            offset += len(line)
            continue

        m = re.match(r"^(?P<indent>\s*)-\s+(?P<rest>.+)$", line)
        if not m:
            offset += len(line)
            continue

        indent = len(m.group("indent"))

        if indent % 2 != 0:
            line_no, col_no = locate(ctx.body, offset)
            errors.append(
                ValidationMessage(
                    rule_id="qa_nested_indentation",
                    msg="flashcard bullets must use multiples of two spaces for indentation",
                    line=line_no,
                    col=col_no,
                )
            )
            break

        while indent_stack and indent_stack[-1] >= indent:
            indent_stack.pop()

        if indent > 0:
            parent_indent = indent_stack[-1] if indent_stack else None
            if parent_indent is None or indent != parent_indent + 2:
                line_no, col_no = locate(ctx.body, offset)
                errors.append(
                    ValidationMessage(
                        rule_id="qa_nested_indentation",
                        msg="nested flashcard bullets must be indented exactly two spaces deeper than their parent",
                        line=line_no,
                        col=col_no,
                    )
                )
                break

        indent_stack.append(indent)
        offset += len(line)

    return errors


@RULE_REGISTRY.register()
def topic_note_redundant_filename_prefix(
    ctx: ValidationContext,
) -> list[ValidationMessage]:
    """Disallow repeating the topic-note filename or title in flashcard prompts.
    Top-level prompts should use local labels; nested prompts use only the in-file parent path.
    """

    errors: list[ValidationMessage] = []
    name = ctx.path.name.lower()
    parent_parts = [part.casefold() for part in ctx.path.parts[:-1]]
    if (
        name in {"index.md", "questions.md", "lab.md", "tutorial.md", "lecture.md"}
        or "questions" in parent_parts
    ):
        return errors

    stem = ctx.path.stem
    title_match = re.search(r"^#\s+(.+)$", ctx.text, re.MULTILINE)
    title = title_match.group(1).strip() if title_match else ""
    stem_lower = stem.casefold()
    title_lower = title.casefold()
    body_start = len(ctx.text) - len(ctx.body)
    lines = ctx.body.splitlines(keepends=True)
    offset = 0
    in_flashcards = False

    for line in lines:
        stripped = line.strip()

        if stripped == "Flashcards for this section are as follows:":
            in_flashcards = True
            offset += len(line)
            continue

        if in_flashcards and line.lstrip().startswith("#"):
            in_flashcards = False

        if not in_flashcards:
            offset += len(line)
            continue

        m = re.match(r"^(?P<indent>\s*)-\s+(?P<rest>.+)$", line)
        if not m:
            offset += len(line)
            continue

        rest = m.group("rest").rstrip()
        label = rest
        sep_idx = rest.find("::@::")
        if sep_idx == -1:
            sep_idx = rest.find(":@:")
        if sep_idx != -1:
            label = rest[:sep_idx].rstrip()

        label_lower = label.casefold()

        stem_redundant = label_lower == stem_lower or label_lower.startswith(
            f"{stem_lower} /"
        )
        title_redundant = bool(title_lower) and (
            label_lower == title_lower or label_lower.startswith(f"{title_lower} /")
        )

        if stem_redundant or title_redundant:
            repeated = title if title_redundant and title else stem
            line_no, col_no = locate(ctx.text, body_start + offset)
            errors.append(
                ValidationMessage(
                    rule_id="topic_note_redundant_filename_prefix",
                    msg=(
                        f"flashcard prompt redundantly repeats the topic-note filename or title '{repeated}'; "
                        "omit it because the flashcard viewer already shows the file name and the note already shows its title"
                    ),
                    line=line_no,
                    col=col_no,
                )
            )
            break

        offset += len(line)

    return errors


# generic card prompts -------------------------------------------------------

"""Words that name a section's shape rather than its content.

A prompt built only from these asks the reader nothing, because the answer
hangs off a word that could label any section of any note. The list is
deliberately short: a prompt carrying one real content word is a prompt.
"""
_GENERIC_PROMPT_WORDS = frozenset(
    {
        "background",
        "basic",
        "basics",
        "benefit",
        "brief",
        "broader",
        "cause",
        "cheat",
        "concept",
        "concepts",
        "cons",
        "context",
        "definition",
        "definitions",
        "detail",
        "details",
        "discussion",
        "effect",
        "equation",
        "equations",
        "example",
        "examples",
        "formula",
        "formulas",
        "gist",
        "glance",
        "important",
        "insight",
        "intro",
        "introduction",
        "key",
        "level",
        "method",
        "note",
        "notes",
        "outline",
        "overview",
        "part",
        "point",
        "points",
        "problem",
        "pros",
        "purpose",
        "quick",
        "reason",
        "recap",
        "remark",
        "review",
        "revision",
        "section",
        "sheet",
        "solution",
        "summary",
        "takeaway",
        "topic",
        "usage",
    }
)

"""Words that cannot make a prompt generic on their own.

Dropping them keeps the Boolean-gate card ``- AND ::@::`` and the Python
keyword card ``- `in` `` out of the rule: both name a subject.
"""
_PROMPT_FUNCTION_WORDS = frozenset(
    {
        "a",
        "an",
        "and",
        "are",
        "as",
        "at",
        "be",
        "by",
        "do",
        "does",
        "for",
        "from",
        "how",
        "if",
        "in",
        "into",
        "is",
        "it",
        "its",
        "no",
        "not",
        "of",
        "on",
        "or",
        "per",
        "that",
        "the",
        "then",
        "this",
        "to",
        "vs",
        "what",
        "when",
        "where",
        "which",
        "who",
        "why",
        "with",
    }
)


def _prompt_content_words(prompt: str) -> list[str]:
    """Return the content words of a card prompt, with its markup stripped.

    List markers, blockquote markers, link syntax, inline code, math, and cloze
    markup all go, because a prompt still has to name something once they are
    off. Function words go too, so a subject that happens to be one of them
    survives. Returns an empty list for a section-link card or a hierarchical
    gloss: both name a place in the note rather than a fact, and the rule has
    nothing to say about them.
    """
    text = re.sub(r"^\s*(?:[-*+]\s+|\d+[.)]\s+|>+\s*)", "", prompt)
    if text.lstrip().startswith("[§") or "/" in text:
        return []
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"[`*_~]", "", text)
    text = re.sub(r"\{@\{.*?\}@\}", " ", text)
    text = re.sub(r"\$[^$]*\$", " ", text)
    text = re.sub(r"\[[^\]]*\]", " ", text)
    return [
        word
        for word in re.findall(r"[A-Za-z]+", text.lower())
        if word not in _PROMPT_FUNCTION_WORDS
    ]


@RULE_REGISTRY.register()
def qa_prompt_generic(ctx: ValidationContext) -> list[ValidationMessage]:
    """Error when a QA card's prompt is a bare label such as 'overview'.

    ``- overview ::@:: ...`` gives the reader nothing to answer: the prompt
    names the section's shape instead of its content, so the card can only be
    recalled by recognising the note it came from. A prompt has to name the
    specific thing being recalled. See "Academic conventions" in
    `create-flashcards` for the prompt-side rules.
    """
    errors: list[ValidationMessage] = []
    if (
        _flashcard_rule_exempt(ctx.path)
        or ctx.path.name.lower() in _SUBMISSION_CONTENT_FILES
    ):
        return errors
    for idx, line in enumerate(ctx.text.splitlines(), start=1):
        if line.count("::@::") == 1:
            prompt = line.split("::@::", 1)[0]
            col = line.find("::@::") + 1
        elif "::@::" not in line and line.count(":@:") == 1:
            prompt = line.split(":@:", 1)[0]
            col = line.find(":@:") + 1
        else:
            # No separator is prose; two or more belong to
            # qa_multiple_separators.
            continue
        words = _prompt_content_words(prompt)
        if not words or not all(w in _GENERIC_PROMPT_WORDS for w in words):
            continue
        errors.append(
            ValidationMessage(
                rule_id="qa_prompt_generic",
                msg=(
                    f"card prompt {prompt.strip()!r} is a bare label, not a question; "
                    "the left-hand side has to name the specific thing being "
                    "recalled, and a label for the section itself names nothing. "
                    "Rewrite it so the reader knows what to answer:\n"
                    "before: - overview ::@:: Linear regression predicts a real-valued "
                    "target from an affine score.\n"
                    "after:  - what does a linear regression model predict, and how? "
                    "::@:: A real-valued target from an affine score in the features. "
                    "Keep the suppression comment at the end of the card line if the "
                    "bare label really is the whole point: "
                    "`<!-- check: ignore-line[qa_prompt_generic]: reason -->`"
                ),
                line=idx,
                col=col,
                col_end=len(line.rstrip()) + 1,
            )
        )
    return errors


"""Flashcard prompt delimiters: two-sided ``::@::`` and one-sided ``:@:``."""
CARD_DELIMITERS = ("::@::", ":@:")


def is_list_item(line: str) -> bool:
    """Report whether *line* is a Markdown list item at any depth."""
    return line.lstrip(" \t").startswith("- ")


def is_flashcard_line(line: str) -> bool:
    """Report whether *line* is a top-level flashcard list item.

    A card is a list item whose text carries one of the flashcard
    delimiters.  The test is containment, not a line pattern, so a card
    whose prompt embeds an image path or a fraction is still a card.

    Only a top-level item counts: a card nested under another list item
    belongs to its parent's list, and such lists are introduced by the
    item that owns them rather than by a separator phrase.
    """
    item = line[1:] if line[:1] in (" ", "\t") else line
    if not item.startswith("- "):
        return False
    text = item[2:]
    return any(delimiter in text for delimiter in CARD_DELIMITERS)


def preceding_nonempty_line(lines: list[str], index: int) -> str:
    """Return the nearest non-blank line above *index*, stripped."""
    for position in range(index - 1, -1, -1):
        candidate = lines[position].strip()
        if candidate:
            return candidate
    return ""


@RULE_REGISTRY.register()
def qa_missing_separator(ctx: ValidationContext) -> list[ValidationMessage]:
    """Check for QA-style flashcard lists without a preceding separator phrase.

    Every block of consecutive top-level flashcard list items must be
    introduced by ``Flashcards for`` or a ``---`` separator line.  Blocks are
    found by structure — a card is a list item carrying a flashcard
    delimiter, blank lines do not break a block, and a nested list item
    continues its parent's block — so a card that embeds an image path still
    counts as the first card of its block.
    """
    errors: list[ValidationMessage] = []
    # Split on newlines rather than splitlines() so that advancing one element
    # advances exactly one line's worth of characters; splitlines() also breaks
    # on \f, \v and the Unicode line separators, which would drift the offsets.
    all_lines = ctx.text.split("\n")
    first_body = 0
    line_start = 0
    fm = FRONT_RE.match(ctx.text)
    if fm:
        # fm.end() is the character offset just past the closing ---, so the
        # first body line is reported at its real position in the file.
        first_body = fm.group(0).count("\n")
        line_start = fm.end()

    in_block = False
    for index in range(first_body, len(all_lines)):
        line = all_lines[index]
        if is_flashcard_line(line):
            if not in_block:
                in_block = True
                previous = preceding_nonempty_line(all_lines, index).lower()
                if not (
                    previous.startswith("flashcards for") or previous.startswith("---")
                ):
                    line_no, col_no = locate(ctx.text, line_start)
                    _, _, col_end = locate_range(ctx.text, line_start, len(line))
                    errors.append(
                        ValidationMessage(
                            rule_id="qa_missing_separator",
                            msg="QA-style flashcard list detected without preceding separator phrase",
                            line=line_no,
                            col=col_no,
                            col_end=col_end,
                        )
                    )
        elif line.strip() and not is_list_item(line):
            in_block = False
        line_start += len(line) + 1
    return errors


@RULE_REGISTRY.register()
def qa_multiple_separators(ctx: ValidationContext) -> list[ValidationMessage]:
    """Warn when a single line contains more than one flashcard separator.

    Only one ``::@::`` or ``:@:`` is permitted per line; multiple separators
    often indicate a formatting mistake.
    """
    errors: list[ValidationMessage] = []
    lines = ctx.text.splitlines()
    fm = FRONT_RE.match(ctx.text)
    if fm:
        lines = lines[len(fm.group(0).splitlines()) :]
    offset = ctx.text.find("\n") + 1 if fm else 0
    for line in lines:
        if line.count("::@::") > 1 or line.count(":@:") > 1:
            line_start = ctx.text.find(line, offset)
            line_no, col_no = locate(ctx.text, line_start if line_start != -1 else 0)
            span = len(line)
            _, _, col_end = locate_range(
                ctx.text, line_start if line_start != -1 else 0, span
            )
            errors.append(
                ValidationMessage(
                    rule_id="qa_multiple_separators",
                    msg="line contains multiple flashcard separators (::@:: or :@:); use only one per card",
                    line=line_no,
                    col=col_no,
                    col_end=col_end,
                )
            )
            break
    return errors


def _scan_cloze_tokens(
    text: str,
) -> tuple[
    list[tuple[str, int]],
    list[tuple[int, int]],
    list[int],
    list[int],
    list[int],
]:
    """Scan cloze tokens and return token stream with structural diagnostics.

    Returns:
      - tokens: list of ("open"|"close", absolute_index)
      - spans: matched cloze spans as (open_index, close_index)
      - unmatched_open: opening token indices left unclosed
      - unmatched_close: closing token indices without opening
      - nested_open: opening token indices encountered while already inside a cloze
    """
    tokens: list[tuple[str, int]] = []
    spans: list[tuple[int, int]] = []
    stack: list[int] = []
    unmatched_close: list[int] = []
    nested_open: list[int] = []

    i = 0
    n = len(text)
    while i < n:
        if text.startswith("{@{", i):
            if stack:
                nested_open.append(i)
            stack.append(i)
            tokens.append(("open", i))
            i += 3
            continue
        if text.startswith("}@}", i):
            tokens.append(("close", i))
            if stack:
                spans.append((stack.pop(), i))
            else:
                unmatched_close.append(i)
            i += 3
            continue
        i += 1

    unmatched_open = stack.copy()
    return tokens, spans, unmatched_open, unmatched_close, nested_open


@RULE_REGISTRY.register()
def cloze_open_close_matching(ctx: ValidationContext) -> list[ValidationMessage]:
    """Check that cloze openings '{@{' and closings '}@}' match in order/count."""
    errors: list[ValidationMessage] = []
    _, _, unmatched_open, unmatched_close, _ = _scan_cloze_tokens(ctx.text)

    for idx in unmatched_open:
        line_no, col_no = locate(ctx.text, idx)
        _, _, col_end = locate_range(ctx.text, idx, 3)
        errors.append(
            ValidationMessage(
                rule_id="cloze_open_close_matching",
                msg="unmatched cloze opening '{@{' (missing matching '}@}').",
                line=line_no,
                col=col_no,
                col_end=col_end,
            )
        )

    for idx in unmatched_close:
        line_no, col_no = locate(ctx.text, idx)
        _, _, col_end = locate_range(ctx.text, idx, 3)
        errors.append(
            ValidationMessage(
                rule_id="cloze_open_close_matching",
                msg="unmatched cloze closing '}@}' (no preceding '{@{').",
                line=line_no,
                col=col_no,
                col_end=col_end,
            )
        )

    return errors


@RULE_REGISTRY.register()
def cloze_wrong_closing_token(ctx: ValidationContext) -> list[ValidationMessage]:
    """Check for wrong cloze close token '}}' where '}@}' is required.

    ``}}`` inside ``{@{}...{}@}`` is a false positive when it is LaTeX brace
    nesting inside ``$...$`` or ``$$...$$`` math mode.  Track math delimiters
    to skip those occurrences.
    """
    errors: list[ValidationMessage] = []
    text = ctx.text

    depth = 0
    in_math = False
    i = 0
    n = len(text)
    while i < n:
        if text.startswith("{@{", i):
            depth += 1
            i += 3
            continue
        if text.startswith("}@}", i):
            depth = max(depth - 1, 0)
            in_math = False
            i += 3
            continue

        if depth > 0:
            # Track inline/display math mode inside the cloze.
            if text[i] == "$" and (i == 0 or text[i - 1] != "\\"):
                # $$ display math
                if i + 1 < n and text[i + 1] == "$":
                    in_math = not in_math
                    i += 2
                    continue
                # $ inline math
                in_math = not in_math
                i += 1
                continue

            if text.startswith("}}", i) and not in_math:
                next_char = text[i + 2] if i + 2 < n else ""
                # Only flag when it looks like a cloze terminator typo, not
                # generic LaTeX brace nesting inside the cloze body.
                if next_char == "" or next_char.isspace() or next_char in ".,;:!?)]":
                    line_no, col_no = locate(text, i)
                    _, _, col_end = locate_range(text, i, 2)
                    errors.append(
                        ValidationMessage(
                            rule_id="cloze_wrong_closing_token",
                            msg="wrong cloze closing token '}}' found; use '}@}' instead.",
                            line=line_no,
                            col=col_no,
                            col_end=col_end,
                        )
                    )
                i += 2
                continue
        i += 1

    return errors


@RULE_REGISTRY.register()
def cloze_single_line(ctx: ValidationContext) -> list[ValidationMessage]:
    """Check cloze text does not span newline in markdown source."""
    errors: list[ValidationMessage] = []
    _, spans, _, _, _ = _scan_cloze_tokens(ctx.text)

    for start, end in spans:
        inner = ctx.text[start + 3 : end]
        if "\n" in inner:
            line_no, col_no = locate(ctx.text, start)
            _, _, col_end = locate_range(ctx.text, start, (end + 3) - start)
            errors.append(
                ValidationMessage(
                    rule_id="cloze_single_line",
                    msg="cloze content must be on one source line; multiline clozes are not recognized.",
                    line=line_no,
                    col=col_no,
                    col_end=col_end,
                )
            )

    return errors


@RULE_REGISTRY.register()
def cloze_no_nested(ctx: ValidationContext) -> list[ValidationMessage]:
    """Check nested clozes are not used."""
    errors: list[ValidationMessage] = []
    _, _, _, _, nested_open = _scan_cloze_tokens(ctx.text)

    for idx in nested_open:
        line_no, col_no = locate(ctx.text, idx)
        _, _, col_end = locate_range(ctx.text, idx, 3)
        errors.append(
            ValidationMessage(
                rule_id="cloze_no_nested",
                msg="nested cloze detected; fix other cloze matching problems first, since this can be caused by mismatched cloze delimiters.",
                line=line_no,
                col=col_no,
                col_end=col_end,
            )
        )

    return errors


def _scan_wrong_cloze_tokens(
    text: str,
) -> list[tuple[int, int, str]]:
    """Scan for malformed cloze tokens that are not valid ``{@{`` or ``}@}``.

    Returns a list of ``(start, end, description)`` tuples where ``start``
    and ``end`` are byte offsets and ``description`` explains the expected
    token.

    Skips ``@`` characters inside LaTeX math mode, inline code, and
    fenced code blocks.
    """
    wrong_tokens: list[tuple[int, int, str]] = []
    n = len(text)

    # Track math mode
    in_math = False
    in_code_fence = False
    in_inline_code = False
    i = 0
    while i < n:
        # Track code fences
        if text.startswith("```", i):
            in_code_fence = not in_code_fence
            i += 3
            continue

        # Track inline code
        if text[i] == "`" and not in_code_fence:
            in_inline_code = not in_inline_code
            i += 1
            continue

        # Skip content inside code blocks
        if in_code_fence or in_inline_code:
            i += 1
            continue

        # Check for $-involved misspelt cloze delimiters before math tracking,
        # since the $ in these tokens would falsely toggle math mode.
        # {@${  (4 chars: { @ $ {)
        if i + 4 <= n and text[i : i + 4] == "{@${":
            wrong_tokens.append(
                (i, i + 4, "misspelt cloze delimiter '{@${'; use '{@{' instead")
            )
            i += 4
            continue
        # {$@{  (4 chars: { $ @ {)
        if i + 4 <= n and text[i : i + 4] == "{$@{":
            wrong_tokens.append(
                (i, i + 4, "misspelt cloze delimiter '{$@{'; use '{@{' instead")
            )
            i += 4
            continue
        # {$@${  (5 chars: { $ @ $ {)
        if i + 5 <= n and text[i : i + 5] == "{$@${":
            wrong_tokens.append(
                (i, i + 5, "misspelt cloze delimiter '{$@${'; use '{@{' instead")
            )
            i += 5
            continue
        # }$@}  (4 chars: } $ @ })
        if i + 4 <= n and text[i : i + 4] == "}$@}":
            wrong_tokens.append(
                (i, i + 4, "misspelt cloze delimiter '}$@}'; use '}@}' instead")
            )
            i += 4
            continue
        # }@$}  (4 chars: } @ $ })
        if i + 4 <= n and text[i : i + 4] == "}@$}":
            wrong_tokens.append(
                (i, i + 4, "misspelt cloze delimiter '}@$}'; use '}@}' instead")
            )
            i += 4
            continue
        # }$@$}  (5 chars: } $ @ $ })
        if i + 5 <= n and text[i : i + 5] == "}$@$}":
            wrong_tokens.append(
                (i, i + 5, "misspelt cloze delimiter '}$@$}'; use '}@}' instead")
            )
            i += 5
            continue

        # Track math mode
        if text[i] == "$" and (i == 0 or text[i - 1] != "\\"):
            if i + 1 < n and text[i + 1] == "$":
                in_math = not in_math
                i += 2
                continue
            in_math = not in_math
            i += 1
            continue

        # Skip content inside math
        if in_math:
            i += 1
            continue

        # Check for @ characters that might be malformed cloze tokens
        if text[i] == "@":
            # Check if this is part of a valid open token {@{
            # @ is at position 1 in the 3-char token, so check i-1 and i+1
            if i >= 1 and i + 1 < n and text[i - 1] == "{" and text[i + 1] == "{":
                # Valid {@{ token, skip all 3 characters
                i += 2
                continue

            # Check if this is part of a valid close token }@}
            # @ is at position 1 in the 3-char token, so check i-1 and i+1
            if i >= 1 and i + 1 < n and text[i - 1] == "}" and text[i + 1] == "}":
                # Valid }@} token, skip all 3 characters
                i += 2
                continue

            # Check for potential malformed tokens
            # {@ without following { — incomplete open token
            if i >= 1 and text[i - 1] == "{" and (i + 1 >= n or text[i + 1] != "{"):
                # Malformed: {@ without following {
                wrong_tokens.append(
                    (i - 1, i + 1, "wrong open token '{@'; use '{@{' instead")
                )
                i += 1
                continue

            # @} without preceding } — incomplete close token
            if i + 1 < n and text[i + 1] == "}" and (i < 1 or text[i - 1] != "}"):
                # Malformed: @} without preceding }
                wrong_tokens.append(
                    (i, i + 2, "wrong close token '@}'; use '}@}' instead")
                )
                i += 2
                continue

            # }@ without following } — possible close-token typo
            if i >= 1 and text[i - 1] == "}" and (i + 1 >= n or text[i + 1] != "}"):
                # Malformed: }@ without following }
                wrong_tokens.append(
                    (i - 1, i + 1, "wrong close token '}@'; use '}@}' instead")
                )
                i += 1
                continue

            # @{ without preceding { — possible open-token typo
            if i + 1 < n and text[i + 1] == "{" and (i < 1 or text[i - 1] != "{"):
                # Malformed: @{ without preceding {
                wrong_tokens.append(
                    (i, i + 2, "wrong open token '@{'; use '{@{' instead")
                )
                i += 2
                continue

            i += 1
            continue

        i += 1

    return wrong_tokens


@RULE_REGISTRY.register()
def cloze_wrong_token(ctx: ValidationContext) -> list[ValidationMessage]:
    """Check for malformed cloze tokens that are not valid ``{@{`` or ``}@}``.

    Detects common typos like ``{@``, ``}@``, ``{@}``, etc.  Skips tokens
    inside math mode, inline code, and fenced code blocks.
    """
    errors: list[ValidationMessage] = []
    if not has_flash_tag(ctx.front):
        return errors

    wrong_tokens = _scan_wrong_cloze_tokens(ctx.text)
    for start, end, description in wrong_tokens:
        line_no, col_no = locate(ctx.text, start)
        _, _, col_end = locate_range(ctx.text, start, end - start)
        errors.append(
            ValidationMessage(
                rule_id="cloze_wrong_token",
                msg=description,
                line=line_no,
                col=col_no,
                col_end=col_end,
            )
        )

    return errors


def _compute_cloze_coverage(paragraph_text: str) -> float | None:
    """Compute cloze coverage for a paragraph.

    Returns None if paragraph has no cloze flashcards or is too short.
    Coverage = (characters inside cloze bodies) / (total visible characters).
    """
    _, spans, _, _, _ = _scan_cloze_tokens(paragraph_text)
    if not spans:
        return None

    # Count characters inside cloze bodies
    cloze_chars = 0
    for start, end in spans:
        # Start is after {@{, end is before }@}
        # The cloze body is from start+3 to end (exclusive)
        cloze_body = paragraph_text[start + 3 : end]
        cloze_chars += len(cloze_body)

    # Count non-cloze text (text outside cloze delimiters)
    non_cloze_chars = 0
    pos = 0
    for start, end in spans:
        # Count non-whitespace chars before this cloze
        for ch in paragraph_text[pos:start]:
            if not ch.isspace():
                non_cloze_chars += 1
        pos = end + 3  # Skip past }@}
    # Count non-whitespace chars after last cloze
    for ch in paragraph_text[pos:]:
        if not ch.isspace():
            non_cloze_chars += 1

    # Total visible characters = cloze chars + non-cloze chars
    total_visible = cloze_chars + non_cloze_chars

    # Too short to evaluate
    if total_visible < 5:
        return None

    # Coverage = cloze chars / total visible chars
    if total_visible == 0:
        return None
    return cloze_chars / total_visible


"""A `- solution:`, `- explanation:` or `- annotation:` marker outside a blockquote.

The same three labels are answer lines inside a blockquote (see
:data:`_SOLUTION_LABEL_RE`), so a bare label is an answer line away from the
question it answers.
"""
_BARE_ANSWER_RE = re.compile(
    r"^[ \t]*(?:-[ \t]*)?(?:solution|explanation|annotation)[ \t]*:",
    re.IGNORECASE | re.MULTILINE,
)


@RULE_REGISTRY.register()
def cloze_solution_outside_question(ctx: ValidationContext) -> list[ValidationMessage]:
    """Disallow cloze ``- solution:``, ``- explanation:`` and ``- annotation:`` lines
    outside a question block.

    Those lines are question-format markup: their cloze hides the answer to the
    blockquote question above them. Material that is not a question is recorded
    as prose with its own cards instead, so a cloze answer line with no
    question block around it is a question-format line in a section that should
    not use one; see "Flashcard style per section" in `academic-ingest`.
    """
    errors: list[ValidationMessage] = []
    name = ctx.path.name.lower()
    parent_parts = [part.casefold() for part in ctx.path.parts[:-1]]
    if (
        name == "index.md"
        or name == "questions.md"
        or name == "agents.md"
        or "questions" in parent_parts
    ):
        return errors

    for m in _BARE_ANSWER_RE.finditer(ctx.text):
        line_start = m.start()
        line_end = ctx.text.find("\n", line_start)
        if line_end == -1:
            line_end = len(ctx.text)
        line = ctx.text[line_start:line_end]
        if "{@{" not in line:
            continue
        line_no, col_no, col_end = locate_range(ctx.text, line_start, len(line))
        errors.append(
            ValidationMessage(
                rule_id="cloze_solution_outside_question",
                msg=(
                    "cloze answer line outside a question block: these labels "
                    "answer the blockquote question above them, so use "
                    "'> - solution: ...' inside that blockquote, or record the "
                    "material as prose with its own cards."
                ),
                line=line_no,
                col=col_no,
                col_end=col_end,
            )
        )
    return errors


@RULE_REGISTRY.register()
def cloze_insufficient_coverage(ctx: ValidationContext) -> list[ValidationMessage]:
    """Warn when cloze coverage is below 85% in a paragraph."""
    errors: list[ValidationMessage] = []
    if not has_flash_tag(ctx.front):
        return errors

    # Segment body text (after frontmatter) into paragraphs

    fm = FRONT_RE.match(ctx.text)
    body_start = fm.end() if fm else 0
    body = ctx.text[body_start:]
    paragraphs = _segment_paragraphs(body)

    for para_text, para_start, para_end in paragraphs:
        # A question block mixes its visible question text with the clozed answer
        # lines by design, so its coverage is not measured.
        if _SOLUTION_LABEL_RE.search(body[para_start:para_end]):
            continue
        coverage = _compute_cloze_coverage(para_text)
        if coverage is not None and coverage < 0.85:
            # Find the line number for the start of this paragraph
            line_no, col_no = locate(ctx.text, body_start + para_start)
            errors.append(
                ValidationMessage(
                    rule_id="cloze_insufficient_coverage",
                    msg=f"cloze coverage is {coverage:.0%} in this paragraph; target is ≥85%",
                    line=line_no,
                    col=col_no,
                )
            )

    return errors


@RULE_REGISTRY.register()
def cloze_excessive_coverage(ctx: ValidationContext) -> list[ValidationMessage]:
    """Warn when cloze coverage is above 98% in a paragraph."""
    errors: list[ValidationMessage] = []
    if not has_flash_tag(ctx.front):
        return errors

    # Segment body text (after frontmatter) into paragraphs

    fm = FRONT_RE.match(ctx.text)
    body_start = fm.end() if fm else 0
    body = ctx.text[body_start:]
    paragraphs = _segment_paragraphs(body)

    for para_text, para_start, para_end in paragraphs:
        # A question block mixes its visible question text with the clozed answer
        # lines by design, so its coverage is not measured.
        if _SOLUTION_LABEL_RE.search(body[para_start:para_end]):
            continue
        coverage = _compute_cloze_coverage(para_text)
        if coverage is not None and coverage > 0.98:
            # Find the line number for the start of this paragraph
            line_no, col_no = locate(ctx.text, body_start + para_start)
            errors.append(
                ValidationMessage(
                    rule_id="cloze_excessive_coverage",
                    msg=f"cloze coverage is {coverage:.0%} in this paragraph; almost everything is hidden — leave at least some hint words visible",
                    line=line_no,
                    col=col_no,
                )
            )

    return errors


@RULE_REGISTRY.register()
def cloze_no_hint_words(ctx: ValidationContext) -> list[ValidationMessage]:
    """Warn when a prose line carries a lone cloze with no visible hint words.

    A hint is any alphabetic character outside cloze bodies on the same
    line; list markers, quote markers, whitespace, and punctuation are not
    text. A line whose clozes pair up (``{@{RBS}@} {@{fires ions at a
    sample}@}``) shows its hint in the sibling cloze, so only a line with
    exactly one cloze can lack one. Clozes holding only LaTeX math remain
    acceptable recall targets.

    A question block's answer lines are out of scope. Their label names the
    answer slot and is markup rather than text (see `_split_answer_label`),
    their own rules already fix the frame and the band they may hide, and an
    answer is measured in prose words by `_answer_coverage`. Counting
    characters here as well gave one line a second, disagreeing measure, so
    this rule now speaks only about prose and card lines.
    """
    errors: list[ValidationMessage] = []
    if not has_flash_tag(ctx.front):
        return errors

    # The loop tracks each line's absolute offset so a message can be
    # located in the whole text: span offsets are line-relative, so passing
    # one straight to locate() would report the line the offset happens to
    # land in, not this line.
    line_start = 0
    for line_idx, line in enumerate(ctx.text.splitlines(), start=1):
        _, spans, _, _, _ = _scan_cloze_tokens(line)
        line_start_next = line_start + len(line) + 1
        label, _ = _split_answer_label(line)
        if label is None and len(spans) == 1:
            span_start, span_end = spans[0]
            visible_text = line[:span_start] + line[span_end:]
            hint_words = [
                word for word in visible_text.split() if re.search(r"[a-zA-Z]", word)
            ]
            # An empty or LaTeX-only body carries no prose a reader could
            # be quizzed on instead, so it is not a hint-word deficit.
            cloze_body = line[span_start + 3 : span_end].strip()
            equation_only = not cloze_body or bool(
                re.match(r"^\$.*\$$|^\$\$.*\$\$$", cloze_body, re.DOTALL)
            )
            if not hint_words and not equation_only:
                abs_pos = line_start + span_start
                _line, col_no = locate(ctx.text, abs_pos)
                errors.append(
                    ValidationMessage(
                        rule_id="cloze_no_hint_words",
                        msg=(
                            "cloze flashcard clause has no visible hint words; "
                            "fix the line, and suppress with "
                            "'<!-- check: ignore-line[cloze_no_hint_words]: "
                            "why -->' only when the hint word is genuinely "
                            "needed"
                        ),
                        severity=Severity.WARNING,
                        line=line_idx,
                        col=col_no,
                    )
                )
        line_start = line_start_next

    return errors


"""Math delimited by dollar signs, which is a formula rather than a word."""
_FORMULA_MATH_RE = re.compile(r"\$\$.+?\$\$|\$[^$\n]+\$", re.DOTALL)

"""A word of prose: two letters or more, so digits and symbols are no words."""
_PROSE_WORD_RE = re.compile(r"[A-Za-z]{2,}")

"""A calculation a reader can see: a number, an operator, ``=``, and a result.

A symbolic left side is no calculation: ``ρ=1`` states a premise rather than
doing arithmetic, so it never matches.  The run stays inside one line and
stops short of a second ``=``, so two equations side by side do not merge
into a false one.
"""
_VISIBLE_CALC_RE = re.compile(r"\d[^=\n]{0,24}?[-+*/^][^=\n]{0,24}?=\s*-?[\d.]+")

"""A cloze body holding a step's numbers: a digit, or the math written around it."""
_CLOZE_NUMBER_OR_MATH_RE = re.compile(r"\d|[$`]|\\")


def _has_prose_word(text: str) -> bool:
    """Return whether *text* holds a word of prose once its math is gone.

    A digit run, a formula and punctuation are no word, so a cloze body made
    of them alone hides a symbol string rather than something to recall.
    """
    return _PROSE_WORD_RE.search(_FORMULA_MATH_RE.sub(" ", text)) is not None


@RULE_REGISTRY.register()
def answer_formula_alone(ctx: ValidationContext) -> list[ValidationMessage]:
    """Warn about an answer cloze hidden with a formula and nothing else.

    A formula is recalled together with the words that give it meaning, so a
    cloze holding a formula alone asks for a symbol string instead of a fact.
    The line reports when one of its clozes holds no word of prose while other
    prose still sits on the line for the reader to see, since that prose is
    the context the cloze should have carried.  A formula alone is right where
    the surrounding text says nothing, and a formula clozed together with its
    words carries them already, so neither reports.

    A ``- solution:`` line is out of scope: a solution names the option it
    answers, and that option may be a bare formula.  One message per line, at
    its first formula-only cloze.
    """
    errors: list[ValidationMessage] = []
    labelled = _answer_line_labels(ctx.text)
    for line_no, (label, text, text_start) in sorted(labelled.items()):
        if label not in {"explanation", "annotation"}:
            continue
        _, spans, _, _, _ = _scan_cloze_tokens(text)
        visible: list[str] = []
        formula_spans: list[int] = []
        cursor = 0
        for start, end in sorted(spans):
            if start < cursor:
                # A cloze nested inside one already removed.
                continue
            if not _has_prose_word(text[start + 3 : end]):
                formula_spans.append(start)
            visible.append(text[cursor:start])
            cursor = end + 3
        visible.append(text[cursor:])
        if not formula_spans or not _has_prose_word("".join(visible)):
            continue
        errors.append(
            ValidationMessage(
                rule_id="answer_formula_alone",
                msg=(
                    "a cloze holding a formula alone asks for a symbol "
                    "string; hide the formula inside a cloze that also holds "
                    "the words giving it meaning, and leave a formula alone "
                    "only where the surrounding text says nothing or the "
                    "formula is a named statement.  Keeping the formula alone "
                    "is the author's call, so the rule warns instead of "
                    "failing the line: one that keeps it carries its own "
                    "suppression, "
                    + html_cpt("check: ignore-line[answer_formula_alone]: <reason>")
                ),
                severity=Severity.WARNING,
                line=line_no,
                col=text_start + formula_spans[0] + 1,
            )
        )
    return errors


@RULE_REGISTRY.register()
def answer_visible_calculation(ctx: ValidationContext) -> list[ValidationMessage]:
    """Reject an answer line that shows the calculation its clozes ask for.

    A card asks for what its cloze hides.  A calculation written outside every
    cloze is read rather than recalled, so ``is $6 - 1 = 5\\text{ solar
    days}$`` beside clozes hiding only words shows the reader the answer the
    card is meant to ask for.  The line reports only when no cloze on it holds
    a number or the math around one: a derivation that hides its arithmetic,
    as ``is {@{$$\\frac{16}{24} = \\tfrac{2}{3}$$}@}`` does, reports nothing,
    because the calculation is already the cloze's own content.

    The calculation is a number, an operator, an ``=`` and a numeric result,
    all outside the clozes.  A symbolic left side such as ``\u03c1=1`` is a premise
    rather than arithmetic, so it never matches.  A ``- solution:`` line is out
    of scope, as it is for `answer_formula_alone`.  One message per line, at
    its first visible calculation.
    """
    rule = "answer_visible_calculation"
    errors: list[ValidationMessage] = []
    labelled = _answer_line_labels(ctx.text)
    for line_no, (label, text, text_start) in sorted(labelled.items()):
        if label not in {"explanation", "annotation"}:
            continue
        _, spans, _, _, _ = _scan_cloze_tokens(text)
        masked = list(text)
        bodies: list[str] = []
        cursor = 0
        for start, end in sorted(spans):
            if start < cursor:
                # A cloze nested inside one already masked.
                continue
            masked[start : end + 3] = " " * (end + 3 - start)
            bodies.append(text[start + 3 : end])
            cursor = end + 3
        if any(_CLOZE_NUMBER_OR_MATH_RE.search(body) for body in bodies):
            continue
        match = _VISIBLE_CALC_RE.search("".join(masked))
        if match is None:
            continue
        errors.append(
            ValidationMessage(
                rule_id=rule,
                msg=(
                    f"the calculation '{match.group(0)}' sits outside every "
                    "cloze, and no cloze on the line hides a number, so the "
                    "card reads the result it asks for; move the arithmetic "
                    "into the cloze that states what it computes"
                ),
                line=line_no,
                col=text_start + match.start() + 1,
            )
        )
    return errors


"""Function words and connectives: the grammar joining facts, never a fact.

`cloze_glue` reports a body made only of these, since a card displaying ``so``
or ``which is`` asks the reader to recall a conjunction; see "Never cloze a
connective, a transition, or a word the reader needs as a hint" in
`create-flashcards`.
"""
_GLUE_WORDS = frozenset(
    """
    the a an this that these those some any each every both either neither
    another other such all own same
    and or but nor so yet then than as if when while because since though
    although unless until whether whereas whilst once which
    of in on at to for from by with without within into onto upon about above
    below under over between among through during before after against across
    along around behind beyond near off out up down per via
    is are was were be been being am do does did can could may might must
    shall should will would have has had
    it its i you we they he she him her us them their our your my mine yours
    theirs whose who whom what where why how there here
    also only not no thus hence therefore however moreover furthermore
    nevertheless nonetheless otherwise meanwhile likewise instead still even
    just very too perhaps rather already always never often sometimes usually
    """.split()
)

"""A digit, a stretch of mathematics, or a code span: something a card can ask for.

The math delimiters are both the KaTeX ``$`` pair and the legacy ``\\(`` and
``\\[`` that older notes still carry.
"""
_CLOZE_CONTENT_RE = re.compile(r"\d|[$`]|\\[([\[]")


def _cloze_body_is_glue(body: str) -> bool:
    """Return whether a cloze body is only the grammar joining a fact.

    A digit, a piece of mathematics and a code span name a value or a call, so
    ``3 or 10`` and ``wait(X)`` are content.  Strip what is neither letter nor
    digit and a lone letter is left — a choice or a variable, which a card is
    meant to ask for — while a body left with no letter at all is a symbol or a
    table cell, also content.  Only a body whose every word comes from
    `_GLUE_WORDS`, with at least two letters to a word, asks for a connective.
    """
    if _CLOZE_CONTENT_RE.search(body):
        return False
    words = re.sub(r"[^A-Za-z]+", " ", body).split()
    if max(map(len, words), default=0) < 2:
        return False
    return all(word.casefold() in _GLUE_WORDS for word in words)


def _cloze_is_whole_hidden_side(line: str, start: int, end: int) -> bool:
    """Return whether the cloze at *start*..*end* is all of what the card hides.

    A card is asked in both directions, so either side of a ``::@::`` line is
    an answer: the left side is recalled from the right and the right from the
    left.  A cloze holding a whole side — the rest of the line once the answer
    label and the markup around it are gone, or one whole side of a ``::@::``
    pair — is therefore the answer itself: ``{@{No}@}`` naming an option is the
    fact being recalled, not a connective the sentence could lose.
    """
    separator = "::@::"
    before = line.rfind(separator, 0, start)
    after = line.find(separator, end + 3)
    side_start = before + len(separator) if before >= 0 else 0
    side_end = after if after >= 0 else len(line)
    outside = line[side_start:start] + line[end + 3 : side_end]
    if before < 0:
        # The opening side may carry the label of a labelled answer line.
        _, outside = _split_answer_label(outside)
    return re.search(r"[A-Za-z0-9]", outside) is None


@RULE_REGISTRY.register()
def cloze_glue(ctx: ValidationContext) -> list[ValidationMessage]:
    """Reject a cloze that hides only a connective inside a sentence.

    A cloze hides the fact the card asks for, so a body such as ``{@{so}@}`` or
    ``{@{which is}@}`` inside a sentence hides the grammar that joins facts and
    leaves the reader nothing to recall.  A digit, a piece of mathematics, a
    code span, a lone letter and a bare symbol are content, so ``{@{3 or 10}@}``,
    ``{@{C}@}`` and ``{@{-}@}`` pass.  So does a cloze that is the whole hidden
    side on its own: a card showing ``{@{No}@}`` as its answer asks for the fact
    itself.  One message per offending cloze.
    """
    errors: list[ValidationMessage] = []
    if not has_flash_tag(ctx.front):
        return errors

    for line_no, line in enumerate(ctx.text.splitlines(), start=1):
        _, spans, _, _, _ = _scan_cloze_tokens(line)
        cursor = 0
        for start, end in sorted(spans):
            if start < cursor:
                # A cloze nested inside one already reported.
                continue
            cursor = end + 3
            if not _cloze_body_is_glue(line[start + 3 : end]):
                continue
            if _cloze_is_whole_hidden_side(line, start, end):
                continue
            errors.append(
                ValidationMessage(
                    rule_id="cloze_glue",
                    msg=(
                        "a cloze hides what carries the fact, so this one "
                        "hides only a connective and leaves the reader nothing "
                        "to recall; merge the connective into the cloze beside "
                        "it, so one cloze hides the fact and the words joining "
                        "it — 'but not always', 'but not both', 'not only for "
                        "the DC term' — rather than the connective alone"
                    ),
                    line=line_no,
                    col=start + 1,
                )
            )
    return errors


@RULE_REGISTRY.register()
def qa_block_missing_solution(ctx: ValidationContext) -> list[ValidationMessage]:
    """Warn when a question block in a submission note carries no answer.

    A blockquoted question block answers itself with a ``solution`` or
    ``explanation`` list item. This fires only on ``lab.md``, ``tutorial.md``
    and ``lecture.md``, and only where the same note already uses that style
    somewhere. A note that never writes an answer, such as a lecture built
    from discussion prompts, is a different kind of note and stays silent.
    Display-math blocks are not questions and are skipped.
    """
    errors: list[ValidationMessage] = []
    if ctx.path.name.lower() not in _SUBMISSION_CONTENT_FILES:
        return errors
    if _flashcard_rule_exempt(ctx.path):
        return errors
    if not has_flash_tag(ctx.front):
        return errors

    blocks = list(_iter_blockquote_blocks(ctx.text))
    if not any(_block_has_solution(block) for _off, block in blocks):
        return errors

    for off, block in blocks:
        if _block_has_solution(block) or _block_is_display_math(block):
            continue
        line, col = locate(ctx.text, off)
        errors.append(
            ValidationMessage(
                rule_id="qa_block_missing_solution",
                msg=(
                    "this question block has no 'solution:' or 'explanation:' item; "
                    "every other block in this note answers its question, so add the "
                    "missing answer rather than leaving the question bare"
                ),
                severity=Severity.WARNING,
                line=line,
                col=col,
            )
        )
    return errors


@RULE_REGISTRY.register()
def cloze_article_before(ctx: ValidationContext) -> list[ValidationMessage]:
    """Warn when an English article sits immediately before a cloze opening.

    Articles (``the``, ``a``, ``an``) are determiners that belong to the
    noun phrase inside the cloze.  ``the {@{device}@}`` means the article
    is a hint but the user likely intended to test recall of "the device"
    as a unit.  Moving the article inside (``{@{the device}@}`` with
    surrounding hint text) produces better recall.
    """
    errors: list[ValidationMessage] = []
    if not has_flash_tag(ctx.front):
        return errors

    articles = {"the", "a", "an"}
    text = ctx.text

    for m in re.finditer(r"\{@\{", text):
        open_idx = m.start()
        # find the word immediately before the opening delimiter
        # walk backwards over non-space characters, then over spaces
        j = open_idx - 1
        # skip whitespace between word and {@{
        while j >= 0 and text[j].isspace():
            j -= 1
        if j < 0:
            continue
        # find start of the preceding word
        word_end = j + 1
        while j >= 0 and not text[j].isspace():
            j -= 1
        word_start = j + 1
        preceding_word = text[word_start:word_end]
        if preceding_word.casefold() in articles:
            line_no, col_no, col_end = locate_range(
                text, word_start, word_end - word_start
            )
            errors.append(
                ValidationMessage(
                    rule_id="cloze_article_before",
                    msg=f"article '{preceding_word}' immediately before cloze; move it inside the cloze",
                    line=line_no,
                    col=col_no,
                    col_end=col_end,
                    severity=Severity.WARNING,
                )
            )

    return errors


@RULE_REGISTRY.register()
def cloze_opens_with_linking_verb(ctx: ValidationContext) -> list[ValidationMessage]:
    """Warn when a cloze body opens with a linking or auxiliary verb.

    A cloze hides the payload while the frame stays visible, so
    ``is {@{5V}@}`` is the correct shape and ``{@{is 5V}@}`` hides the
    frame instead. Only a leading word from the linking/auxiliary set
    counts, followed by whitespace or alone; a longer word that merely
    starts with one (``isoelectronic``) is a payload of its own, and a
    body opening with math or other prose is left alone.
    """
    errors: list[ValidationMessage] = []
    if not has_flash_tag(ctx.front):
        return errors

    linking_verbs = frozenset(
        {
            "is",
            "are",
            "was",
            "were",
            "am",
            "be",
            "been",
            "being",
            "has",
            "have",
            "had",
        }
    )

    # A cloze body runs from '{@{' to the next '}@}' on the same line; an
    # unclosed opening is malformed and belongs to another rule.
    offset = 0
    for line in ctx.text.splitlines():
        for m in re.finditer(r"\{@\{(.*?)\}@}", line):
            body = m.group(1)
            word_match = re.match(r"([A-Za-z]+)", body)
            if word_match is None:
                continue
            word = word_match.group(1)
            if word.casefold() not in linking_verbs:
                continue
            rest = body[word_match.end() :]
            if rest and not rest[0].isspace():
                continue
            word_start = offset + m.start(1)
            line_no, col_no, col_end = locate_range(ctx.text, word_start, len(word))
            errors.append(
                ValidationMessage(
                    rule_id="cloze_opens_with_linking_verb",
                    msg=(
                        f"cloze opens with linking/auxiliary verb '{word}'; the frame "
                        "stays visible and the cloze opens on the payload — "
                        f"write '{word} {{@{{…}}@}}'"
                    ),
                    line=line_no,
                    col=col_no,
                    col_end=col_end,
                    severity=Severity.WARNING,
                )
            )
        offset += len(line) + 1

    return errors


# split the original check into two specific rules; retain a wrapper
# for backward compatibility.


@RULE_REGISTRY.register()
def no_consecutive_source_newlines(ctx: ValidationContext) -> list[ValidationMessage]:
    """Flag runs of three or more consecutive newlines in markdown source.
    Blockquote-only lines are treated as blank for this rule.
    """

    errors: list[ValidationMessage] = []
    text = ctx.text

    line_start = 0
    newline_run = 0
    in_violation_run = False

    for raw_line in text.splitlines(keepends=True):
        if raw_line.endswith("\r\n"):
            line_content = raw_line[:-2]
            line_ending = "\r\n"
        elif raw_line.endswith("\n") or raw_line.endswith("\r"):
            line_content = raw_line[:-1]
            line_ending = raw_line[-1]
        else:
            line_content = raw_line
            line_ending = ""

        line_content = line_content.rstrip()
        stripped_quote = re.sub(r"^\s*(?:>\s*)+", "", line_content)
        is_effectively_blank = stripped_quote.strip() == ""

        if line_ending:
            if is_effectively_blank:
                newline_run += 1
            else:
                newline_run = 1
        else:
            newline_run = 0

        if newline_run >= 3:
            if not in_violation_run:
                line_no, col_no, col_end = locate_range(text, line_start, 1)
                errors.append(
                    ValidationMessage(
                        rule_id="no_consecutive_source_newlines",
                        msg=(
                            "three or more consecutive source newlines detected; "
                            "remove extra blank source lines (including quote-only blank lines) "
                            "and use <br/> if a visual line break is required"
                        ),
                        line=line_no,
                        col=col_no,
                        col_end=col_end,
                    )
                )
                in_violation_run = True
        else:
            in_violation_run = False

        line_start += len(raw_line)

    return errors


@RULE_REGISTRY.register()
def no_soft_wrap_paragraph(ctx: ValidationContext) -> list[ValidationMessage]:
    """Flag soft-wrapped paragraphs (stray newlines inside prose).
    Uses AST softbreak detection; intentional linebreaks are exempt.
    """
    errors: list[ValidationMessage] = []
    text = ctx.text
    fm = FRONT_RE.match(text)
    body_start = fm.end() if fm else 0
    body = text[body_start:]

    if not ctx.ast:
        return errors

    for node in filter_ast(ctx.ast, "paragraph"):
        children = node.get("children", [])

        # Skip paragraphs with pipe characters — they are table-like
        # content (e.g. inside blockquotes where the table plugin does
        # not apply).
        has_pipe = any(
            isinstance(c.get("raw"), str) and "|" in c["raw"]
            for c in children
            if c.get("type") in ("text",)
        )
        if has_pipe:
            continue

        for i, child in enumerate(children):
            if child.get("type") != "softbreak":
                continue

            # Find preceding text to locate the softbreak position in body.
            preceding = ""
            for c in reversed(children[:i]):
                if c.get("type") == "text":
                    preceding = c.get("raw", "")
                    break

            if not preceding:
                # Fall back to the first text child of the paragraph.
                for c in children:
                    if c.get("type") == "text":
                        preceding = c.get("raw", "")
                        break

            if not preceding:
                continue

            body_idx = body.find(preceding)
            if body_idx == -1:
                continue

            # Find the end of the preceding text to locate the newline.
            newline_off = body.find("\n", body_idx)
            if newline_off == -1:
                newline_off = body_idx

            # Exempt intentional hard breaks: <br/>, backslash, or
            # two trailing spaces at end of line.
            line_before_nl = body[body_idx:newline_off]
            if (
                line_before_nl.rstrip().endswith("<br/>")
                or line_before_nl.rstrip().endswith("\\")
                or line_before_nl.rstrip() != line_before_nl.rstrip(" ")
            ):
                continue

            abs_idx = body_start + newline_off
            line_no, col, col_end = locate_range(text, abs_idx, 1)
            errors.append(
                ValidationMessage(
                    rule_id="no_soft_wrap_paragraph",
                    msg=(
                        "soft-wrapped paragraph detected — evaluate whether the line "
                        "break is intentional: if so, add `<br/>` or `\\` to make "
                        "it explicit; otherwise remove the stray newline or insert a "
                        "blank line to start a new paragraph (prefer avoiding line "
                        "breaks unless necessary or verbatim-translating source material)"
                    ),
                    line=line_no,
                    col=col,
                    col_end=col_end,
                )
            )

    return errors


def _every_softbreak_is_explicit(nodes: list[AstNode]) -> bool:
    """Return whether each softbreak in *nodes* follows an explicit break.

    A written ``<br/>`` is the author's own line break, and the parser leaves a
    ``softbreak`` node after the tag; a backslash break leaves a ``linebreak``
    node instead, so it never reaches here.  Such an item is not soft-wrapped
    and is not the shape this rule reports.  Walking siblings rather than
    searching the text for the item's first words keeps the two apart, since
    the words an item opens with are not unique to it.
    """
    for node in nodes:
        children = node.get("children")
        if not isinstance(children, list):
            continue
        for index, child in enumerate(children):
            if child.get("type") != "softbreak" or not index:
                continue
            previous = children[index - 1]
            raw = str(previous.get("raw") or "").rstrip()
            if previous.get("type") == "inline_html" and raw.lower().startswith("<br"):
                continue
            if raw.endswith("\\"):
                continue
            return False
        if not _every_softbreak_is_explicit(children):
            return False
    return True


@RULE_REGISTRY.register()
def no_soft_wrap_list(ctx: ValidationContext) -> list[ValidationMessage]:
    """Flag soft-wrapped list items (list line continued without a blank line).

    Uses the mistune AST to detect ``softbreak`` nodes inside ``list_item``
    blocks, automatically skipping code blocks and other false-positive
    scenarios.  Intentional Markdown line breaks (``  `` or ``\\``) produce
    ``linebreak`` AST nodes and are never flagged.
    """
    errors: list[ValidationMessage] = []
    text = ctx.text
    fm = FRONT_RE.match(text)
    body_start = fm.end() if fm else 0
    body = text[body_start:]

    if not ctx.ast:
        return errors

    for item_node in filter_ast(ctx.ast, "list_item"):
        # Check for softbreak anywhere inside the list_item.
        item_children = list(item_node.get("children", []))
        has_softbreak = any(
            c.get("type") == "softbreak" for c in iter_ast(item_children)
        )
        if not has_softbreak:
            continue
        if _every_softbreak_is_explicit(item_children):
            continue

        # Find the first text child for position detection.
        first_text = ""
        for c in iter_ast(item_children):
            if c.get("type") == "text":
                first_text = c.get("raw", "")
                break
        if not first_text:
            continue

        body_idx = body.find(first_text)
        if body_idx == -1:
            continue

        # Exempt intentional hard breaks: find the line containing
        # the softbreak and check if it ends with <br/>, backslash,
        # or two trailing spaces.
        newline_off = body.find("\n", body_idx)
        if newline_off == -1:
            newline_off = len(body)
        line_text = body[body_idx:newline_off]
        if (
            line_text.rstrip().endswith("<br/>")
            or line_text.rstrip().endswith("\\")
            or line_text.rstrip() != line_text.rstrip(" ")
        ):
            continue

        abs_idx = body_start + body_idx
        line_no, col, col_end = locate_range(text, abs_idx, len(first_text))
        errors.append(
            ValidationMessage(
                rule_id="no_soft_wrap_list",
                msg=(
                    "soft-wrapped list item detected — evaluate whether the line "
                    "break is intentional: if so, use `<br/>` or `<p>` to make "
                    "it explicit; otherwise collapse the lines into one (prefer "
                    "avoiding line breaks unless necessary or verbatim-translating "
                    "source material)"
                ),
                line=line_no,
                col=col,
                col_end=col_end,
            )
        )

    return errors


@RULE_REGISTRY.register()
def week_monotonic(ctx: ValidationContext) -> list[ValidationMessage]:
    """Ensure week numbers progress monotonically (with allowed reset to 1).

    Useful for detecting accidental misnumbering of session headings in notes.
    """
    errors: list[ValidationMessage] = []
    prev_week = None
    prev_semester = None
    for header in ctx.session_headers:
        num = int(header.week)
        # A new semester restarts the week count, so a recurrent course may
        # begin a term at any week number.
        if header.semester != prev_semester:
            prev_semester = header.semester
            prev_week = None
        if prev_week is not None and num < prev_week and num != 1:
            line, col, col_end = locate_range(ctx.text, header.pos, len(header.heading))
            errors.append(
                ValidationMessage(
                    rule_id="week_monotonic",
                    msg="week numbers do not progress monotonically (unexpected reset)",
                    line=line,
                    col=col,
                    col_end=col_end,
                )
            )
            break
        prev_week = num
    return errors


# MD028 comment rules -------------------------------------------------------


@RULE_REGISTRY.register()
def md028_missing(ctx: ValidationContext) -> list[ValidationMessage]:
    """Error when adjacent separate blockquotes lack the ``<!-- markdownlint MD028 -->`` separator.

    Uses the mistune AST to find consecutive ``block_quote`` nodes at the top
    level separated only by blank lines (and/or HTML comments).  If no
    ``block_html`` node containing ``markdownlint MD028`` appears between
    them, the comment is missing.
    """
    errors: list[ValidationMessage] = []
    ast = ctx.ast
    if not ast:
        return errors

    prev_bq: AstNode | None = None
    prev_idx = -1

    for idx, node in enumerate(ast):
        if node.get("type") != "block_quote":
            continue

        if prev_bq is not None:
            between = ast[prev_idx + 1 : idx]
            if not between:
                continue
            # Only blank_line and block_html are allowed between adjacent
            # blockquotes for MD028 to apply.
            if not all(n.get("type") in ("blank_line", "block_html") for n in between):
                continue
            if not any(n.get("type") == "blank_line" for n in between):
                continue
            # Check whether an MD028 HTML comment already exists.
            has_comment = any(
                "markdownlint MD028" in n.get("raw", "")
                for n in between
                if n.get("type") == "block_html"
            )
            if has_comment:
                continue

            # Try to locate the start of the second blockquote in the raw text.
            bq_text = _first_text_content(node)
            pos = ctx.text.find(bq_text) if bq_text else -1
            if pos == -1:
                pos = 0
            line, col = locate(ctx.text, pos)
            errors.append(
                ValidationMessage(
                    rule_id="md028_missing",
                    msg=(
                        "two separate blockquotes are adjacent without "
                        "'<!-- markdownlint MD028 -->' separator; add the comment between them"
                    ),
                    line=line,
                    col=col,
                )
            )

        prev_bq = node
        prev_idx = idx

    return errors


def _first_text_content(node: AstNode) -> str:
    """Walk an AST node returning the first raw text content found."""
    if node.get("type") == "text":
        return node.get("raw", "")
    for child in node.get("children", []):
        result = _first_text_content(child)
        if result:
            return result
    return ""


@RULE_REGISTRY.register()
def md028_bad_format(ctx: ValidationContext) -> list[ValidationMessage]:
    """Validate the formatting of existing ``<!-- markdownlint MD028 -->`` comments.

    Checks:
    - Comment text is the exact literal ``<!-- markdownlint MD028 -->``.
    - Exactly one blank line before the comment.
    - Exactly one blank line after the comment.
    - No trailing whitespace on the comment line or the blank lines.
    """
    errors: list[ValidationMessage] = []
    text = ctx.text
    lines = text.splitlines()

    for m in re.finditer(r"<!--(.*?)-->", text, re.DOTALL):
        comment_raw = m.group(0).strip()
        if "MD028" not in comment_raw:
            continue

        full_match = m.group(0)
        match_start = m.start()
        line_no, col, col_end = locate_range(text, match_start, len(full_match))

        # --- sub-rule: comment text must be literal ---
        expected = "<!-- markdownlint MD028 -->"
        if comment_raw != expected:
            errors.append(
                ValidationMessage(
                    rule_id="md028_bad_format/text",
                    msg=(
                        f"MD028 comment must be exactly '{expected}'; "
                        f"found '{comment_raw}'"
                    ),
                    line=line_no,
                    col=col,
                    col_end=col_end,
                )
            )
            continue  # skip further checks for a wrong comment

        # --- sub-rule: exactly one blank line before ---
        comment_line_idx = text[:match_start].count("\n")
        if comment_line_idx < 1:
            # comment is on the first line; can't have a blank line before
            errors.append(
                ValidationMessage(
                    rule_id="md028_bad_format/blank_before",
                    msg="MD028 comment must be preceded by exactly one blank line",
                    line=line_no,
                    col=col,
                    col_end=col_end,
                )
            )
        else:
            prev_line = lines[comment_line_idx - 1]
            if prev_line.strip() != "":
                errors.append(
                    ValidationMessage(
                        rule_id="md028_bad_format/blank_before",
                        msg="MD028 comment must be preceded by exactly one blank line",
                        line=line_no,
                        col=col,
                        col_end=col_end,
                    )
                )
            elif comment_line_idx >= 2 and lines[comment_line_idx - 2].strip() == "":
                # Two blank lines before the comment (i.e. more than one)
                errors.append(
                    ValidationMessage(
                        rule_id="md028_bad_format/blank_before",
                        msg="MD028 comment must be preceded by exactly one blank line (not more)",
                        line=line_no,
                        col=col,
                        col_end=col_end,
                    )
                )

        # --- sub-rule: exactly one blank line after ---
        if comment_line_idx + 1 >= len(lines):
            # Comment is the last line; no blank line after
            errors.append(
                ValidationMessage(
                    rule_id="md028_bad_format/blank_after",
                    msg="MD028 comment must be followed by exactly one blank line",
                    line=line_no,
                    col=col,
                    col_end=col_end,
                )
            )
        else:
            next_line = lines[comment_line_idx + 1]
            if next_line.strip() != "":
                errors.append(
                    ValidationMessage(
                        rule_id="md028_bad_format/blank_after",
                        msg="MD028 comment must be followed by exactly one blank line",
                        line=line_no,
                        col=col,
                        col_end=col_end,
                    )
                )
            elif (
                comment_line_idx + 2 < len(lines)
                and lines[comment_line_idx + 2].strip() == ""
            ):
                # Two blank lines after the comment (i.e. more than one)
                errors.append(
                    ValidationMessage(
                        rule_id="md028_bad_format/blank_after",
                        msg="MD028 comment must be followed by exactly one blank line (not more)",
                        line=line_no,
                        col=col,
                        col_end=col_end,
                    )
                )

        # --- sub-rule: no trailing whitespace ---
        comment_line_text = lines[comment_line_idx]
        if comment_line_text != comment_line_text.rstrip():
            errors.append(
                ValidationMessage(
                    rule_id="md028_bad_format/trailing_whitespace",
                    msg="MD028 comment line must not have trailing whitespace",
                    line=line_no,
                    col=col,
                    col_end=col_end,
                )
            )

    return errors


@RULE_REGISTRY.register()
def html_br_mid_line(ctx: ValidationContext) -> list[ValidationMessage]:
    """Flag <br/> tags used mid-line (not followed by a newline).

    ``<br/>`` must appear at the end of a line (followed by ``\n``) to
    produce an intentional hard break.  When used mid-line it is
    incorrect usage and should be moved to the line end or replaced
    with a blank line.
    """
    errors: list[ValidationMessage] = []
    text = ctx.text
    fm = FRONT_RE.match(text)
    body_start = fm.end() if fm else 0
    body = text[body_start:]

    # Match <br/>, <br>, <br /> variants (case-insensitive).
    br_re = re.compile(r"<br\s*/?>", re.IGNORECASE)

    for m in br_re.finditer(body):
        abs_pos = body_start + m.start()

        # Skip inside code fences.
        if body[: m.start()].count("```") % 2 == 1:
            continue

        # Skip inside inline code (backtick pairs).
        before = body[: m.start()]
        if before.count("`") % 2 == 1:
            continue

        # Check if followed by newline (correct) or more content (wrong).
        after = body[m.end() :]
        if after.startswith("\n") or after.startswith("\r\n"):
            continue  # correct: <br/> at end of line

        line_no, col, col_end = locate_range(text, abs_pos, len(m.group(0)))
        errors.append(
            ValidationMessage(
                rule_id="html_br_mid_line",
                msg=(
                    "<br/> must appear at end of line (followed by newline) — "
                    "move it to the line end or use a blank line instead"
                ),
                line=line_no,
                col=col,
                col_end=col_end,
            )
        )

    return errors


# line edge whitespace ------------------------------------------------------

"""Spaces and tabs stripped from either end of a line by the edge helpers.

A non-breaking space is deliberately absent: it is a typed character with a
meaning, not stray indentation.
"""
_EDGE_SPACE = " \t"

"""Regex matching a line that opens a new block rather than continuing one.

A trailing ``<br/>`` is a real line break only when the line below continues
the same block, so these starts end a break rather than honour it.  A
blockquote is absent on purpose: ``> Warm regards, <br/>`` followed by
``> [redacted]`` is a break inside one quoted paragraph, and 22 lines in the
corpus are written that way.
"""
_EDGE_NEW_BLOCK_RE = re.compile(
    r"^\s*(?:#{1,6}\s|[-*+]\s|\d+[.)]\s|\||```|~~~|-{3,}\s*$|\*{3,}\s*$|_{3,}\s*$)"
)

"""Regex matching a leading marker whose indentation is structure, not a defect."""
_EDGE_LIST_OR_QUOTE_RE = re.compile(r"^(?:[-*+]\s|\d+[.)]\s|>|\|)")


def _edge_tag_ending_at(text: str, end: int) -> re.Match[str] | None:
    """Return the tag match finishing exactly at *end*, or ``None``.

    Only the tag that actually touches the edge counts, which is what keeps
    ``answer<br>text`` and ``part one<br/><br/>part two`` out of the report:
    their tags sit mid-line and the walk never reaches them.
    """
    for m in _CONTENT_HTML_BREAK_RE.finditer(text, 0, end):
        if m.end() == end:
            return m
    return None


def _edge_tag_starting_at(text: str, start: int) -> re.Match[str] | None:
    """Return the tag match beginning exactly at *start*, or ``None``.

    The leading-edge counterpart of :func:`_edge_tag_ending_at`.  Anchoring at
    the edge is what keeps ``answer<br>text`` out of the report: its tag starts
    at column 6, not at column 0.
    """
    return _CONTENT_HTML_BREAK_RE.match(text, start)


def iter_fence_state(text: str, body_start: int) -> Iterator[tuple[int, bool]]:
    """Yield ``(offset, in_fence)`` for every line of *text* from *body_start*.

    ``in_fence`` is ``True`` for the opening delimiter, every content line,
    and the closing delimiter, so a caller asking "is this line inside a code
    block" gets the delimiters too. Those are as much part of the block as
    what sits between them.

    This is a line scan rather than an AST walk because a fence indented by
    four spaces is not a ``block_code`` node: at that indentation CommonMark
    reads the backticks as literal text, so the AST sees nothing and the code
    lines look like ordinary indented text. The delimiter may carry any
    indentation, which is how those fences are written here.

    A fence-looking line in prose opens a block and hides the rest of the
    file from whoever asks. That under-reports rather than mis-reports, which
    is the right way for a linter to be wrong, and ``_is_inside_code_block``
    still runs as a second gate for the fences the AST does see.
    """
    offset = body_start
    fence = ""
    for line in text[body_start:].splitlines(keepends=True):
        m = re.match(r"^\s*(`{3,}|~{3,})", line)
        if m:
            marker = m.group(1)
            if not fence:
                fence = marker[0] * 3
            elif marker[0] == fence[0]:
                fence = ""
            yield offset, True
        elif fence:
            yield offset, True
        else:
            yield offset, False
        offset += len(line)


def _edge_fenced_line_offsets_in_text(text: str, body_start: int) -> frozenset[int]:
    """Return the offsets of the fenced code block lines in *text*.

    Offsets are relative to *text*, not to the body that starts at
    *body_start*, so a caller iterating the body can test its own absolute
    position against this set.
    """
    return frozenset(
        offset for offset, in_fence in iter_fence_state(text, body_start) if in_fence
    )


def _edge_is_br(tag: str) -> bool:
    """Return ``True`` when *tag* is a ``br`` in any spelling.

    ``<br>``, ``<br/>``, ``<br />`` and any case are one tag, and it is the only
    member of the class that can be a legal line break.
    """
    return re.match(r"</?br\s*/?>$", tag, re.IGNORECASE) is not None


def _leading_edge(line: str) -> tuple[int, int, str] | None:
    """Return ``(start, end, reason)`` for the leading edge defect of *line*, or ``None``.

    A run of spaces or tabs at column 0 is leading whitespace, and so is a
    block tag there: this repository breaks a line by ending it with one
    ``<br/>``, so a tag at the start of a line is edge padding, ``<p>``
    included.  The run after the tag counts as well, and the whole run is one
    span.

    Flagged::

        "  answer"      two spaces at column 0
        "  <p>answer"   whitespace, then a tag
        "<br>answer"    a tag at column 0, which breaks nothing
        "<br> answer"   a tag at column 0, then a space
        "  <p> answer"  whitespace, a tag, whitespace, all one span

    Not flagged::

        "answer"        nothing at column 0
        "answer<br/>text"  the tag is mid-line, not on the edge
        "    - card"    a list marker's indent is structure, skipped by the
                       caller rather than here
        ""              an empty line, which is not a defect

    A whitespace-only line is the whole run and is reported once, by this
    side; the trailing helper declines the same line so it is not counted
    twice.  ``(0, 0, ...)`` never comes back, so a clean line is ``None``.
    """
    pos = 0
    while pos < len(line) and line[pos] in _EDGE_SPACE:
        pos += 1
    tag = _edge_tag_starting_at(line, pos)
    if tag is not None:
        pos = tag.end()
        while pos < len(line) and line[pos] in _EDGE_SPACE:
            pos += 1
        return (
            0,
            pos,
            f"line starts with the tag '{tag.group(0)}', which breaks nothing; a break belongs at the end of a line, so delete the tag",
        )
    if pos == 0:
        return None
    run = line[:pos]
    noun = "space" if len(run) == 1 else "spaces"
    return (
        0,
        pos,
        f"line starts with {len(run)} {noun}; a line carries no whitespace at its edge, so delete {'it' if len(run) == 1 else 'them'}",
    )


def _trailing_edge(line: str, next_line: str | None) -> tuple[int, int, str] | None:
    """Return ``(start, end, reason)`` for the trailing edge defect of *line*, or ``None``.

    Spaces or tabs at the end of a line are trailing whitespace.  A tag at the
    end of a line is legal only when it is a single ``<br>`` that breaks to the
    next line, which is the one use the conventions give it.  Everything else at
    that edge is padding and is reported: a second tag, a tag followed by
    whitespace, a tag whose next line is missing or blank or opens a new block,
    a ``<br>`` on the last line of the file, and any ``<p>``, ``</p>``,
    ``</div>`` or ``</li>``, since those open a block rather than break a line.
    The tag class is the one :func:`content_sentence_too_long` uses, so ``<p>``
    counts as whitespace and is still reported.

    Flagged::

        "answer "                one space at the end
        "answer  "               two spaces, a Markdown hard break, and still
                                 whitespace
        "answer<br/> "           whitespace inside the tag boundary
        "answer <br>\\t"         a tab after the tag
        "answer<br/><br/>"       a second tag is padding
        "answer<p>"              a ``<p>`` opens a block, it does not break
        "answer</li>"            the same
        "answer<br/>" + None     a break on the last line goes nowhere
        "answer<br/>" + "# Next" the next line starts a new block
        "answer<br/>" + ""       the next line is blank

    Not flagged::

        "answer<br/>" + "more"     a single break to a continuation, legal
        "answer<br>" + "> more"    the same inside a blockquote
        "answer<br>text"           the tag is mid-line, which
                                   :func:`html_br_mid_line` owns
        "part one<br/><br/>part two"  a mid-line pair separating two visual
                                   paragraphs, correct and out of scope

    *next_line* is the line immediately after, with no line ending, or ``None``
    at end of file.  No line is skipped looking for a continuation: a break
    goes to the next line or it goes nowhere.
    """
    stripped = line.rstrip(_EDGE_SPACE)
    if not stripped:
        return None  # a whitespace-only line is reported once, by the leading rule
    gap = len(line) - len(stripped)
    tag = _edge_tag_ending_at(stripped, len(stripped))
    if tag is None:
        if gap == 0:
            return None
        noun = "space" if gap == 1 else "spaces"
        return (
            len(stripped),
            len(line),
            f"line ends in {gap} {noun}; a line carries no whitespace at its edge, so delete {'it' if gap == 1 else 'them'}",
        )
    text = tag.group(0)
    if gap:
        noun = "space" if gap == 1 else "spaces"
        return (
            len(stripped),
            len(line),
            f"line ends in '{text}' then {gap} {noun}; the tag already ends the line, so delete {'it' if gap == 1 else 'them'} and keep the break in one tag",
        )
    if _edge_is_br(text) and _edge_tag_ending_at(stripped, tag.start()) is None:
        if (
            next_line is not None
            and next_line.strip()
            and not _EDGE_NEW_BLOCK_RE.match(next_line)
        ):
            return None
        where = (
            "there is no line below it"
            if next_line is None
            else "the line below is blank"
            if not next_line.strip()
            else "the line below starts a new block"
        )
        return (
            tag.start(),
            tag.end(),
            f"line ends in '{text}' but {where}; a break tag only breaks when the next line continues this one, so delete the tag or put the continuation on the line below",
        )
    what = (
        "is a second break where one was meant"
        if _edge_is_br(text)
        else "opens a block rather than breaking a line"
    )
    return (
        tag.start(),
        tag.end(),
        f"line ends in '{text}', which {what}; a line break here is one '<br/>' ending the line, so delete it or move it into the text",
    )


@RULE_REGISTRY.register()
def line_leading_whitespace(ctx: ValidationContext) -> list[ValidationMessage]:
    """Flag whitespace at the start of a line, and a block tag sitting there.

    A line opens with its content, never with padding, so spaces or tabs at
    column 0 are a defect and a tag is too: this repository writes a line break
    as one ``<br/>`` at the *end* of a line, which makes a tag at column 0
    padding rather than a break.  Every tag in the class counts, ``<p>``
    included, because the class defines what a line's edge is made of, not what
    may sit on it.

    Flagged::

        "  answer"      two spaces at column 0
        "  <p>answer"   whitespace, then a tag
        "<br>answer"    a tag at column 0
        "<br> answer"   a tag at column 0, then a space
        "  <p> answer"  all three, as one span

    Not flagged::

        "answer"           nothing at column 0
        "answer<br/>text"  the tag is mid-line
        "    - card"       a nested card's indent is structure
        "  > quoted"       a nested quote's indent is structure
        "   "              a whitespace-only line, reported once and only
                           by this rule
        anything inside a fence, a code span, or the frontmatter

    Skips, all of which a false positive would come from: the frontmatter,
    whose ``  - alias`` is meaningful YAML; fenced code, whose Python carries
    its own indentation; inline code spans, which are quoted verbatim; and a
    run that turns out to be the indent of a list item or blockquote, since
    ``qa_nested_indentation`` requires two spaces per level and 16,534 lines in
    the corpus rely on it.
    """
    errors: list[ValidationMessage] = []
    text = ctx.text
    fm = FRONT_RE.match(text)
    body_start = fm.end() if fm else 0
    body = ctx.body
    inline_code = _build_inline_code_ranges(text, ctx.ast)
    fenced = _edge_fenced_line_offsets_in_text(text, body_start)
    offset = 0
    for line in body.splitlines():
        abs_pos = body_start + offset
        offset += len(line) + 1
        if abs_pos in fenced or _is_inside_code_block(abs_pos, text, ctx.ast):
            continue
        if any(start <= abs_pos < end for start, end in inline_code):
            continue
        edge = _leading_edge(line)
        if edge is None:
            continue
        start, end, reason = edge
        if _CONTENT_HTML_BREAK_RE.search(
            line, start, end
        ) is None and _EDGE_LIST_OR_QUOTE_RE.match(line[end:]):
            continue
        line_no, col, col_end = locate_range(text, abs_pos + start, end - start)
        errors.append(
            ValidationMessage(
                rule_id="line_leading_whitespace",
                msg=reason
                + ". Suppress with `<!-- check: ignore-line[line_leading_whitespace]: reason -->`",
                line=line_no,
                col=col,
                col_end=col_end,
            )
        )
    return errors


@RULE_REGISTRY.register()
def line_trailing_whitespace(ctx: ValidationContext) -> list[ValidationMessage]:
    """Flag whitespace at the end of a line, and a block tag that breaks nothing.

    The mirror of :func:`line_leading_whitespace`.  Spaces or tabs at the end of
    a line are a defect, and so is a tag there unless it is a single ``<br>``
    whose next line continues the same block, which is the one break this
    repository writes.  Every tag in the class counts as part of the edge,
    ``<p>`` included, and only ``br`` may sit on it.

    Flagged::

        "answer "                 one space at the end
        "answer  "                two spaces, a Markdown hard break, and still
                                  whitespace
        "answer<br/> "            whitespace inside the tag boundary
        "answer <br>\\t"          a tab after the tag
        "answer<br/><br/>"        a second tag is padding
        "answer<p>"               a ``<p>`` opens a block, it does not break
        "answer</li>"             the same
        "answer<br/>" at EOF      a break to nothing
        "answer<br/>" + "# Next"  the next line starts a new block
        "answer<br/>" + ""        the next line is blank

    Not flagged::

        "answer<br/>" + "more"       a break to a continuation, legal
        "answer<br>" + "> more"      the same inside a blockquote
        "answer<br>text"             the tag is mid-line, so
                                    :func:`html_br_mid_line` owns it
        "part one<br/><br/>part two" a mid-line pair separating two visual
                                    paragraphs, correct and out of scope
        "    - card"                 a nested card's indent is leading, not
                                    trailing, and this rule never sees it
        anything inside a fence, a code span, or the frontmatter

    Skips, all of which a false positive would come from: the frontmatter,
    whose indentation is meaningful YAML; fenced code; and inline code spans,
    which are quoted verbatim.  Two trailing spaces are still reported even
    though Markdown reads them as a hard break, since the convention asks for
    ``<br/>`` instead; an author keeping one suppresses the line.
    """
    errors: list[ValidationMessage] = []
    text = ctx.text
    fm = FRONT_RE.match(text)
    body_start = fm.end() if fm else 0
    body = ctx.body
    inline_code = _build_inline_code_ranges(text, ctx.ast)
    lines = body.splitlines()
    fenced = _edge_fenced_line_offsets_in_text(text, body_start)
    offset = 0
    for index, line in enumerate(lines):
        abs_pos = body_start + offset
        offset += len(line) + 1
        if abs_pos in fenced or _is_inside_code_block(abs_pos, text, ctx.ast):
            continue
        if any(start <= abs_pos < end for start, end in inline_code):
            continue
        next_line = lines[index + 1] if index + 1 < len(lines) else None
        edge = _trailing_edge(line, next_line)
        if edge is None:
            continue
        start, end, reason = edge
        line_no, col, col_end = locate_range(text, abs_pos + start, end - start)
        errors.append(
            ValidationMessage(
                rule_id="line_trailing_whitespace",
                msg=reason
                + ". Suppress with `<!-- check: ignore-line[line_trailing_whitespace]: reason -->`",
                line=line_no,
                col=col,
                col_end=col_end,
            )
        )
    return errors


# content sentence length ----------------------------------------------------

"""Word ceiling above which one sentence of authored content is reported.

Tunable: see :func:`content_sentence_too_long` for the measured distribution behind it.
"""
CONTENT_SENTENCE_WORD_LIMIT = 50

"""Regex matching a fenced code block delimiter line, opening or closing."""
_CONTENT_FENCE_RE = re.compile(r"^\s*(?:```|~~~)")

"""Regex matching a heading line, from ``#`` through ``######``."""
_CONTENT_HEADING_RE = re.compile(r"^\s*#{1,6}(?:\s|$)")

"""Regex matching a list item at any indent, bullet or ordered."""
_CONTENT_LIST_RE = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s")

"""Regex matching a blockquote prefix, stripped before words are counted."""
_CONTENT_QUOTE_RE = re.compile(r"^\s*(?:>\s*)+")

"""Regex matching a ``topic:`` session-metadata line, a list item or bare."""
_CONTENT_TOPIC_RE = re.compile(r"^\s*(?:[-*+]|\d+[.)]\s*)?\s*topic:")

"""Regex matching an HTML comment, blanked before any sentence is counted."""
_CONTENT_HTML_COMMENT_RE = re.compile(r"<!--.*?-->")

"""Regex matching a whole image construct; alt text is blanked with it."""
_CONTENT_IMAGE_RE = re.compile(r"!\[[^\]]*\]\([^)]*\)")

"""Regex matching an inline code span, blanked before any sentence is counted."""
_CONTENT_CODE_SPAN_RE = re.compile(r"`+[^`]*`+")

"""Regex matching a display-math block across lines, blanked before counting.

The interior lines of a multi-line ``$$`` block are not prose; blanking only
a single-line ``$...$`` left three of the ninety-two bare-paragraph hits as
artifacts of this construct.
"""
_CONTENT_DISPLAY_MATH_RE = re.compile(r"\$\$.*?\$\$", re.DOTALL)

"""Regex matching inline LaTeX, blanked before any sentence is counted."""
_CONTENT_INLINE_MATH_RE = re.compile(r"\$[^$\n]*\$")

"""Regex matching an HTML block break, which ends a sentence.

``<br/>``, ``<br>``, ``<p>``, ``</p>``, ``</div>`` and ``</li>`` each end one.
This repository formats a multi-statement answer with them, so a 155-word
"sentence" is often five short statements.  The case is folded in so the
line-edge rules and :func:`content_sentence_too_long` agree on what a tag is.
"""
_CONTENT_HTML_BREAK_RE = re.compile(r"</?(?:br|p|div|li)\s*/?>", re.IGNORECASE)

"""Regex matching a table cell delimiter, blanked before words are counted."""
_CONTENT_PIPE_RE = re.compile(r"\|")

"""Regex splitting prose on a sentence-ending mark followed by whitespace."""
_CONTENT_SENTENCE_SPLIT_RE = re.compile(r"(?<=[.!?])\s+")


def _blank_match(m: re.Match[str]) -> str:
    """Return spaces matching *m*'s length, keeping the surrounding text intact.

    Blanking rather than deleting keeps every offset in the blanked string
    valid for the original one, so a message can point at the exact span it
    measured, and leaves the neighbouring words separated rather than fused.
    """
    return " " * len(m.group(0))


def _break_as_sentence_end(m: re.Match[str]) -> str:
    """Return *m*'s HTML break as a full stop plus padding of the same length.

    Same-length output keeps offsets aligned, while the full stop lets the
    existing sentence-splitting regex see the break as a sentence boundary.
    """
    return "." + " " * (len(m.group(0)) - 1)


def _blank_display_math(text: str) -> str:
    """Return *text* with every ``$$ ... $$`` display block blanked.

    Line breaks inside the block are kept, so the blanked text still splits
    into the same lines at the same offsets as *text*.
    """
    return _CONTENT_DISPLAY_MATH_RE.sub(
        lambda m: "".join(c if c in "\r\n" else " " for c in m.group(0)), text
    )


def _iter_sentence_spans(text: str) -> Iterator[tuple[int, int]]:
    """Yield the ``(start, end)`` span of every sentence in *text*.

    Spans are the pieces left by splitting on a sentence-ending mark followed
    by whitespace, and may be empty where the text begins or ends with one.
    """
    start = 0
    for m in _CONTENT_SENTENCE_SPLIT_RE.finditer(text):
        yield start, m.start()
        start = m.end()
    yield start, len(text)


def _content_reference_ranges(
    text: str, ast: list[AstNode] | None
) -> list[tuple[int, int]]:
    """Return the ``(start, end)`` byte ranges of every ``## references`` section.

    A section runs from just after its level-2 heading to the next heading of
    the same or higher level, or to the end of the file.  Reference lines are
    measured, because a citation carries a real sentence of its own.
    """
    ranges: list[tuple[int, int]] = []
    headers = _build_filtered_header_positions(text, ast)
    for i, (_pos, level, m) in enumerate(headers):
        if level != 2 or _normalize_heading_text(m.group(2)) != "references":
            continue
        end = len(text)
        for next_pos, next_level, _ in headers[i + 1 :]:
            if next_level <= level:
                end = next_pos
                break
        ranges.append((m.end(), end))
    return ranges


def _content_units(line: str, in_references: bool) -> list[tuple[str, int, int]]:
    """Return the ``(kind, start, end)`` units of *line* to measure.

    Most lines are one unit.  A two-sided ``::@::`` card is two, because its
    prompt and its answer are separate sentences: counted whole, they fuse
    into one apparent sentence and every long card is double-counted.  A
    one-sided ``:@:`` card has no prompt side and is measured as written.

    ``None`` is never returned; a line with nothing to measure yields an empty
    list, which is the signal to skip it.  An indented line that opens no list
    item and no quote is the continuation of the line above it, and is left to
    :func:`no_soft_wrap_paragraph`.
    """
    if not line.strip() or _CONTENT_HEADING_RE.match(line):
        return []

    split = line.find("::@::")
    if split != -1:
        units = [("flashcard prompt", 0, split)]
        if line[split + len("::@::") :].strip():
            units.append(("flashcard answer", split + len("::@::"), len(line)))
        return units
    if ":@:" in line:
        return [("flashcard answer", 0, len(line))]

    if _CONTENT_QUOTE_RE.match(line):
        # Quoted text is verbatim: the author must not rewrite it, so a
        # warning here is unactionable and would only ever need a
        # suppression.  Same reason transcludes/ is skipped.
        return []
    if "|" in line:
        return [("table row", 0, len(line))]
    if in_references:
        return [("reference line", 0, len(line))]
    if _CONTENT_TOPIC_RE.match(line):
        return [("session topic", 0, len(line))]
    if _CONTENT_LIST_RE.match(line):
        return [("list item", 0, len(line))]
    if line[0].isspace():
        # a soft-wrapped continuation, not a paragraph of its own
        return []
    return [("paragraph", 0, len(line))]


@RULE_REGISTRY.register()
def content_sentence_too_long(ctx: ValidationContext) -> list[ValidationMessage]:
    """Warn when one sentence of authored text runs past the word limit.

    A reader loses the thread well before the end of a sentence this long.
    The sentence is usually grammatical, and that is not the problem: the
    problem is its length and nothing else.

    Measured, not just running prose: bare paragraphs, list items, table
    rows, flashcard prompts and answers, the lines of a ``## references``
    section, and ``topic:`` session-metadata lines. Every hit names the kind
    of text it measured, so the reader knows what the count covered.

    Two sentences that look identical to a character counter differ here. A
    flashcard prompt and its answer sit on one line as ``- what is X ::@:: Y``,
    and the whole line fuses into one apparent sentence. Counted that way, a
    note full of ordinary cards produces 252 hits over 50 words, of which 92
    are sentences no author ever wrote. The prompt and the answer are
    therefore split and measured apart, and the 252 becomes 160. A bulleted
    answer broken by ``<br/>`` is a second example of the same fault: five
    short statements written as one 155-word "sentence", so a block break
    ends a sentence.

    Three more things are stripped or skipped before anything is counted.
    Display math is blanked across lines first, so the interior of a
    ``$$ ... $$`` block is not read as prose; without that, a raw
    Taylor-series line is reported as a 109-word sentence. A sentence with no
    words is ignored, because dense ``{@{ }@}`` cloze markup leaves
    punctuation-only shards behind. And a whole ``![alt](url)`` image goes
    with its alt text, because the long descriptive alt text this repository
    writes is deliberate.

    Also skipped, each for a reason rather than by habit: blockquote lines,
    since quoted text is verbatim and the author must not rewrite it, so a
    warning there is unactionable; files under a ``transcludes/`` directory,
    which hold imported Wikipedia and run far longer than authored notes;
    frontmatter and heading lines; fenced code blocks and their contents;
    inline code spans; LaTeX in both ``$...$`` and ``$$...$$``; and HTML
    comments.

    The limit is measured, not guessed. Counting ``::@::`` prompts and answers
    apart and treating ``<br/>`` and ``<p>`` as sentence breaks, over the 821
    notes here that sit outside every ``transcludes/`` directory::

        bare_paragraph   n=25,680   >50: 95
        qa answer        n=42,558   >50: 109
        qa prompt        n=21,882   >50: 2
        list_item        n=18,518   >50: 10
        table_row        n= 2,528   >50: 5
        reference_entry  n=   287   >50: 0     max 39 words
        session_topic    n=   762   >50: 1
        COMBINED         n=130,310  >50: 222

    A 30-word ceiling was rejected. It fires on 10.9% of sentences, mostly on
    correct enumerations and IFRS definitions, and a rule that cries wolf
    costs a suppression to maintain at every site it misfires. Fifty words
    fires on 0.17%, and those are the run-ons.

    Retune the constant against that table rather than by feel. The qa-answer
    row is the one to watch: it reads 109 here and 160 without the ``<br/>``
    split, and all 49 of the difference are bulleted answers that are already
    separate short statements.

    A ``check: ignore-line[content_sentence_too_long]`` comment at the end of
    the line suppresses the warning. The validator applies it centrally, and
    :func:`misplaced_suppression_comment` keeps it from drifting.
    """
    errors: list[ValidationMessage] = []
    text = ctx.text

    if any(part.casefold() == "transcludes" for part in ctx.path.parts):
        return errors

    fm = FRONT_RE.match(text)
    body_start = fm.end() if fm else 0
    code_ranges = _build_code_block_ranges(text, ctx.ast)
    reference_ranges = _content_reference_ranges(text, ctx.ast)
    # Display math spans lines, so it is blanked once over the whole file and
    # the line loop below reads the blanked copy, which keeps every offset.
    blanked = _blank_display_math(text)

    in_fence = False
    line_start = 0
    for raw, masked in zip(text.split("\n"), blanked.split("\n"), strict=True):
        line = raw.rstrip("\r")
        prose = masked.rstrip("\r")
        offset = line_start
        line_start += len(raw) + 1

        if _CONTENT_FENCE_RE.match(line):
            in_fence = not in_fence
            continue
        if in_fence or offset < body_start:
            continue
        if any(start <= offset < end for start, end in code_ranges):
            continue

        units = _content_units(
            line, any(start <= offset < end for start, end in reference_ranges)
        )
        if not units:
            continue

        for kind, unit_start, unit_end in units:
            # Blank the markup that is not prose, and turn an HTML break into
            # a sentence end.  Both keep the length, so spans below are also
            # spans of the original line.
            unit = prose[unit_start:unit_end]
            unit = _CONTENT_HTML_COMMENT_RE.sub(_blank_match, unit)
            unit = _CONTENT_IMAGE_RE.sub(_blank_match, unit)
            unit = _CONTENT_CODE_SPAN_RE.sub(_blank_match, unit)
            unit = _CONTENT_INLINE_MATH_RE.sub(_blank_match, unit)
            unit = _CONTENT_QUOTE_RE.sub(_blank_match, unit)
            unit = _CONTENT_HTML_BREAK_RE.sub(_break_as_sentence_end, unit)
            unit = _CONTENT_PIPE_RE.sub(_blank_match, unit)

            for sent_start, sent_end in _iter_sentence_spans(unit):
                words = len(unit[sent_start:sent_end].split())
                if not words or words <= CONTENT_SENTENCE_WORD_LIMIT:
                    continue
                line_no, col, col_end = locate_range(
                    text,
                    offset + unit_start + sent_start,
                    sent_end - sent_start,
                )
                errors.append(
                    ValidationMessage(
                        rule_id="content_sentence_too_long",
                        msg=(
                            f"Prose sentence is {words} words "
                            f"(over {CONTENT_SENTENCE_WORD_LIMIT}) in a {kind}. "
                            "A reader loses the thread in a sentence this long. "
                            "Split it, move the trailing clause into its own "
                            "sentence, or turn the list into bullets. Suppress with:\n"
                            + html_cpt(
                                "check: ignore-line[content_sentence_too_long]: reason"
                            )
                        ),
                        severity=Severity.WARNING,
                        line=line_no,
                        col=col,
                        col_end=col_end,
                    )
                )
    return errors
