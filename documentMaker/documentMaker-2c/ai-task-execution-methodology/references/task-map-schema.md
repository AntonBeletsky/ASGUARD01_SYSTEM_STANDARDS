# Task Map Schema

Full reference for Phase 2 of the main workflow (`../SKILL.md`). Read this when you're about to build or validate a task map.

## Map structure (worked example)

```json
{
  "meta": {
    "total_issues": 84,
    "guide_version": "component-naming-guide-v6"
  },
  "files": [
    {
      "file": "widget.html",
      "issues": [
        {
          "id": "widget-001",
          "category": "CSS_PREFIX",
          "severity": "HIGH",
          "change_type": "RENAME",
          "location": {
            "lines": { "start": 69, "end": 82 },
            "context": "--msg-bubble-radius: 0.75rem;",
            "scope": "CSS:tokens"
          },
          "current": "--msg-bubble-radius",
          "expected": "--messages-bubble-radius",
          "description": "Abbreviation 'msg' instead of 'messages'. Sec 7.1",
          "rule_ref": "Sec 7.1",
          "dependencies": [
            {
              "issue_id": "widget-002",
              "file": "widget.html",
              "description": "CSS line 165: var(--msg-bubble-radius) — token consumer"
            }
          ],
          "status": "pending"
        }
      ]
    }
  ]
}
```

The formal JSON Schema for this shape lives at `../assets/task_map.schema.json`. Run `../scripts/validate_task_map.py <file>` against any map you produce before moving to Phase 3 — it checks exactly the rules below programmatically.

## Required fields

| Field | Purpose |
|---|---|
| `id` | Unique identifier, referenced by other issues' `dependencies` |
| `severity` | `CRITICAL` / `HIGH` / `MEDIUM` / `LOW` — determines execution order |
| `location.lines` | Exact line numbers. Without these, finding and re-verifying the spot is impossible. |
| `location.context` | Verbatim code/text fragment, ≤120 characters — lets you identify the spot without reopening the file |
| `current` / `expected` | What exists now, kept separate from what it should become — don't collapse this into one free-text `description` |
| `dependencies` | The domino list, referencing `issue_id`, never plain text |
| `status` | `pending` / `in-progress` / `done` |

## Severity scale

```
CRITICAL — broken behavior or a violated architectural invariant
           Example: JS looks up an element by id instead of a data-attribute
           (this illustration calls that invariant "Law Zero" — name it
           whatever your own spec calls its non-negotiable rules)

HIGH     — naming/consistency violates the standard; scalability or
           collision risk
           Example: abbreviations in CSS classes, tokens, ids

MEDIUM   — noise that doesn't affect functionality but pollutes the output
           Example: dead ids that are unused anywhere

LOW      — stylistic deviation
```

## Change types

```
RENAME  — rename while preserving function
DELETE  — remove entirely
REPLACE — substitute one construct for another
ADD     — add something that's missing
MOVE    — relocate to a different place
```

## Requirements for the spec that asks you to build a map

When *you* are the one being asked to produce a task map — rather than just consuming one someone else wrote — push back on a vague request until these ten things are pinned down:

1. **Files in scope** — the exact list of files to analyze
2. **Specification** — the document/guide to analyze against
3. **Violation categories** — exhaustive list with codes (without this, the analysis will be incomplete)
4. **Severity scale** — what counts as CRITICAL, HIGH, MEDIUM, LOW
5. **Change types** — RENAME, DELETE, REPLACE, ADD, MOVE
6. **JSON schema** — exact structure of the output, with field types
7. **Issue id rules** — format and numbering convention
8. **Dependency rules** — how to reference, what must be included
9. **Context field limits** — maximum length, what to include
10. **Explicit out-of-scope** — what the map does *not* cover

## Naive spec vs. improved spec

| Naive spec problem | Fix |
|---|---|
| No JSON schema | Specify each field's type, give a worked example |
| No unique IDs | Fixed format, e.g. `{scope}-{N:03d}`, numbered by severity |
| No current/expected separation | Two fields, not one free-text `description` |
| Domino is just prose | Domino entries carry `issue_id` — a reference that can be checked |
| No map validation | Every `issue_id` in `dependencies` must resolve to a real issue in the map |
| No context field | Exact fragment, capped at 120 characters |
| No severity | Execution order becomes unknowable |
| No change_type | RENAME and DELETE are different operations with different risk |

## Schema version 2 (additive)

A map opts in with `meta.schema_version: 2`.  Every v1 map stays valid (a missing
`schema_version` means 1) and fields the validator does not know are ignored.  The
rules below are enforced by `scripts/validate_task_map.py` only for v2 maps.

| Field | Where | Meaning |
|-------|-------|---------|
| `schema_version`, `methodology_version` | `meta` | Format version; version of the methodology that produced the map (not your `guide_version`). |
| `source[{file, sha256}]` | `meta` | Fingerprints of the files the line numbers refer to.  A mismatch means the anchors are stale. |
| `milestones{id: {goal, entry, exit, order[]}}` | `meta` | Passes, in key order.  Every issue is in exactly one `order`; `requires` never points to a later one. |
| `decisions[]`, `invariants[]`, `out_of_scope[]` | `meta` | Open questions with a recommendation; behaviour that must not change; what is deliberately not done. |
| `effort` (S/M/L), `confidence` (confirmed/likely/possible), `acceptance` | issue | Relative size, how sure you are, a checkable "done" statement. |
| `evidence[{id, type, ref, verified}]`, `unverified` | issue | What supports the finding (`repro`, `code-read`, `external`, `user-material`).  CRITICAL and HIGH issues need evidence or an explicit `"unverified": true`. |
| `requires[]`, `coupled_with[]` | issue | Hard prerequisites (acyclic); issues reviewed together but executed as their own items. |
| `dependencies[]` | issue | Unchanged: domino sites executed with the parent issue. |
| `blocked_by`, `milestone`, `target{kind, path}` | issue | What is being waited for; the milestone (must agree with `meta.milestones`); `kind: new` when the change creates a file. |
| `context_line` | `location` | The line `context` was found on when the map was built; makes re-anchoring exact. |
| `status` | issue | Adds `blocked`, `skipped`, `wontfix` to `pending`, `in-progress`, `done`. |

Three different relations, three different fields: a **domino** (`dependencies`) is a
place that must change in the same pass; a **coupled** issue (`coupled_with`) is its own
item that you review together; a **prerequisite** (`requires`) must be done first.

Tools that keep a map honest:

- `taskmap_build.py` builds the map from a compact sheet, copying every `context` from the
  real file and recording `source` hashes, so contexts and totals cannot be mistyped.
- `validate_task_map.py <map> --root DIR` also checks, against the files, that each
  `context` appears inside its line range and that the hashes still match.
- `taskmap_reanchor.py <map> --root DIR [--write]` re-locates the anchors after edits.
- `taskmap_plan.py <map>` orders the work, prints the checklist / status table / stop
  package, and updates statuses (`--set ID=STATUS`).
