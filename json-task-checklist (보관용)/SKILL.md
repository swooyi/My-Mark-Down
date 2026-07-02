---
name: json-task-checklist
description: Create and maintain JSON task checklists for multi-step editing, data cleanup, document conversion, validation-heavy changes, or any task that should be resumable and auditable. Use when Codex should plan work before editing, split work into ordered tasks, track completion with check booleans, protect fields from accidental changes, continue only unfinished work from a prior run, or manage checklist filenames and archives.
---

# JSON Task Checklist

## Overview

Use this skill to manage multi-step work with a separate JSON checklist. The checklist is the authoritative progress record for resumable work.

Use concise task objects with stable IDs, explicit allowed/protected fields, and verification steps. Do not use the checklist as a substitute for validation; update `check` only after the task is actually complete and verified.

## When To Create A Checklist

Create a checklist before editing when the task has multiple ordered steps, many target records, protected fields, validation requirements, or a meaningful chance of being paused and resumed.

Do not create a checklist for a tiny one-shot edit unless the user asks for it.

## Recommended Files

For ordinary project work, store checklist JSON files under `docs/`.

Use one JSON file containing task objects. A separate Markdown specification is optional and should be created only when the transformation rules or rationale are too detailed for the checklist itself.

Recommended checklist filename format:

```text
[NN] [DD_of_TT] task-checklist-task-name.json
```

Where:

- `NN` is the checklist sequence number, padded to two digits.
- `DD` is the completed task count, padded to two digits.
- `TT` is the total task count, padded to two digits.
- Use ASCII `_of_` instead of `/`, because `/` is unsafe in filenames.
- Avoid visually similar Unicode separators such as full-width slash characters.
- Prefer English, ASCII-focused task names in filenames.

Examples:

```text
docs/[04] [00_of_11] task-checklist-json-error-filter-ux.json
docs/archive/[01] [07_of_07] task-checklist-html-viewer.json
```

## Checklist File Management

### Active And Archived Checklists

- Keep unfinished active checklist files directly under `docs/`.
- Move fully completed checklist files to `docs/archive/`.
- Treat files under `docs/archive/` as historical records unless the user explicitly asks to revisit archived work.
- Prefer keeping only current unfinished checklist files in `docs/` so future runs can identify active work quickly.

### Creating Or Updating Checklist Files

Before creating a new checklist:

1. Inspect existing checklist files in `docs/` and `docs/archive/`.
2. Parse each checklist and calculate completed and total task counts from `tasks[*].check`.
3. If an unfinished checklist overlaps with the new requested work, merge the unfinished work into one active checklist.
4. If a checklist is fully complete, move it to `docs/archive/`.
5. If a checklist is superseded by a merged checklist, remove the superseded checklist only after verifying the new checklist contains the needed unfinished work.
6. Record merged or removed source checklists in `source_checklists` or a short note.
7. Assign the new active checklist the next sequence number after the highest parsed `NN` found across both `docs/` and `docs/archive/`. Do not restart at `[01]` just because there are no active checklists in `docs/`.
8. Save it under `docs/` using the filename format above.
9. Before saving, verify that the new filename's `NN` is greater than every parsed checklist sequence number in both `docs/` and `docs/archive/`. If a filename cannot be parsed for `NN`, ignore it for numbering and mention it briefly.
10. Parse the saved JSON and verify the filename count matches the actual task state.

After marking task progress:

1. Recalculate completed and total task counts from the JSON content.
2. Rename the file so `[DD_of_TT]` matches the actual task state.
3. If all tasks are complete, move the checklist to `docs/archive/`.
4. Re-parse the renamed JSON file to verify it is still valid.

## Checklist Schema

Use this shape by default:

```json
{
  "target_file": "",
  "status_rule": "After completing a task, set its check field to true. In future runs, only tasks with check false are eligible for work.",
  "scope": "",
  "assumptions": [],
  "source_checklists": [],
  "tasks": [
    {
      "id": "01_short_task_name",
      "order": 1,
      "title": "",
      "check": false,
      "targets": "",
      "allowed_fields": [],
      "protected_fields": [],
      "summary": "",
      "verify": []
    }
  ]
}
```

Use `q_numbers` instead of `targets` when working with numbered question banks. Use whichever field is clearer, but keep the checklist consistent within one project.

Keep `check` boolean by default:

- `false`: not complete; eligible for future work.
- `true`: complete; skip unless the user explicitly asks to redo it.

For decision tasks, include a short `result` field if needed, but still use `check` as the completion flag.

## Workflow

1. Read the user's request and identify whether a checklist is warranted.
2. If a checklist exists, read it before making changes.
3. Work only on tasks where `check` is `false`, unless the user explicitly asks to revisit completed tasks.
4. If no checklist exists and one is warranted, create one with ordered task objects before editing.
5. Respect each task's `allowed_fields` and `protected_fields`.
6. Validate the task using its `verify` list.
7. Set `check` to `true` only after the task is actually complete and validated.
8. Recalculate counts and update the checklist filename.
9. Re-read or parse the checklist after saving to confirm the completion state.

## Task Design Rules

Keep task objects large enough to be manageable and small enough to verify. Prefer 5-10 task objects for a substantial edit instead of one huge task or hundreds of tiny tasks.

Each task should answer:

- What will be changed?
- Which records, files, pages, or sections are in scope?
- Which fields or files may be edited?
- Which fields or files must not change?
- What must be checked before marking complete?

Use stable IDs with numeric prefixes:

```json
"id": "03_rewrite_distance_conditions"
```

Do not renumber completed tasks unless the user asks to restructure the checklist.

## Validation Rules

Before setting `check` to `true`, run the most relevant checks for the artifact:

- Parse structured files such as JSON, CSV, YAML, or XML.
- Compare protected fields before and after when possible.
- Confirm the expected target count.
- Inspect representative examples.
- Check that generated references, image links, IDs, or filenames still match.
- Confirm output encoding when encoding matters.
- Confirm the checklist filename count matches the actual `check` values.

If validation fails or is incomplete, leave `check` as `false` and record the issue in the response or an optional `note` field.

## Safety Rules

Do not mark a task complete because most of it is done. Partial work remains `check: false`.

Do not edit tasks with `check: true` unless explicitly asked.

Do not silently expand scope beyond a task's target range. Add or update a task first when the scope changes.

Do not use the checklist as a substitute for validation. The checklist records progress after validation; it does not prove correctness by itself.

Do not delete or archive an unfinished checklist unless its unfinished work has been merged into another active checklist and the merge has been verified.

## Minimal Example

```json
{
  "target_file": "C:\\Temp\\example.json",
  "status_rule": "After completing a task, set its check field to true. In future runs, only tasks with check false are eligible for work.",
  "scope": "Normalize selected geometry notation fields without changing answers, images, or metadata.",
  "tasks": [
    {
      "id": "01_format_geometry_terms",
      "order": 1,
      "title": "Normalize geometry notation",
      "check": false,
      "q_numbers": "21-80",
      "allowed_fields": [
        "question.stem",
        "choices",
        "explanation"
      ],
      "protected_fields": [
        "answer",
        "images",
        "image_edit_notes"
      ],
      "summary": "Normalize notation in the selected text fields only.",
      "verify": [
        "Parse JSON successfully.",
        "Confirm protected fields are unchanged.",
        "Inspect representative changed items."
      ]
    }
  ]
}
```