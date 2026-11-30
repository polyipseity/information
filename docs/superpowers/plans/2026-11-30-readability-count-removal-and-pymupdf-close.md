# Readability Count Removal and PyMuPDF Close Implementation Plan

> __For agentic workers:__ REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

__Goal:__ Remove the volatile corpus counts from the academic-lint skill documentation and close the PyMuPDF SWIG warning item as an accepted upstream limitation.

__Architecture:__ One documentation edit replaces measurement figures with the behavioural rule they illustrated, and one record edit states the upstream limitation with its evidence. The pytest configuration stays untouched.

__Tech Stack:__ Markdown, `markdownlint-cli2`, `rg`, pytest for verification.

__Spec:__ Owner decisions in the 2026-11-30 session, recorded in `daily/2026-11-30.md`; measurements and upstream findings verified below.

## Global Constraints

- Only `.agents/skills/academic-lint/SKILL.md` is modified. No test, config, or Python file changes.
- Keep the policy thresholds in that paragraph: 120 words, 8 sentences, 60 words, 4 sentences.
- Remove every corpus count: `525`, `127`, `244`, `170 to 77`, and `26`.
- Do not weaken the sentence `A note's own headings contribute nothing, so it cannot certify its own text as familiar; a term no other note teaches stays an ordinary word.`
- Do not edit `.markdownlint*` files.
- Follow the repository markdown conventions: one paragraph per line, no hard wrapping.

---

### Task 1: Remove the volatile counts from the academic-lint skill

__Files:__

- Modify: `.agents/skills/academic-lint/SKILL.md:117`
- Modify: `.agents/skills/academic-lint/SKILL.md:119`

__Interfaces:__

- Consumes: nothing.
- Produces: nothing. Documentation only.

- [ ] __Step 1: Write a failing check that fails while the counts remain__

For a documentation edit, the "failing test" is the check the task must make pass. Run:

```bash
rg -n '\b525\b|\b127\b|\b244\b|170 to 77|\b26 abbreviations\b' .agents/skills/academic-lint/SKILL.md
```

Expected: FAIL, meaning the command finds matches. It prints line 117 (`26 abbreviations`) and line 119 (`525`, `127`, `244`, `170 to 77`).

- [ ] __Step 2: Edit line 117__

Replace this sentence:

```markdown
The sentence splitter is ours, not textstat's. It protects the 26 abbreviations listed in `main_mods/readability_extract.py`, in any case, and keeps decimal points inside numbers.
```

with:

```markdown
The sentence splitter is ours, not textstat's. It protects the abbreviations listed in `main_mods/readability_extract.py`, in any case, and keeps decimal points inside numbers.
```

The abbreviation list itself is the source of truth; the count beside it only goes stale.

- [ ] __Step 3: Edit line 119__

Replace this sentence:

```markdown
Across 525 notes the mask cleared 127 Fog and 244 Dale-Chall false positives, and error-level notes fell from 170 to 77.
```

with:

```markdown
Those masked terms therefore do not raise either score.
```

Line 119 then reads, in full:

```markdown
Gunning Fog and Dale-Chall score a copy of the prose in which the course's terms, drawn from other notes in the course, and name-shaped proper nouns become the one-syllable word `thing`. The other five metrics read the prose as written. A note's own headings contribute nothing, so it cannot certify its own text as familiar; a term no other note teaches stays an ordinary word. Those masked terms therefore do not raise either score. textstat's nltk data is vendored under `main_mods/nltk_data` and extracted once per run, so a lint never reaches the network.
```

- [ ] __Step 4: Run the check again to verify it passes__

Run:

```bash
rg -n '\b525\b|\b127\b|\b244\b|170 to 77|\b26 abbreviations\b' .agents/skills/academic-lint/SKILL.md
```

Expected: PASS, meaning no matches. `rg` exits 1 and prints nothing.

- [ ] __Step 5: Verify the retained thresholds and the self-exclusion rule__

Run:

```bash
rg -n 'Prose needs 120 words and 8 sentences|cards need 60 words and 4 sentences|cannot certify its own text as familiar' .agents/skills/academic-lint/SKILL.md
```

Expected: PASS, one match per phrase across lines 117 and 119.

- [ ] __Step 6: Run the Markdown lint on the edited file__

Run:

```bash
bun run check:md --no-globs .agents/skills/academic-lint/SKILL.md
```

Expected: PASS with no findings.

- [ ] __Step 7: Commit__

```bash
git add .agents/skills/academic-lint/SKILL.md
git commit -m "docs(lint): drop volatile corpus counts from the skill"
```

---

### Task 2: Record the PyMuPDF SWIG warnings as an accepted upstream limitation

__Files:__

- Modify: `.agents/skills/academic-lint/SKILL.md` — append one sentence to the readability paragraph edited in Task 1, which ends with the vendored-nltk sentence.

__Interfaces:__

- Consumes: nothing.
- Produces: nothing. Documentation only.

__Verified evidence to state, not re-derive:__

- PyMuPDF `2.2`, released `2026-11-25`, was installed in a throwaway venv and imported under `warnings.simplefilter('always')`; it emitted all five warnings: `SwigPyPacked` twice, `SwigPyObject` twice, `swigvarlink` once.
- `pymupdf/PyMuPDF#3931` says macOS builds still use SWIG `4.3.1` because SWIG `4.4.0` has the macOS defect `swig/swig#3279`; non-macOS builds use `4.4.0` and may not warn.
- `pymupdf/PyMuPDF#3931` closes with “there's nothing we can do in PyMuPDF to avoid these warnings”.
- `pymupdf/PyMuPDF#4392` records a segfault when PyMuPDF is imported with warnings treated as errors.
- Current tree: `pymupdf 1.28.2`, `12 passed, 50 warnings` for `tests/scripts/special/test_convert_document.py`; the suite total is `2049 passed, 50 warnings`.

- [ ] __Step 1: Write a failing check that fails while the limitation is unrecorded__

Run:

```bash
rg -n 'SWIG|swigvarlink|PyMuPDF' .agents/skills/academic-lint/SKILL.md
```

Expected: FAIL, meaning no match, because the file does not mention the limitation.

- [ ] __Step 2: Add the limitation sentence__

Append this sentence to the end of the `Gunning Fog and Dale-Chall` paragraph edited in Task 1, after the vendored-nltk sentence:

```markdown
On macOS, PyMuPDF's SWIG bindings emit `DeprecationWarning`s for builtin types without `__module__`; the warnings come from the dependency, so the suite leaves them alone.
```

The paragraph then ends:

```markdown
… textstat's nltk data is vendored under `main_mods/nltk_data` and extracted once per run, so a lint never reaches the network. On macOS, PyMuPDF's SWIG bindings emit `DeprecationWarning`s for builtin types without `__module__`; the warnings come from the dependency, so the suite leaves them alone.
```

- [ ] __Step 3: Run the check again to verify it passes__

Run:

```bash
rg -n 'SWIG|swigvarlink|PyMuPDF' .agents/skills/academic-lint/SKILL.md
```

Expected: PASS, one match on the edited paragraph.

- [ ] __Step 4: Confirm pytest configuration is untouched__

Run:

```bash
git diff --stat -- pyproject.toml
```

Expected: PASS, no output, because `pyproject.toml` is unmodified.

- [ ] __Step 5: Run the Markdown lint on the edited file__

Run:

```bash
bun run check:md --no-globs .agents/skills/academic-lint/SKILL.md
```

Expected: PASS with no findings.

- [ ] __Step 6: Commit__

```bash
git add .agents/skills/academic-lint/SKILL.md
git commit -m "docs(lint): record the PyMuPDF warning as upstream"
```

---

### Task 3: Verify the slice and close the item list

__Files:__

- No file changes. Verification only.

__Interfaces:__

- Consumes: the committed tree from Tasks 1 and 2.
- Produces: the final evidence for the close-out report.

- [ ] __Step 1: Confirm the working tree is clean__

Run:

```bash
git status --porcelain
```

Expected: PASS, no output.

- [ ] __Step 2: Run the full test suite__

Run:

```bash
bun run test
```

Expected: PASS, `2049 passed`, with `50 warnings` from PyMuPDF. The warning count is the accepted upstream limitation recorded in Task 2, not a regression.

- [ ] __Step 3: Run the type check__

Run:

```bash
uv run --locked ty check
```

Expected: PASS, `All checks passed!`.

- [ ] __Step 4: Run the scoped quality checks__

Run:

```bash
bun run check:md --no-globs .agents/skills/academic-lint/SKILL.md
```

Expected: PASS with no findings.

- [ ] __Step 5: Report the close-out__

Report these four items and no others:

1. Remote integration: dropped by owner decision. No action, no mention in future status.
2. Volatile counts: removed by Task 1. No measurement figures remain in the skill.
3. `.pi/` markdownlint findings: dropped by owner decision. No action.
4. PyMuPDF warnings: accepted as an upstream limitation by Task 2, with PyMuPDF `2.2` and `#3931` as the evidence.

No item remains open.
