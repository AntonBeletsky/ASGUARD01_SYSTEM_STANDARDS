---
name: ai-task-execution-methodology
description: >-
  Use this skill for any large-scale, multi-file, spec-governed change: refactoring
  code against a naming or style guide, auditing a codebase for quality or security
  issues, migrating to a new API or library, or a bulk rename/rebrand across many
  files -- and equally for non-code work like documentation passes, config
  migrations, or translation sweeps that must stay consistent across files. Enforces
  a strict Analysis → Plan → Execution sequence so nothing gets fixed ad hoc:
  build a full violation taxonomy, a JSON task map with severity and domino
  dependency tracking, a grouped execution checklist, and a final validation report
  with before/after metrics. Trigger this whenever the user wants to change many
  files consistently, mentions a spec, guide, or standard the result must conform
  to, wants a plan before edits start, or says not to start fixing until everything
  is mapped out -- even if they never say "methodology" or name this skill.
---

# AI Task Execution Methodology

A systematic approach to executing large, multi-file, spec-governed tasks: refactors, audits, migrations, renames, and their non-code equivalents (bulk doc edits, config migrations, translation passes).

## Philosophy

Any non-trivial task has three stages that must never be mixed:

```
ANALYSIS → PLAN → EXECUTION
```

Mixing stages is the primary cause of errors. Left unchecked, models tend to "do" things immediately rather than first understanding the full scope of the work — this leads to omissions, cascading (domino) errors, and rework. Hold the line between stages even when a fix looks obvious mid-analysis: note it in the map and keep scanning, don't stop to fix it.

## Which template fits this task?

Four ready-made variants live in `references/templates.md`: **Refactoring Against a Guide**, **Codebase Audit**, **API Migration**, and **Large-Scale Rename**. All four are the same Phase 0–5 skeleton below with different emphasis — skim the matching one before Phase 1 if the task fits. The skeleton itself is domain-general: it applies just as well to a documentation pass or a config migration as it does to code (see the non-code variants at the end of that file too).

One example thread runs through this file for concreteness: a CSS/HTML/JS "messages" widget being brought into line with a component-naming guide. Treat it as one illustration, not the boundary of what this skill is for.

## Phase 0 — Context Loading

Before any work begins, load and explicitly confirm all context:

- **Specification / guide** — the rules the result must conform to
- **Materials** — the files, code, data, or content to be processed
- **Constraints** — what must not be touched, what is critical, priorities

**Rule:** nothing gets fixed at this stage. Only read and confirm that loading is complete.

```
User: load the guide, do nothing yet
AI:   [reads] → "Guide loaded (12 rules, sections 1-9) — confirmed"

User: load the files, these are the working materials
AI:   [reads all files] → table of files with line counts and purpose
```

**Why it matters:** if context is loaded incompletely or misunderstood, every downstream analysis inherits that error.

## Phase 1 — Analysis

Systematic examination of all materials **against** the specification.

### 1.1 Build the violation taxonomy first

Before touching a single file, build an exhaustive list of problem types (a taxonomy), each with a short code. Skipping this guarantees an incomplete analysis — there's nothing yet to check files against.

```
Example taxonomy, CSS/HTML/JS naming refactor:
- CSS_PREFIX   — abbreviations in class names
- ID_JS_HOOK   — id used as a JS lookup hook instead of a data-attribute
- JS_VAR       — abbreviations in variable names

Example taxonomy, documentation consistency pass (non-code):
- TERM_INCONSISTENT — product name used inconsistently across pages
- DEAD_LINK         — link target no longer exists
- STALE_SCREENSHOT  — screenshot doesn't match the current UI
```

See `references/templates.md` for fuller worked taxonomies per task type.

### 1.2 Analyze each file against each category

Sequential pass: file × category, no skipping ahead. Ask layered questions while analyzing:
1. What does this file violate, category by category?
2. Which parts are dead/stale versus still live?
3. Where are the domino dependencies?

### 1.3 Domino analysis

For every violation, ask: what else breaks if only this one spot gets fixed?

```
Violation: CSS custom property --msg-bubble-radius → --messages-bubble-radius

Domino:
├── CSS lines 165–166: var(--msg-bubble-radius) in child rules
├── JS line 978: getPropertyValue('--msg-bubble-radius')
└── (no HTML — the token isn't used in any attribute)
```

**Rule:** the domino list must be exhaustive. An incomplete domino means broken output after the fix — this is the single most common way these tasks go wrong.

## Phase 2 — Task Map

Turn the analysis into a machine-readable JSON map, not a prose list. Full structure, field table, and the ten things to pin down before building one live in `references/task-map-schema.md`; the formal schema is `assets/task_map.schema.json`. Read both before building your first map on a new task.

Minimum shape (see the reference for a complete worked example):

```json
{
  "meta": { "total_issues": 0, "guide_version": "..." },
  "files": [
    { "file": "...", "issues": [
      { "id": "widget-001", "category": "CSS_PREFIX", "severity": "HIGH",
        "change_type": "RENAME",
        "location": { "lines": {"start": 69, "end": 82}, "context": "...", "scope": "CSS:tokens" },
        "current": "...", "expected": "...", "description": "...", "rule_ref": "...",
        "dependencies": [ { "issue_id": "widget-002", "file": "...", "description": "..." } ],
        "status": "pending" }
    ]}
  ]
}
```

Two rules matter most: **dependencies reference `issue_id`, never free text** (a reference can be checked automatically; a sentence can't), and **`severity` and `location.lines` are never optional** — they're what makes Phase 3's ordering and Phase 5's verification possible at all. Run `scripts/validate_task_map.py` against the finished map before moving to Phase 3.

## Phase 3 — Execution Plan

Turn the task map into a grouped, ordered checklist.

**Grouping rules:**
- One file = one group
- One violation/issue type = one subgroup
- One specific issue = one checklist item with a status
- A domino is executed together with its parent issue, never as a separate item

**Execution priority:** CRITICAL first (architectural violations, broken behavior), then HIGH (naming/consistency risk), then MEDIUM (dead code, noise), then LOW (style). Within a severity level, resolve the issue with the most domino dependencies first — it has the most ways to go wrong.

## Phase 4 — Execution

Five principles. All of them exist to keep partial failures contained and cheap to diagnose.

**1. One file at a time.** Open a file, resolve every one of its issues, validate it, only then move to the next. Don't leave files half-migrated.

**2. A domino is executed immediately with its parent**, in the same pass — never "parent now, domino later."

**3. Complex files get multiple passes**, layered by kind — e.g. `CSS → HTML → JS → ids`. Doing everything in one pass invites regex/string replacements to collide with each other; layering isolates that risk.

**4. Order replacements longest-to-shortest within a pass**, or a short pattern silently eats the substring of a longer one before its turn:

```python
# Wrong: '.msg-msg' matches inside '.msg-msg--sent' and corrupts it first
replacements = ['.msg-msg', '.msg-msg--sent', '.msg-msg--recv']

# Right: most specific first, most general last
replacements = [
    ('.msg-msg--sent', '.messages-bubble--sent'),
    ('.msg-msg--recv', '.messages-bubble--received'),
    ('.msg-msg', '.messages-bubble'),
]
```

`scripts/safe_replace.py` does this sorting automatically — use it instead of hand-ordering anything beyond a couple of pairs.

**5. Validate after each file, not at the end.** An error in file A must never carry uncertainty into file B.

## Phase 5 — Validation

Three levels, run in order.

**1. Automated — pattern search.** Grep for every pattern from the taxonomy, excluding comments (they don't affect behavior but do pollute results). `scripts/find_residual_patterns.py` implements this.

**2. Semantic — check remaining matches for legitimate exceptions.** Not every match is a violation:

```
document.querySelector('.widget-container')  ← LEGAL (bootstrap by container class)
document.querySelector('#some-id')            ← VIOLATION (id used as a JS hook)

id="aria-title-for-modal"                     ← LEGAL (ARIA reference)
id="my-btn" + getElementById('my-btn')        ← VIOLATION (JS hook)
```

**3. Final report**, one row per file:

```
FILE                    STATUS    CRITICAL  HIGH  MEDIUM
messages.html           CLEAN     0         0     0
my-reviews.html         CLEAN     0         0     0
mywallet.html           CLEAN     0         0     0   (2 legal exceptions)
```

## Working with large files (>500 lines)

Read the whole file before editing anything — don't start at line 1 and work down blind; get the full picture first. Batch replacements into a single dictionary pass rather than one `.replace()` at a time (`scripts/safe_replace.py` does this). Split work into logical passes (e.g. CSS → HTML → JS), not arbitrary line chunks, and confirm each pass is clean — the relevant grep returns 0 — before starting the next one.

## Before you start

Run through `references/checklist.md`. The two questions worth asking out loud even in a hurry: *have I read the entire spec, not just the beginning?* and *does every dependency reference a real `issue_id`?* Both are cheap to check and expensive to get wrong later.

## Watch out for

Two anti-patterns cause most of the damage (all six, with bad/good pairs, are in `references/anti-patterns.md`):

- **Analyzing and fixing simultaneously.** Fixing a violation the moment you spot it feels efficient, but it destroys the overall picture — you lose track of how much work is still ahead and can no longer prioritize by severity. Finish the full map first, then execute it.
- **Validating only at the end.** An error introduced in file 2 can stay invisible until file 7 breaks in a confusing, seemingly unrelated way. Validate every file right after touching it.

## Output format

A finished run produces, in this order: the task map (JSON, matching `assets/task_map.schema.json`), the grouped execution checklist (Phase 3), the file-by-file status table (Phase 5's final report), and a before/after metrics summary — files touched, lines touched, issues by severity, files now at zero violations. Don't skip the metrics summary even for small tasks; it's what turns "I think I got everything" into something the user can actually check.
