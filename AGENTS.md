# AGENTS

Personal Markdown knowledgebase with flashcards, tutorials, and archived online content.

## Quick reference

- __`general/`__: Wikipedia encyclopedia articles (verbatim, flashcard-enabled)
- __`special/`__: Coursework, tutorials, frameworks, language texts
- __`archives/`__: Archived media and web content (Wikimedia Commons, sparse)
- __`scripts/`__: Python scripts (init, convert_wiki, pack, publish, templates)

__Git submodules__: `private/`

__Not submodules__: `self/stash/` remains part of this repository and stores user-managed scratch scripts.

__Submodule hierarchy__: Innermost `AGENTS.md` takes priority.

__Intent & ownership__: This is primarily a public knowledgebase; most content (encyclopedic articles, tutorials, course notes) is intended to be public and editable by maintainers. Small, well-documented fixes are welcome via PRs. Avoid bulk or automated rewrites unless there is an agreed plan and review.

__Public vs private__: Keep content public unless it contains PII, confidential academic records, commercial/embargoed research, or contracts. If in doubt, place in `private/` and consult the owner. Non-in-class submission artifacts (attachments, submissions, solutions, authored assignment content) go to `private/` by default; see `academic-ingest`.

## Quick start: Common workflows

__Creating notes__:

```bash
# Scaffold new wiki-sourced note (see ingest-wikipedia skill)
uv run -m scripts.new_wiki_page
uv run -m scripts.convert_wiki --clipboard  # Paste Wikipedia HTML from clipboard
# Flashcards are created automatically by the build; do not run
# `uv run -m init generate` yourself.
```

__Maintaining content__:

```bash
# The repository rebuild workflows handle regeneration; agents and
# authors typically do not invoke `uv run -m init generate` manually.

# If you need to clear stale generated regions, the clear command is
# available:
uv run -m init clear --type CONTENT <optional-paths>
```

__Organizing & publishing__:

```bash
# Generated content is rebuilt automatically during packaging; manual
# `uv run -m init generate` is not required.

# Create PageRank-optimized bundle (see tools skill)
uv run -m pack -o pack.zip -n 25 --damping-factor 0.5 <paths>

# Mirror private→public filtered history (see tools skill)
uv run -m publish --paths-file paths.txt
```

For detailed workflows, see [core-workflows.instructions.md](.agents/instructions/core-workflows.instructions.md). Instruction metadata now lives in each file's frontmatter. Only `name`, `description`, and `applyTo` are supported keys in instruction frontmatter—do not add extra fields.

## Dependencies

- __Python >=3.14__ — declared in `pyproject.toml` (this is the canonical source of Python dependency metadata).
- __Node.js 24+__ with `package.json` packages (commitlint, markdownlint, prettier, etc.).
- External tools: `git`, `git-filter-repo`.
- Obsidian math: Extended MathJax for Obsidian 1.12.7; Shared TeX Preamble for Obsidian 1.15.0+. Both read `.obsidian/plugins/obsidian-latex/preamble.sty`.

---

## Developer tooling & testing conventions

- `pyproject.toml` is the canonical Python dependency source. No `requirements.txt`. Runtime deps in `[project].dependencies`, dev tools in `[dependency-groups].dev`, inline-script deps in `[dependency-groups].scripts`.
- Inline `# /// script` files: shebang on line 1, alphabetized keys, `requires-python = ">=3.13.0"`.
- `bun install` runs `postinstall` → `uv sync` (installs dev extras). Then `bun run prepare` registers prek hooks.
- Linters: `prettier`, `markdownlint-cli2`, `ty`, `ruff`. Git hooks via `prek.toml`.
- Python entry points: see `.agents/instructions/python-entry-points.instructions.md`.
- Tests: mirror source layout under `tests/`, so one test file answers one source file. `tests/test_generate_figures.py` is the exception: it discovers every `attachments/generate_figures.py` under `special/` and runs the same normaliser checks over each, so adding a course or a generator needs no test edit. Use `pytest`, `pytest.mark.anyio` for async, `tmp_path: os.PathLike[str]` fixtures, `os.fspath()` for path conversion. Async helpers from Asyncer, not `anyio` directly.
- Type checking: `uv run --locked ty check`. Prefer PEP 585 builtins (`list[str]`, `dict[str, int]`) and `collections.abc` for abstract types. No `typing.List`/`typing.Dict`.
- Coverage: `pytest-cov` (`--cov=./`).
- Pre-commit: `bun run format` + `bun run check` before committing. Follow `.agents/instructions/commit-convention.instructions.md`.

---

## Setup

```bash
bun install            # installs node deps; postinstall runs uv sync for Python dev extras
bun run prepare        # registers prek hooks
```

Prefer `bun run <script>` wrappers (see `package.json`). `bun run check` → markdownlint. `bun run format` → formatting. `bun run commitlint` → commit validation. When targeting specific files with `check:md`/`format:md`, append `--no-globs` and list exact filenames.

## Custom instructions

Instruction files in `.agents/instructions/` auto-apply via `applyTo` globs. See [`.agents/instructions/README.md`](.agents/instructions/README.md) for the full index.

## Agent skills

Enable `chat.useAgentSkills` in VS Code for auto-loading. See `.agents/skills/` for details:

__Skills metadata__: Each skill is self-described in its `SKILL.md` frontmatter with `name` and `description`; `argument-hint`, `compatibility`, `disable-model-invocation`, `license`, `metadata`, and `user-invocable` are the only other supported keys (see [`.agents/skills/README.md`](.agents/skills/README.md)). Agents may inspect individual skill documents directly.

### Content creation & ingestion

- __[ingest-wikipedia](.agents/skills/ingest-wikipedia/SKILL.md)__ — Import Wikipedia articles, normalize links/media, scaffold new notes
- __[pytextgen](.agents/skills/pytextgen/SKILL.md)__ — Regenerate/clear content blocks, fence syntax, cloze markup, debugging
- __[tools](.agents/skills/tools/SKILL.md)__ — Repository-wide tooling overview (includes templates & academic LMS converters), tool coordination, dependency management
- __[pyarchivist](.agents/skills/pyarchivist/SKILL.md)__ — Archive online content, auto-maintain `index.md`, media management

### Academic material ingestion

- __[academic-ingest](.agents/skills/academic-ingest/SKILL.md)__ — Single entry point: classify input, resolve course, dispatch to CRUD skill
- __[academic-vision](.agents/skills/academic-vision/SKILL.md)__ — Look at the images a material carries: classify figures, read what only a picture shows, verify drawings and crops before they reach a note
- __[academic-video](.agents/skills/academic-video/SKILL.md)__ — Read a linked video's content from its subtitles; a video without usable subtitles is deferred and the user is asked once, at the end, to have it watched
- __[academic-lint](.agents/skills/academic-lint/SKILL.md)__ — Validate academic notes after edits (wraps main.py)
- __[academic-writing](.agents/skills/academic-writing/SKILL.md)__ — Pass over a note's written content so the information arrives in the order a reader needs it
- __[academic-crud-course-index](.agents/skills/academic-crud-course-index/SKILL.md)__ — Top-level `index.md`, exams, logistics, course scaffolding
- __[academic-crud-index](.agents/skills/academic-crud-index/SKILL.md)__ — Sub-directory `index.md` (shared utility)
- __[academic-crud-submission](.agents/skills/academic-crud-submission/SKILL.md)__ — Labs, tutorials, lectures, assignments (shared hierarchy)
- __[academic-crud-topic-note](.agents/skills/academic-crud-topic-note/SKILL.md)__ — Standalone concept and lecture notes
- __[academic-crud-question](.agents/skills/academic-crud-question/SKILL.md)__ — Problem sets, iPRs, quizzes (no submission)
- __[academic-crud-agents](.agents/skills/academic-crud-agents/SKILL.md)__ — Course-level `AGENTS.md` files
- __[academic-crud-attachments](.agents/skills/academic-crud-attachments/SKILL.md)__ — Attachments directories at any level
- __[academic-crud-transcludes](.agents/skills/academic-crud-transcludes/SKILL.md)__ — Wikipedia articles included by reference
- __[academic-deprecated](.agents/skills/academic-deprecated/SKILL.md)__ — Deprecated patterns (documentation-only)
- __[create-flashcards](.agents/skills/create-flashcards/SKILL.md)__ — Flashcard markup (referenced by academic skills)

__Skill flow__: Start with `academic-ingest` for all ingestion. It dispatches to the appropriate CRUD skill, `academic-vision` covers every step that depends on what an image shows, and `academic-video` covers a video link the material carries. Run `academic-lint` after every edit. Most workflows use multiple skills in sequence; see individual skill files for cross-references and integration guidance.

## Recent updates

- 2026-12-03: Each `attachments/` directory holds one generator, always `generate_figures.py`: the old `generate_circuit_diagrams.py`, `generate_pipe_diagram.py`, and `analyze.py` names merged into it, and twelve scripts were renamed or merged across the courses. Every generated text file has no trailing whitespace on any line and ends in exactly one newline, forced at the save layer so `trailing-whitespace` and `end-of-file-fixer` have nothing to fix. A generator's docstrings now carry only what the code cannot show: what it draws, where it writes, and which Commons search came up empty. `tests/test_generate_figures.py` discovers every generator and runs the same normaliser checks over each. See "Generating the rest" in `.agents/skills/academic-crud-attachments/SKILL.md`.
- 2026-11-30: Academic lint scores readability with textstat 0.7.13 and vendored nltk data under `main_mods/nltk_data`, so a lint run never downloads; Gunning Fog and Dale-Chall treat terms taught by other notes in the course and name-shaped proper nouns as familiar, a note's own headings do not count, and whole-course verdicts were re-baselined; see "Readability rules" in `.agents/skills/academic-lint/SKILL.md`.
- 2026-10-25: A course `index.md` takes its session mapping from the course's own module list, not from the handouts: a note is listed under every dated class that taught it, with only the sections that class reached, never all of it under the class that posted the file. The `session_topic_source_unit` rule rejects a `- topic:` naming the material (`class note 5`, `notes #5 and #6`, `handout`, `slides`, `remaining material`), and gap sessions carry `status: unscheduled; <reason>`. See "Which session gets which material" in `.agents/skills/academic-crud-course-index/SKILL.md`.
- 2026-10-21: The lint suite gained an always-on change audit and eleven rules. Three workspace warnings (`change_append_bias` at 300 bytes and 3:1 added-to-deleted, `change_flat_section_growth`, `change_note_without_index`) read the uncommitted diff against `HEAD`, cannot be suppressed, and clear when the user commits. Two structure rules measure the widest run of sibling sections that never nest, as `width / 3`: 4 to 6 is `header_hierarchy_thin` (warning) and 7 or more is `header_hierarchy_flat` (error), so a note groups its sections from four flat ones up. `header_generic_article` (error) rejects a section name opening on `the`, `a`, `an` and the demonstratives; `header_question_form` and `header_sentence_like` reject headings phrased as questions or sentences. Seven readability metrics score every topic note against a single density limit, prose and cards apart: 1 or 2 violations is a warning, 3 or more an error, and plain prose under every limit is never a defect. The writing contract lives in `.agents/instructions/academic-notes.instructions.md` and follows Wikipedia's Manual of Style; a prose pass runs in a fresh-context child and cuts before it adds.
- 2026-04-20: Inline `# /// script` deps must appear in `[dependency-groups].scripts`. `self/stash/` is parent-repo; only specific `self/*` are submodules.
- 2026-03-02: All warnings treated as errors (fix or suppress with rationale).
- MD060: ignore; human fixes table formatting.

## AI agent quickstart

- Enable `chat.useAgentsMdFile = true` and `chat.useAgentSkills = true`.
- Startup: `bun install` → `bun run prepare` → `bun run format` → `bun run check` → `bun run test`.
- Content regenerates automatically; do not run `uv run -m init generate`.
- Academic prose follows the writing contract in `.agents/instructions/academic-notes.instructions.md`: Wikipedia style, cut before you add, map the note before editing it.
- See `core-workflows.instructions.md` for detailed workflows and gotchas.
