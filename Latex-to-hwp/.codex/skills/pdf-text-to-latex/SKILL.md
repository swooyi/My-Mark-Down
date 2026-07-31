---
name: pdf-text-to-latex
description: Convert exam PDF text into LaTeX-formatted Markdown for Latex-to-hwp process step 1. Use when extracting text from mock exam, CSAT, math worksheet, answer, or explanation PDFs and saving the text portion as .md before image cropping or HWP conversion.
---

# PDF Text to LaTeX

## Workflow

1. Read the source PDF and extract only the text content for the target Markdown draft.
2. Read `references/math-format-rule.md` before writing or revising any math expression.
3. Preserve problem structure, choice numbers, answer labels, explanation labels, Korean text, and punctuation unless the PDF text extraction clearly corrupted them.
4. Convert math, numbers, English variables, and symbols into LaTeX notation according to the reference.
5. Save the result as Markdown. Do not perform HWP syntax conversion in this skill.

## Required Reference

- Load `references/math-format-rule.md` for the project math formatting rules.
- If the repository root also has `math-format-rule.md`, treat it as the source of truth when it differs from this bundled reference.

## Core Rules

- Do not wrap an entire Korean sentence in math notation.
- Put only formulas, numbers, English variables, and symbols inside math notation.
- Do not put problem numbers, choice numbers, answer numbers, ㄱ/ㄴ/ㄷ, (가)/(나), or normal punctuation inside math notation.
- Do not use `\displaystyle`.
- Use `\frac` or `\dfrac` for fractions.
- Prefer `\times` when an explicit multiplication sign is needed.
- Use `\cdot` only when specifically needed.
- Use `\varnothing` for the empty set symbol.
- Use inline math `\(...\)` and display math `\[...\]` for ordinary Markdown drafts unless the active task specifies another delimiter.

## Output Boundary

This skill produces the step 1 text Markdown only. Image cropping and final LaTeX-to-HWP conversion are separate pipeline steps.
