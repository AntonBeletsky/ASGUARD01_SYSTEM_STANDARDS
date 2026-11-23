# CHANGELOG

What this edition of Operational Platform changes compared with the two
editions it was made from, and where each of its files came from.

## 1. Edition

- Label: `operational-platform-2e`
- Built: 2026-11-22
- Made from two archives (SHA-256, first 16 characters):
  - `operational-platform-2d.zip`, `bf2fea20b2fd16ce` -- "2d" below
  - `operational-platform-2d-alter.zip`, `effd6b147bf3cf9d` -- "2d-alter"
    below

## 2. What this edition is

This edition is the sum of the two sets. Nothing is left out except exact
duplicates, files that can be rebuilt from other files, statements that
the new behaviour made false, and one behaviour of 2d that 2d-alter gave
up on purpose (section 7). The tool, with its code and reference
documents, is that of 2d-alter; the long guide,
`how-work-operational-platform.md`, is that of 2d. Every file that exists
in only one of the two sets is here, and one file is new: this one.

The set has 12 files; the skill archive inside it holds 12 more. In all
there are 24 files (12 + 12). The tool has 39 commands: the 38 of 2d plus
one new command, `release-lock`.

## 3. Changes in behaviour

Compared with 2d, the tool behaves differently in nine situations. All nine
were confirmed by running both editions. Three of the changes can affect
scripts written for 2d (last column): change 3, changes 1 and 2 together,
and change 9. The others fix defects nobody could rely on, or add what was
missing.

| No. | Situation | 2d | This edition | Scripts |
|---|---|---|---|---|
| 1 | `undo-descriptor`, then `apply-next` | answers `recovered` and sets the status `applied`, although the file was not changed | answers `done`; the status stays `undone` | may be affected |
| 2 | `undo-descriptor`, then `validate-plan` and `validate-post` | `validate-plan` fails ("was deleted earlier and is no longer addressable"), and so does `validate-post` | both pass | may be affected |
| 3 | a command with a batch id that does not exist, such as `status batch_9999` | exit code 0, an empty result, and an empty batch directory is created | exit code 2, "no such batch"; nothing is created | may be affected |
| 4 | `new-batch` after `import-batch` (`batch_0001` and an imported `batch_0003` exist) | gives out `batch_0003` and overwrites the imported batch, leaving 0 descriptors | numbers from the highest existing batch number plus one: gives out `batch_0004`; the imported batch is intact | no |
| 5 | an `import-batch` that is refused because the batch already exists | leaves a `_import_tmp` directory behind | leaves no temporary directory | no |
| 6 | `import-batch` of an archive with a member `../../pwned.txt` | exit code 0; the file is written to the project root, outside the state directory | exit code 2, "unsafe member"; nothing is written | no |
| 7 | a project that has only the old `.llm-assembler/` state directory | its batches are not found, and an empty `.operational-platform/` is created beside it | its batches are found and used as they are; no new directory is created | no |
| 8 | a batch abandoned while it holds its lock | no command releases the lock; a second batch fails `validate-plan` | `release-lock` releases it; the second batch passes | no |
| 9 | a project-level category (`add-category --project`) | needs a batch id, else exit code 2; another batch then fails `validate-plan` | needs no batch id; other batches pass; a project constraint (`add-constraint --project`) still binds every batch | may be affected |

## 4. New command

`release-lock <batch_id>` releases the lock that a batch has held since its
`validate-plan`. The lock stays until `validate-post` finishes the batch. If
a batch is abandoned, it stays on purpose, so that two batches cannot
collide unnoticed; `release-lock` clears it deliberately.

It prints `{"batch_id": ..., "released": true}`, or `false` if no lock was
held. With `true` it adds a `warning`: the plan of the batch is no longer
protected from overlapping batches, so run `validate-plan` again before
applying anything more from it. The exit code is 0; for a batch id that
does not exist it is 2 ("no such batch"). It writes only
`active_locks.json`, and only if there was a lock.

## 5. Findings

The guide numbers 31 findings, V1 to V31: behaviour that differs from the
documentation, or that the documentation never mentions. In this edition:

- 4 are closed: V1, V12, V13 and V14. V14 is closed as to its obligation: a
  project-level category no longer obliges every batch to close or use it
  (change 9). A category still cannot be removed.
- 1 is softened: V21. `release-lock` clears an abandoned lock (change 8). A
  batch that was aborted still cannot be closed.
- 26 are open: V2 to V11, V15 to V20 and V22 to V31. No change here touches
  them. Three (V3, V19 and V31) were reproduced again on the code of this
  edition; the other 23 were not run again.

What the closed ones were:

- V1: after `undo-descriptor`, `apply-next` answered `recovered` and marked
  the descriptor `applied`, but the file had not changed (change 1).
- V12: undoing a `replace_range` or a `delete_range` made the batch
  impossible to plan again (change 2).
- V13: batches were numbered by counting, an unknown batch id created an
  empty batch directory, and a refused import left debris (changes 3, 4
  and 5).
- V14: see above (change 9).

The guide describes every finding, with a reproduction, its impact and a
workaround, in its section 56. Its section "What differs in this edition"
gives the status of every finding for this edition.

## 6. Where each file came from

Origin: `2d-alter` or `2d` (taken as it is, unless the note says otherwise),
`both` (identical in the two editions), `rebuilt` (made from other files of
this set) or `new`.

| File | Origin | Note |
|---|---|---|
| `README.md` | 2d-alter, edited | First paragraph from 2d (same words, cleaner line breaks); two rows added to the table |
| `operational-platform-task-execution-methodology-full-in-one-file-md.md` | 2d-alter, edited | First paragraph from 2d (same words, cleaner line breaks) |
| `operational-platform-task-execution-methodology.md` | 2d | Same words as the 2d-alter file; only the line breaks differ |
| `operational-platform.md` | rebuilt | Byte-for-byte copy of `SKILL.md` |
| `operational-platform.skill` | 2d-alter | The archive as it is |
| `how-work-operational-platform.md` | 2d | An edition note and a new section added (see section 8) |
| `ai-task-execution-methodology-annotated.md` | 2d-alter | Only in 2d-alter; in Russian |
| `anl-skill-build.md` | 2d-alter | Only in 2d-alter; in Russian |
| `operational-platform-mod.json` | 2d-alter | Only in 2d-alter |
| `operational-platform-tests.py` | 2d-alter | Only in 2d-alter: the regression tests |
| `CHANGELOG.md` | new | This file |
| `MANIFEST.sha256` | rebuilt | Checksums of the other 11 files |

Inside `operational-platform.skill`, under `operational-platform/`:

| File | Origin | Note |
|---|---|---|
| `SKILL.md` | 2d-alter | |
| `references/cli-reference.md` | 2d-alter | |
| `references/file-formats.md` | 2d-alter | |
| `references/limitations.md` | 2d-alter | |
| `references/methodology-mapping.md` | both | |
| `scripts/cli.py` | 2d-alter | |
| `scripts/domino.py` | both | |
| `scripts/engine.py` | 2d-alter | |
| `scripts/inventory.py` | both | |
| `scripts/registry.py` | both | |
| `scripts/storage.py` | 2d-alter | |
| `scripts/validator.py` | 2d-alter | |

## 7. What was not carried over, and why

Nothing is dropped silently. What does not appear here in its original
form falls into these groups.

- Replaced by the other edition's text. Where the editions differ and the
  behaviour changed, the text of 2d-alter is used instead of the text of
  2d: the skill archive, four code modules (`cli.py`, `engine.py`,
  `storage.py`, `validator.py`), four documents in the skill (`SKILL.md`,
  `cli-reference.md`, `file-formats.md`, `limitations.md`), and the parts
  of `README.md` and of the full-in-one methodology file that describe
  the names, the files, the state directory and the new behaviour. The
  other way round, the text of 2d is used for the first paragraph of
  `README.md` and of the full-in-one file and for the standalone
  methodology file: the words are the same, only the line breaks differ.
- One behaviour is gone. A category declared with `add-category --project`
  used to oblige every batch to close or use it (change 9). A project
  constraint (`add-constraint --project`) still binds every batch.
  Nothing else of 2d's behaviour was lost.
- Rebuilt instead of copied. `operational-platform.md` is a copy of
  `SKILL.md` made from this set's skill archive. `MANIFEST.sha256` is new:
  this set has 12 files instead of 10, and the manifest lists 11 of them.
- Statements of the guide that the new tool made false. They are rewritten,
  not deleted, in stages (section 8); until a stage is done, the edition
  note at the top of the guide and its section "What differs in this
  edition" say what not to trust. The guide's account of the 2d archive
  (five files, no test suite) stays as history.
- Duplicates. Four files are identical in both editions and are included
  once: `references/methodology-mapping.md`, `scripts/domino.py`,
  `scripts/inventory.py` and `scripts/registry.py`.

## 8. What was not done

- The 26 open findings (section 5) were not touched. The code was not
  changed beyond the nine changes of section 3.
- The guide `how-work-operational-platform.md` was updated only as far as
  an edition note at its top and a new section, "What differs in this
  edition", before its contents. The rest of the guide (its narrative, the
  recorded command outputs, the programs, the generated parts, the figures
  and the quotations of code) still describes 2d.
- Three optional changes were not made:
  - a switch that makes a project-level category binding again, as a choice;
  - passing `filter` to `tarfile.extractall` in `import-batch`, which would
    silence the DeprecationWarning that Python 3.13 prints (measured on
    3.13.18; not on 3.12.3 or 3.11.18), and a correct label for the
    `applied` field in the answer of `resume`, which counts `undone` too;
  - one line in `references/file-formats.md` saying that projects with an
    old `.llm-assembler/` state directory keep working.

## 9. How to check the set

In the folder that holds the set:

- `sha256sum -c MANIFEST.sha256` prints `OK` for each of the 11 other
  files.
- `python3 operational-platform-tests.py` unpacks `operational-platform.skill`
  (it must be beside the script) and drives the tool in throwaway projects.
  With Node.js installed it runs 100 checks and ends with
  `TOTAL: 100 passed, 0 failed`. Two of the checks need Node.js; without it
  they are not run, and the last line is `TOTAL: 98 passed, 0 failed`.

## 10. Moving from the earlier sets

Projects started with 2d are read without conversion: the state files have
the same format in both editions, and nothing in your projects is rewritten.

Three changes can affect scripts written for 2d:

- A command with a batch id that does not exist exits with code 2 ("no such
  batch") and creates nothing. Before, `status batch_9999` exited with 0
  and left an empty batch directory.
- `undone` is final. `apply-next` after `undo-descriptor` answers `done` and
  changes nothing; before, it marked the descriptor `applied` although the
  file had not changed, and the documentation called that a redo. To repeat
  an edit, add a new descriptor in a new batch.
- A project-level category is a shared vocabulary, not an obligation: it no
  longer obliges every batch to close or use it, and a batch takes it up
  with `set-category-scope`. A project constraint (`add-constraint
  --project`) still binds every batch.

Before you replace the installed tool, run your own scripts written for 2d
on a copy of a project, with this edition's skill unpacked in a separate
place. The three expectations that stop holding are code 0 from `status
batch_9999`, a "redo" through `apply-next` after `undo-descriptor`, and a
shared binding gate from a project category.

Damage that is already there. A descriptor that 2d marked `applied` after
an undo (change 1) stays marked, although the file did not change. This
edition does not detect or repair that. Repeat the edit with a new
descriptor in a new batch; `show-file` prints the current line ids.

Empty batch directories that 2d created for an unknown id do no harm, but
they shift the numbering of batches, which continues from the highest
number. You can delete an empty `.operational-platform/batches/batch_NNNN`
yourself; nothing needs it.

To replace the installed skill, install the `operational-platform.skill` of
this set in place of the one with the same name, `operational-platform`,
with the means of the product the skill is installed in. Do not edit the
installed files by hand. Before you do, keep the `operational-platform.skill`
of 2d, in the archive `operational-platform-2d.zip`, so that you can go back.

To go back, install the saved 2d skill the same way. Projects are not
changed by that; the state format is the same. Look first at the projects
you continued with this edition:

- A batch whose `status` shows `undone` in `counts` cannot be continued
  with 2d: `apply-next` would answer `recovered` and mark the descriptor
  `applied` although the file did not change, and `validate-plan` and
  `validate-post` would refuse. Close such batches with this edition
  first, or after going back repeat the edit with a new descriptor in a new
  batch.
- A project whose state is in `.llm-assembler/` is not opened by 2d: it
  creates an empty state directory beside it. If that happens, delete the
  empty `.operational-platform/` and continue the work after returning to
  this edition.

Not measured, and not covered by anything above: two sessions working on
one project at the same time, locks left behind by 2d, checkpoints and
domino queues crossing between the editions, other versions of Python, and
Windows.
