---
name: latex-to-hwp-markdown
description: Convert LaTeX-formatted Markdown into HWP-ready Markdown for Latex-to-hwp process step 3. Use when transforming extracted exam, CSAT, mock exam, answer, or explanation drafts into Korean HWP math input syntax.
---

# LaTeX to HWP Markdown

## Workflow

1. Read the LaTeX Markdown draft produced by step 1.
2. Read `references/latex-hwp-conv.md` before converting math syntax.
3. Convert only math regions from LaTeX to HWP math input syntax.
4. Preserve non-math text, problem tags, choice numbers, answer labels, explanation labels, figure/table markers, Korean prose, and punctuation.
5. Save the converted HWP-ready result as Markdown.

## Required Reference

- Load `references/latex-hwp-conv.md` for the project LaTeX-HWP conversion rules.
- If the repository root also has `latex-hwp-conv.md`, treat it as the source of truth when it differs from this bundled reference.

## Core Rules

- Recognize input math delimited by `$...$`, `$$...$$`, `\(...\)`, and `\[...\]`.
- In final output, wrap every converted math region with exactly one `$` on each side.
- Do not leave `$$...$$` in final output.
- Remove LaTeX backslashes unless a specific conversion rule says otherwise.
- Convert fractions to `{...} over {...}` and do not use `/` as a fraction marker.
- Convert line breaks inside math from `\\` to `#`.
- Convert `\left` and `\right` into `LEFT` and `RIGHT`.
- Convert `\varnothing` into `EMPTYSET`.
- Keep answer/explanation form as:

```text
정답 ①
[해설]
해설 내용
```

## Final Check

Before finishing, check that math contains no leftover LaTeX commands such as `\frac`, `\sqrt`, or `\sum`, all final math chunks use `$...$`, and non-math Korean text has not been changed.
