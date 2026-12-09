# Checklist

## Before you start

```
[ ] Have I loaded and read the ENTIRE specification — not just the beginning?
[ ] Have I loaded ALL files mentioned in the task?
[ ] Have I compiled an exhaustive taxonomy of violation/issue types?
[ ] For each violation, have I found ALL domino dependencies?
[ ] Does the map contain exact line numbers — not "around here" or "in function X"?
[ ] Does every issue_id referenced in dependencies actually exist in the map?
[ ] Is the execution order determined by severity?
[ ] Does each file have a plan of sequential passes?
[ ] Is validation planned after each file, not just at the end?
[ ] Do I know what counts as a LEGAL exception for each pattern?
```

If any box is unchecked, go back rather than starting Phase 4 — every one of these is cheaper to fix in the plan than after execution has already started.

## After you finish: quality check

Ask directly:

```
1. Does the number of issues in the map equal the number of closed issues?
2. Does a fresh scan for every violation pattern now return 0 matches (excluding comments)?
3. Does every naming/format/content rule from the spec actually hold, file by file?
4. Are there no remaining instances of the original pattern outside the legal
   exceptions identified in Phase 5's semantic check?
5. Has the underlying behavior or meaning stayed the same — only the surface
   (naming, structure, wording) changed?
```

## Numerical indicators

Record before and after:
- Number of files touched
- Total line (or word) count touched
- Number of issues by severity
- Number of files/pages now at zero violations

This is what turns "I think I got everything" into a number the user can actually check.
