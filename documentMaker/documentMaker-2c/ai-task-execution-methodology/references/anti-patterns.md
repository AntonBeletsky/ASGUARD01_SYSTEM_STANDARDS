# Anti-Patterns

Six recurring ways this kind of task goes wrong. The two most damaging are called out directly in `../SKILL.md`; all six are here for reference.

## Analyzing and fixing simultaneously

```
Bad:  "Found a violation — fixed it immediately — found the next one..."
Good: Full analysis → full map → execute the map
```

Fixing as you go feels efficient in the moment, but it destroys the overall picture: you no longer know how many violations remain ahead, so you can't prioritize by severity or estimate how much work is left.

## Descriptive dominos instead of reference-based

```
Bad:  "dependencies": [{"description": "update JS"}]
Good: "dependencies": [{"issue_id": "messages-012", "description": "..."}]
```

A descriptive-only domino can't be checked automatically. A reference-based one can — `../scripts/validate_task_map.py` confirms every referenced `issue_id` actually exists in the map.

## Replacements in the wrong order

```
Bad:  .msg-msg   → then .msg-msg--sent (no longer matches — it was already replaced)
Good: .msg-msg--sent first, then the more general .msg-msg
```

Always sort replacement pairs longest-to-shortest before applying them, or use `../scripts/safe_replace.py`, which does this automatically.

## Validation only at the end

```
Bad:  process 8 files → verify everything at once
Good: file → validate → next file
```

An error introduced in file 2 can stay hidden until file 7 fails in a confusing, seemingly unrelated way. Validating right after each file localizes the problem to the file that actually caused it.

## Ignoring comments during validation

```
Bad:  grep finds 3 remaining matches — treat it as 3 failures
Good: check whether all 3 are inside comments — if so, they're fine
```

Comments don't affect behavior. A validation pass that doesn't exclude them produces false alarms and trains you to stop trusting the validation step.

## Map without line numbers

```
Bad:  "location": {"scope": "JS:_bubble"}
Good: "location": {"lines": {"start": 712, "end": 725}, "context": "bbl.className = ['msg-msg..."}
```

Without line numbers, a location can't be found automatically or re-verified after the fix — someone (or some future run) has to search for it by hand every time.
