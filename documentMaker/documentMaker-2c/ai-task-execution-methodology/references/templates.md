# Templates for Common Task Types

Each template is the same Phase 0–5 skeleton from `../SKILL.md`, tuned for one recurring situation. Pick the closest match before starting Phase 1; if nothing fits well, use the default flow in `SKILL.md` as-is — these are starting points, not a closed list.

## Refactoring Against a Guide

```
Phase 0: load the guide + all files
Phase 1: analyze file × violation category
Phase 2: JSON map with dominos
Phase 3: interactive plan (group = file, subgroup = violation type)
Phase 4: execute CRITICAL → HIGH → MEDIUM, one file at a time
Phase 5: automated pattern validation + manual exception review
```

## Codebase Audit

```
Phase 0: load the quality standard + files
Phase 1: analyze by dimension (security, performance, accessibility, naming, ...)
Phase 2: map with severity AND an effort estimate per issue
Phase 3: plan grouped by dimension, not by file
Phase 4: quick wins first — HIGH severity + LOW effort
Phase 5: regression tests
```

Difference from the refactoring template: Phase 3 groups by *dimension* instead of *file*, and effort estimates feed prioritization alongside severity.

## API Migration

```
Phase 0: documentation for the old and new API + file list
Phase 1: find every usage of deprecated methods
Phase 2: replacement map, breaking changes marked CRITICAL
Phase 3: plan by file; breaking changes isolated into their own batch
Phase 4: execute, run tests after each file
Phase 5: grep for old-API patterns + smoke test
```

Difference: breaking changes get pulled into a dedicated batch in Phase 3 rather than interleaved with everything else — that batch is where regressions are most likely, so it gets isolated attention.

## Large-Scale Rename (brand / namespace)

```
Phase 0: old name(s) + new name(s) + file list
Phase 1: find ALL occurrences, including comments, docs, and tests
Phase 2: map split by file type and context
Phase 3: plan order — types/interfaces first, then implementation, then tests, then docs
Phase 4: replacements longest-to-shortest (scripts/safe_replace.py), validate after each file
Phase 5: final grep + build + tests
```

## Non-code variants

The skeleton isn't specific to source code. Two examples of how it maps onto other work:

**Documentation consistency pass** — Phase 1 categories become things like `TERM_INCONSISTENT` (product name used inconsistently) or `DEAD_LINK`; each "file" in Phase 4 is a doc page; Phase 5's automated check is a link-checker or terminology grep instead of a code grep.

**Config / schema migration** — Phase 1 categories become deprecated keys or old field names; the domino in Phase 1.3 is often "which other config files, or which code, reads this key"; Phase 5's smoke test is whatever confirms the config loads correctly in each environment.

When you build out a new template for a task type you do often, append it here rather than improvising the breakdown from scratch each time.
