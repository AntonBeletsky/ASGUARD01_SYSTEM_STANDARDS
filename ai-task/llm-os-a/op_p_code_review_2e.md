# Operational Platform — Comprehensive Code Review and Refactoring Specification

**Document ID:** OP-CR-001  
**Target artifact:** `operational-platform.skill` (archive contents reviewed)  
**Review type:** Static architecture and source-code review; implementation-oriented refactoring specification  
**Review date:** 2026-11-23  
**Review baseline:** The supplied archive as extracted, without modifying its source  
**Status:** Findings and proposed requirements; not an implementation or certification

---

## Document Control

### Purpose

This document provides (1) a source-grounded architectural and code review of the supplied Operational Platform package, (2) a prioritized defect and risk register, (3) conclusions about its present engineering maturity, and (4) a detailed technical specification for refactoring the platform into a safer, testable, recoverable execution engine.

The refactoring specification is intended to be actionable by an engineering team or an implementation-oriented LLM. It defines desired behavior, invariants, component boundaries, transaction semantics, recovery rules, validation requirements, migration expectations, and acceptance tests.

### Scope and evidence rules

The reviewed package contains:

- `SKILL.md`
- `references/cli-reference.md`
- `references/file-formats.md`
- `references/limitations.md`
- `references/methodology-mapping.md`
- `scripts/cli.py`
- `scripts/domino.py`
- `scripts/engine.py`
- `scripts/inventory.py`
- `scripts/registry.py`
- `scripts/storage.py`
- `scripts/validator.py`

The review distinguishes three kinds of statements:

1. **Observed:** directly supported by the supplied source code or documentation.
2. **Risk/inference:** a failure mode inferred from the observed control flow and persistence behavior; it should be reproduced with a regression test.
3. **Requirement/recommendation:** proposed target behavior, not a claim about the current implementation.

No test suite, dependency manifest, CI workflow, or packaging/build configuration was present in the archive. Python compilation was checked separately; that does not establish behavioral correctness. Unless explicitly stated, findings are static-review findings and have not been validated by fault injection or production telemetry.

### Executive status

| Area | Review conclusion |
|---|---|
| Core concept | Strong and worth preserving |
| Separation of model reasoning from deterministic execution | Strong architectural direction |
| Stable line identity | Useful, but dependent on registry/file synchronization |
| Descriptor and plan model | Useful foundation; conflict model is incomplete for destination semantics |
| Apply/recovery | Incomplete; crash windows differ by operation and include unsafe replay cases |
| Persistence/transactions | Atomic JSON replacement is not a multi-record or multi-file transaction |
| Undo | Per-operation best effort; not a transactionally recoverable rollback system |
| Validation | Useful gates, but several checks are heuristic or incomplete |
| Concurrency | Advisory project-state locks are not protected by an inter-process transaction/lock primitive |
| Security/path safety | Project-root containment and archive import hardening need explicit guarantees |
| Automated verification | Insufficient evidence; no tests were included in the package |

**Overall conclusion:** retain the architecture and replace the fragile mutation/persistence protocol with an explicit transactional execution model. Do not expand the feature set before the execution core, recovery model, and validation contract are made reliable.

---

# Part I — Architecture and Current-State Analysis

## 1. Product and architectural intent

Operational Platform is a deterministic execution layer for multi-step, file-oriented changes proposed by an LLM or human operator. The model is expected to analyze source material and formulate a plan; the platform is expected to validate, address, apply, journal, and verify the plan mechanically.

The central design principle is sound: an LLM should not be trusted to maintain mutable line offsets, reconstruct state after every edit, or remember which operations were already committed. Those responsibilities belong in deterministic software with explicit state and verifiable preconditions.

The package expresses that intent through the following subsystems:

| Subsystem | Current responsibility | Primary source |
|---|---|---|
| CLI | Exposes commands and serializes results | `scripts/cli.py` |
| Descriptor engine | Defines operations, snapshots content, applies and undoes descriptors | `scripts/engine.py` |
| Registry | Maps stable line IDs to current positions and tombstones deleted IDs | `scripts/registry.py` |
| Storage | Persists registry, batches, blobs, WAL, checkpoint and locks | `scripts/storage.py` |
| Plan validator | Checks gates, schema, constraints, conflicts and dependency order | `scripts/validator.py` |
| Domino queue | Surfaces possible cross-location textual cascades for human/model review | `scripts/domino.py` |
| Region inventory | Requires explicit disposition of declared source ranges | `scripts/inventory.py` |
| Skill/reference documents | Explain workflow, file formats, limitations and methodology mapping | `SKILL.md`, `references/*.md` |

## 2. Current execution lifecycle

The documented workflow is broadly:

1. Locate or resume project state.
2. Register source files and assign line IDs.
3. Create a batch, optionally with a task shape and required gates.
4. Record findings as descriptors.
5. Trace likely cascades through the domino queue.
6. Declare invariants and completeness/coverage obligations.
7. Validate the plan, build a dependency order and acquire range locks.
8. Apply descriptors sequentially.
9. Validate postconditions and release locks.
10. Report what happened.

This is a coherent workflow. Its most important weakness is that the lifecycle is described as if it were a transaction protocol, while the implementation currently consists of multiple independent file writes with a WAL that does not yet provide full write-ahead recovery semantics.

## 3. Descriptor model

The engine supports five base operations:

- `insert_after`
- `delete_range`
- `replace_range`
- `move_range`
- `copy_range`

Descriptors store a target file ID, stable line IDs, payload references, expected hashes, dependencies, optional category/severity/provenance metadata, and execution status.

This is a good abstraction. The descriptor is the natural unit of review, planning, audit, retry, and potentially reversal. However, the schema is not yet a fully validated typed command model: several operation-specific constraints are checked at creation or plan validation, but destination semantics and cross-file composition remain distributed across functions.

## 4. Stable line identity

`registry.py` assigns monotonically increasing line IDs and maps each live ID to a 1-based position. Deleted IDs are retained with a `None` position. Insert and replace operations allocate fresh IDs; move preserves IDs.

Advantages:

- Insertions before a target do not inherently invalidate its identity.
- A descriptor can be bound to a specific range rather than a mutable line number.
- Tombstones prevent deleted identifiers from silently resolving to a different line.
- Moves can preserve identity.

Limitations:

- The registry is only trustworthy while it remains synchronized with the physical file.
- The current system does not comprehensively detect arbitrary external edits before every operation.
- Stable IDs identify line records, not syntax-tree nodes or semantic entities.
- A line-oriented registry cannot by itself prove that an edit preserves program semantics.

The registry is a useful addressing abstraction, not a substitute for file snapshots, structural parsing, or version-control integration.

## 5. Current persistence model

The storage layer persists JSON state using a temporary file followed by `Path.replace()`, appends JSON Lines records to WAL and validation logs, and stores payload blobs by content hash.

This provides some protection against a partially written JSON state file, but it does not make the following sequence atomic:

1. append WAL start record;
2. rewrite source file;
3. update registry;
4. append WAL completion record;
5. update descriptor status;
6. update checkpoint.

A process or machine failure between any two steps can leave the system in a mixed state. The current recovery code handles selected windows for selected operations, not every state transition.

## 6. Plan validation model

`validator.validate_plan()` checks task-shape gates, required materials, taxonomy closure, region inventory completion, domino queue completion, descriptor schema, target line resolution, protected ranges, overlap conflicts, dependency cycles and cross-batch lock conflicts. It then stores an apply order and acquires locks.

This is a valuable set of preflight checks. The main issue is that target modeling is incomplete: the conflict graph mostly compares current source target line-ID sets and does not fully model destinations, insertion boundaries, post-operation identities, or the future state created by earlier operations.

## 7. Validation model

Post-validation checks that descriptors are applied or undone, runs Python or JavaScript syntax checks where configured, and evaluates occurrence-count or balanced-pair invariants.

These checks are useful but must not be presented as comprehensive correctness verification:

- `balanced_pairs` counts characters and does not understand strings, comments, nesting, or grammar.
- Regex occurrence counts are sensitive to comments, strings, formatting, and pattern quality.
- Comment exclusion is prefix-based and not language-aware.
- JavaScript validation is skipped when Node is absent, but the batch may still pass.
- Unsupported extensions are reported as skipped rather than failed.
- No general file/registry consistency audit is performed at the end.
- No test, type-check, lint, build, or project-specific validation command is modeled as a first-class gate.

---

# Part II — Detailed Findings and Risk Register

## 8. Severity definitions

| Severity | Meaning |
|---|---|
| Critical | Can cause silent data corruption, unsafe replay, or loss of source data under plausible execution conditions |
| High | Can leave file and metadata inconsistent, bypass an important safety gate, or make recovery unreliable |
| Medium | Can cause incorrect validation, portability/security weaknesses, or operational dead ends |
| Low | Maintainability, diagnostics, efficiency, or documentation inconsistency without immediate corruption risk |

Confidence describes confidence in the static finding, not frequency in production.

## 9. Critical and high-priority findings

### OP-001 — `insert_after START` has no meaningful pre-state check

**Severity:** Critical  
**Confidence:** High  
**Location:** `scripts/engine.py`, `_check_pre_state()`; `_check_post_state()`; `apply_descriptor()`

**Observed behavior:** `_check_pre_state()` returns success unconditionally for an `insert_after` descriptor whose `after` value is `START`. It does not hash or otherwise validate the file's current beginning. The recovery path for positive-content operations is reached only when the pre-state check fails.

**Failure scenario:**

1. A descriptor inserts payload at the beginning of a file.
2. The physical file write succeeds.
3. The process terminates before registry persistence and/or the `op_applied` WAL event.
4. On retry, the START pre-state check still returns success.
5. The engine can insert the same payload again rather than recognizing the already-written payload and reconciling metadata.

**Impact:** Duplicate content and registry/file divergence are possible. This directly undermines idempotent retry for the START insertion case.

**Required correction:** Model START as a real boundary anchor with a verifiable precondition and postcondition. Persist a pre-operation file revision/hash and the exact insertion boundary. Recovery must distinguish: (a) unchanged pre-state, (b) exact post-state with incomplete metadata, and (c) ambiguous/externally modified state. Never infer success from the fact that the target is START.

**Acceptance test:** Inject process termination after the source-file replacement but before registry/WAL completion. Retry must reconcile exactly once; the payload must appear once, IDs must be allocated once, and the resulting file hash and registry snapshot must match the committed transaction.

### OP-002 — File mutation precedes registry validation for `move_range`

**Severity:** Critical  
**Confidence:** High  
**Location:** `scripts/engine.py`, `_mutate_and_update_registry()`; `scripts/registry.py`, `apply_move()`

**Observed behavior:** The engine rewrites the file first, then calls `registry.apply_move()`. `apply_move()` can raise `RangeInvalid` if the destination lies inside the moved range.

**Failure scenario:** A move destination resolves inside the source range. The engine removes and reinserts the text in the physical file, then registry bookkeeping rejects the move. The file has changed while the in-memory registry has not been updated or persisted.

**Impact:** A rejected operation can still mutate user data. This violates the essential rule that all deterministic preconditions must be checked before the first irreversible write.

**Required correction:** Resolve and validate the complete operation against a read-only execution snapshot before writing. `dest` must be resolved and checked against the source interval before any file mutation. The executor must prepare a complete new file image and registry image, then commit them through the transaction protocol.

**Acceptance test:** Attempt a move with destination inside the source range. The operation must be rejected during preflight; source bytes, registry bytes, WAL, descriptor status and checkpoint must remain unchanged except for an explicit rejected-attempt audit record if configured.

### OP-003 — Source file and registry are not committed atomically

**Severity:** Critical  
**Confidence:** High  
**Location:** `scripts/engine.py`, `_mutate_and_update_registry()` and `apply_descriptor()`; `scripts/storage.py`, `write_lines()` and `save_registry()`

**Observed behavior:** Source files are rewritten before registry persistence. Source writes are direct `Path.write_text()` operations, not atomic replacement. Registry JSON is written separately. A process failure or I/O error can occur between or during these writes.

**Impact:** The physical file can be partially written, fully changed with stale registry, or changed while the WAL lacks a completion record. The current system has no universal recovery algorithm for every operation and every interruption point.

**Required correction:** Introduce an explicit transaction protocol with staged file images, staged metadata, durable journal records, atomic replacement per file, transaction IDs, and deterministic recovery. For operations spanning multiple files, use a recoverable multi-file commit protocol; do not claim OS-level atomicity where it does not exist.

**Acceptance test:** Fault-inject termination and I/O errors at every persistence boundary. After restart, recovery must produce either the exact pre-transaction state or the exact committed post-transaction state, never an undocumented mixture.

### OP-004 — WAL ordering is insufficient for complete crash recovery

**Severity:** Critical  
**Confidence:** High  
**Location:** `scripts/engine.py`, `apply_descriptor()`; `scripts/storage.py`, `wal_append()`

**Observed behavior:** `op_start` is appended before mutation, but the source file is then rewritten, registry saved, and only then `op_applied` is appended. WAL append does not explicitly flush/fsync. Recovery primarily trusts a completed `op_applied` event or attempts a limited positive-content inference.

**Impact:** A crash after a source-file write but before completion logging leaves a state whose interpretation depends on operation type and current registry. An appended record may also remain in userspace/kernel buffers after a reported success if durability is not requested.

**Required correction:** Define journal states and durability guarantees. At minimum: `PREPARED` with transaction payload and before/after hashes; durable prepare; staged writes; commit decision; durable commit record; metadata reconciliation; terminal state. Include record sequence numbers, schema version, transaction ID, checksums, and explicit fsync policy. Recovery must be deterministic and idempotent.

**Acceptance test:** Simulate truncated final WAL records, duplicated records, reordered/unknown event versions, and process termination at every transition. Recovery must detect corruption and either safely repair or stop with an actionable manual-recovery state.

### OP-005 — `move_range` and `delete_range` do not have symmetric post-state recovery

**Severity:** High  
**Confidence:** High  
**Location:** `scripts/engine.py`, `POSITIVE_CONTENT_OPS`, `_check_post_state()`, `_mutate_registry_only()`; `references/limitations.md`

**Observed behavior:** Recovery-by-reading-post-content is implemented only for `insert_after`, `replace_range`, and `copy_range`. Delete and move do not have a post-state reconciliation path. The limitations document acknowledges a narrower crash window for delete/move.

**Impact:** Recovery behavior is operation-dependent and cannot guarantee automatic convergence for all supported operations. The user may have to re-plan after an interrupted operation even when the engine could have captured enough information to recover safely.

**Required correction:** Use transaction snapshots and operation-specific before/after manifests for every operation. Do not rely on positive payload presence as the universal recovery signal. Move must capture source, destination, identity mapping, and expected resulting file hash; delete must capture exact removed content and identity mapping.

**Acceptance test:** Inject crashes after physical file replacement and before metadata/commit for each of the five operations. All must recover to one exact state without duplicate application or guessed reconstruction.

### OP-006 — Undo is not crash-safe and does not validate all inverse preconditions

**Severity:** High  
**Confidence:** High  
**Location:** `scripts/engine.py`, `undo_descriptor()`; `references/limitations.md`

**Observed behavior:** Undo appends `undo_start`, performs direct file and registry changes, then appends `undo_applied` and marks the descriptor undone. There is no equivalent recovery routine for an interrupted undo. Insert/copy/replace compare the produced content before removal/replacement; delete and move do not verify that the destination neighborhood is still safe. Multi-descriptor undo order is not enforced.

**Impact:** Re-running undo after a crash may duplicate restoration or remove content incorrectly. Undoing an earlier operation while dependent later operations remain applied can create an inconsistent project. Delete undo inserts text at a remembered anchor without proving the insertion context remains valid.

**Required correction:** Treat undo as a new journaled transaction with its own preconditions, prepared inverse, durable commit, and recovery. Enforce reverse dependency order or require a validated rollback plan. Every inverse must verify the exact expected current state and destination boundary. Define whether undo restores old line IDs or intentionally creates new IDs; make this behavior explicit and test it.

**Acceptance test:** Fault-inject every undo phase for every operation. Repeated recovery must be idempotent. Attempt out-of-order undo where dependency edges exist; it must be rejected unless an explicit safe rollback plan proves the order valid.

### OP-007 — Conflict graph omits destination and insertion-boundary dependencies

**Severity:** High  
**Confidence:** High  
**Location:** `scripts/validator.py`, `_resolve_ids()` and `_build_conflict_graph()`

**Observed behavior:** `_resolve_ids()` represents an insert as the anchor ID (or `START`) and other operations as source-range IDs. `_build_conflict_graph()` compares current target ID set intersections. It does not model all destination anchors for move/copy or boundary interactions as first-class resources.

**Impact:** Plans can pass despite an operation invalidating another operation's destination anchor or changing the semantic location where another operation intends to insert. Explicit `depends_on` helps only when the author knows the dependency and the graph can still validate it; it does not fix incomplete resource modeling.

**Required correction:** Build a typed resource model per descriptor:

- source line identities/ranges;
- destination anchor identity or file boundary;
- destination gap/boundary token;
- file-level revision resource;
- created identities consumed by later descriptors;
- protected-range resources.

Construct read/write sets and conflict edges from those resources. Simulate the plan against an in-memory state so every later descriptor resolves against the projected state, not just the initial registry.

**Acceptance test:** Cover delete-of-destination-anchor, move-destination-inside-source, insertion into a boundary consumed by another operation, copy followed by a descriptor referencing copied IDs, and explicit dependency cycles.

### OP-008 — Cross-file move is a non-atomic composition of delete and insert

**Severity:** High  
**Confidence:** High  
**Location:** `scripts/engine.py`, `move_across_files()`; `scripts/cli.py`, `cmd_move_across_files()`; `references/limitations.md`

**Observed behavior:** A cross-file move is represented as two descriptors. The source delete and destination insert can be applied independently.

**Impact:** A failure between operations can leave the content in both files or in neither file. The workflow documentation correctly discloses this limitation, but the operation name can still imply stronger semantics than are provided.

**Required correction:** Add a first-class multi-file `move_between_files` transaction, or make the composite descriptor explicitly transactional. Validate both files and both destinations before mutation. Stage both new file images and both registry updates; commit/recover them as one logical transaction. Preserve a recoverable identity mapping across files.

**Acceptance test:** Terminate after each staged write and each metadata write. Recovery must yield either source-only (not committed) or destination-only (committed), never both/neither.

## 10. Medium-priority findings

### OP-009 — Project path resolution does not enforce project-root containment

**Severity:** High (security boundary)  
**Confidence:** High  
**Location:** `scripts/storage.py`, `resolve_project_path()`; callers in registry and engine

**Observed behavior:** Relative paths are joined to the project root, while absolute paths are returned as-is. There is no `resolve()` plus containment check that prevents `..` traversal or absolute paths outside the project.

**Impact:** A caller or malformed imported descriptor can register or mutate files outside the intended project root. Symlinks can also redirect a nominally in-root path outside the root unless explicitly handled.

**Required correction:** Default to a strict project-root sandbox. Resolve canonical paths, reject traversal and out-of-root absolute paths, define symlink policy, and re-check immediately before commit to mitigate path replacement races. If external paths are a supported use case, require an explicit allowlist/unsafe mode and record it in the audit trail.

### OP-010 — Direct source-file writes are not atomic and do not preserve all file metadata

**Severity:** High  
**Confidence:** High  
**Location:** `scripts/storage.py`, `write_lines()`

**Observed behavior:** `write_lines()` writes directly to the target file, normalizes content using one remembered line-ending style, and always adds a trailing newline when lines exist. It does not preserve the original final-newline state, mixed line endings, permissions, timestamps, ownership, ACLs, extended attributes, or encoding metadata.

**Impact:** An edit can alter bytes outside the intended change, fail mid-write, or change executable/permission metadata depending on platform and file replacement strategy.

**Required correction:** Operate on bytes or a clearly defined text encoding model. Capture encoding, BOM, newline profile, final-newline state, and relevant metadata at registration/snapshot. Write to a same-directory temporary file, flush and fsync, preserve required metadata, atomically replace, then fsync the containing directory where supported. Document platform-specific guarantees.

### OP-011 — Registry can silently become stale after external edits

**Severity:** High  
**Confidence:** High  
**Location:** `scripts/registry.py`, `register_file()`, `resolve_pos()`, `range_content()`; `scripts/engine.py`

**Observed behavior:** Registering an already-registered file is a no-op unless `force=True`. The engine hashes only the descriptor's target range (and START has no effective check). There is no mandatory whole-file snapshot/revision check before applying a descriptor.

**Impact:** An external insertion/deletion before a target can shift the physical line positions while registry positions remain unchanged. The engine may read and modify a different physical line than the stable ID was intended to address. A target hash can catch some drift, but not all structural shifts or identical-line ambiguity.

**Required correction:** Store a file revision fingerprint and verify the current file against the registry snapshot before resolving positions. Better: reconcile stable identities using a deterministic diff algorithm and require explicit conflict resolution when mapping is ambiguous. At minimum, abort on any unrecognized file change since the last committed transaction.

### OP-012 — Cross-process locking is not atomic

**Severity:** High  
**Confidence:** High  
**Location:** `scripts/validator.py`, `_cross_batch_lock_conflicts()`, `_acquire_locks()`; `scripts/storage.py`, active lock persistence

**Observed behavior:** Lock state is read from and rewritten to JSON with no OS-level lock or database transaction. Two processes can read the same prior state, both conclude that a range is free, and overwrite each other's lock updates.

**Impact:** The active-lock mechanism detects some logical overlaps but does not provide mutual exclusion across concurrent processes.

**Required correction:** Use an OS lock/lockfile with robust stale-owner detection or a transactional database with uniqueness/locking constraints. Acquire the project execution lock before reading and writing lock state; hold it through validation/commit boundaries. Include owner ID, process ID, host ID, start time, lease/heartbeat policy if applicable, and explicit operator recovery.

### OP-013 — Lock resources are incomplete for insertions and destination gaps

**Severity:** Medium/High  
**Confidence:** High  
**Location:** `scripts/validator.py`, `_cross_batch_lock_conflicts()` and `_acquire_locks()`

**Observed behavior:** Locks are derived from the same range ID sets used by the conflict graph. An insertion after an anchor locks the anchor line but does not represent the gap as an independent resource. START is excluded from cross-batch line locks.

**Impact:** Distinct batches can contend for the same insertion boundary or file-start location without an explicit shared line identity conflict. The behavior may be order-dependent and can cause unexpected placement or stale plan assumptions.

**Required correction:** Lock file revision plus typed boundary/gap resources, not only line IDs. Treat START as a real lockable boundary token. Define compatible concurrent operations, if any, explicitly.

### OP-014 — `validate_post()` can pass when syntax checking is skipped

**Severity:** Medium  
**Confidence:** High  
**Location:** `scripts/validator.py`, `SYNTAX_CHECKERS`, `validate_post()`

**Observed behavior:** Unknown file extensions are marked skipped. Missing Node produces a successful result with a skipped message. `syntax_ok` remains true for skipped checks.

**Impact:** A batch may be committed despite the absence of a required syntax checker. The report can be misread as a successful syntax validation.

**Required correction:** Distinguish `PASS`, `FAIL`, `SKIPPED_OPTIONAL`, and `BLOCKED_REQUIRED`. A batch policy must declare required validators. If a required validator is unavailable, post-validation must fail or remain incomplete, not pass.

### OP-015 — `balanced_pairs` is not a structural parser

**Severity:** Medium  
**Confidence:** High  
**Location:** `scripts/validator.py`, `_check_balanced_pairs()`

**Observed behavior:** The function compares total counts of open/close marker characters. It does not handle nesting order and counts markers in strings, comments, templates, or literals.

**Impact:** It can produce both false positives and false negatives. For example, `([)]` has equal counts but invalid nesting; braces inside a string can affect counts.

**Required correction:** Rename this validator to make its heuristic nature explicit, or replace it with language-aware parsers. Structural validation should use AST/parser integrations where available. Retain character counts only as a clearly labeled low-confidence heuristic.

### OP-016 — Comment exclusion is language-naive

**Severity:** Medium  
**Confidence:** High  
**Location:** `scripts/validator.py`, `_looks_like_comment()` and occurrence-count invariant handling

**Observed behavior:** A line is treated as a comment only if its trimmed prefix starts with one of a few markers (`#`, `//`, `<!--`, `*`). Inline comments, block-comment context, language-specific strings and docstrings are not parsed.

**Impact:** Occurrence counts may include or exclude the wrong matches. The validator can report misleading results.

**Required correction:** Make invariant scope explicit (`raw_text`, `code_tokens`, `AST`, etc.). Use language-aware tokenization for comment-aware checks. Do not silently imply semantic comment filtering.

### OP-017 — WAL and JSONL readers do not handle a truncated final record

**Severity:** Medium/High  
**Confidence:** High  
**Location:** `scripts/storage.py`, `_append_jsonl()` and `read_jsonl()`

**Observed behavior:** `read_jsonl()` parses every non-empty line with `json.loads()`. A truncated final line raises an exception and can prevent all recovery/status operations from reading the WAL.

**Impact:** A crash during append can make the journal unreadable precisely when recovery needs it.

**Required correction:** Define framing/checksum semantics. A reader may safely ignore only a demonstrably incomplete final record after preserving a corruption report; corruption in earlier records must stop recovery. Prefer length-prefixed or checksummed journal frames, or at least validate sequence/checksum fields.

### OP-018 — No explicit durability flush for WAL or staged writes

**Severity:** Medium/High  
**Confidence:** High  
**Location:** `scripts/storage.py`, `_append_jsonl()`, `_write_json()`, `write_lines()`

**Observed behavior:** The code closes files but does not call `flush()`/`os.fsync()` for WAL, temporary JSON, or target files; directory entries are not explicitly synchronized.

**Impact:** A successful return does not necessarily mean the corresponding data is durable across power loss or kernel crash. Exact guarantees vary by operating system and filesystem.

**Required correction:** Define durability levels (`process-crash`, `OS-crash`, `power-loss`) and implement/document the selected level. For strong durability, flush and fsync files and relevant directories in the correct order.

### OP-019 — Batch/descriptor ID allocation is not concurrency-safe

**Severity:** Medium  
**Confidence:** High  
**Location:** `scripts/engine.py`, `new_batch()`, `_next_descriptor_id()`; `scripts/inventory.py`, `_next_range_id()`; `scripts/domino.py`, `_next_finding_id()`

**Observed behavior:** IDs are derived from the current maximum/count/length and state is later saved. There is no transaction or lock around allocation plus persistence.

**Impact:** Concurrent commands can allocate duplicate IDs or overwrite each other's appended entries. Count-based IDs can also be reused if records are removed manually or imported in unusual states.

**Required correction:** Allocate IDs under the same transaction/lock that persists the new record. Use monotonic sequence counters or UUID/ULID IDs with stable ordering metadata.

### OP-020 — Descriptor creation writes payload blobs before the descriptor record

**Severity:** Medium  
**Confidence:** High  
**Location:** `scripts/engine.py`, `add_descriptor()`; `scripts/storage.py`, `store_blob()`

**Observed behavior:** Payload blobs are stored before the descriptor list is saved. If descriptor persistence fails, an unreferenced blob remains. This is not immediate data corruption but creates orphaned state and no garbage-collection contract is shown.

**Required correction:** Make descriptor creation transactional, verify blob hash on read, and implement safe garbage collection based on reachability from all live batch/import/export state. Never delete a blob referenced by an active or recoverable transaction.

### OP-021 — Payload blob names use truncated hashes and are not verified on read

**Severity:** Medium  
**Confidence:** Medium  
**Location:** `scripts/storage.py`, `store_blob()` and `load_blob()`

**Observed behavior:** Blob filenames use the first 16 hex characters of SHA-256; `load_blob()` reads the blob without recomputing and validating its content hash.

**Impact:** A collision is extremely unlikely but not impossible; accidental or malicious blob corruption is not detected at load time.

**Required correction:** Use the full digest as the content address and verify it on every read (or use a manifest with full digest and length). Treat mismatch as state corruption and stop execution.

### OP-022 — Import archive validation needs stronger extraction guarantees

**Severity:** Medium/High  
**Confidence:** Medium  
**Location:** `scripts/cli.py`, `cmd_import_batch()`

**Observed behavior:** The importer rejects absolute names, `..`, symlinks, hardlinks and device files, then calls `extractall()`. It does not visibly enforce archive member count, expanded size, path normalization collisions, duplicate members, file type allowlists, or strict destination containment after normalization.

**Impact:** Malformed or hostile archives may consume excessive disk/memory, create ambiguous state, or exploit platform-specific path normalization behavior. The code is more defensive than an unrestricted extraction, but the safety contract is incomplete.

**Required correction:** Extract members individually after canonical path validation; reject duplicate/colliding paths, unsupported types, excessive member counts and expanded sizes. Verify every resolved destination remains under the temporary extraction root. Validate JSON schemas and blob digests before import commit.

### OP-023 — CLI exception handling is inconsistent

**Severity:** Medium  
**Confidence:** High  
**Location:** `scripts/cli.py`

**Observed behavior:** Some commands catch selected domain exceptions, while other operations can surface raw exceptions. File I/O, malformed JSON, missing blobs, regex errors, subprocess failures and unexpected registry errors are not handled through one consistent error contract.

**Impact:** The CLI can emit tracebacks or inconsistent exit codes, and callers may not know whether an operation partially changed state.

**Required correction:** Define typed error categories (`usage`, `validation`, `conflict`, `recovery_required`, `storage_corruption`, `I/O`, `internal`). Return one stable JSON envelope and exit-code mapping. Include transaction ID and whether state mutation began/committed.

### OP-024 — CLI output contract is not uniformly machine-readable

**Severity:** Medium  
**Confidence:** High  
**Location:** `scripts/cli.py`, especially `cmd_dry_run()` and `_out()`

**Observed behavior:** Most commands emit JSON, but `cmd_dry_run()` prints plain text file content. `_out()` calls `sys.exit()` directly, mixing command logic and process termination.

**Impact:** Automation must special-case output formats and cannot reliably consume every command as a JSON response.

**Required correction:** Separate command handlers from process entrypoint. Return typed result objects. Provide an explicit `--format json|text|diff` mode; default to JSON for machine use. Dry-run should return a structured diff/result or write an explicitly selected output file.

### OP-025 — CLI project path and file handling need consistent normalization

**Severity:** Medium  
**Confidence:** High  
**Location:** `scripts/cli.py`, `cmd_register()`, `cmd_show_file()`, payload file handling; `scripts/storage.py`

**Observed behavior:** Payload files are read relative to the process working directory, while project files are resolved relative to project root. The behavior is not uniform. File IDs are derived from caller-provided path strings.

**Impact:** Running commands from different directories can resolve payloads and project targets differently. Equivalent paths may produce distinct file IDs or duplicate registrations unless normalization is enforced.

**Required correction:** Establish one path policy: project-relative canonical paths for managed files; explicitly separate external input-file paths; normalize separators/case according to platform; persist canonical path and original display path separately.

### OP-026 — `register_file(force=True)` can invalidate live references

**Severity:** Medium  
**Confidence:** High  
**Location:** `scripts/registry.py`, `register_file()`

**Observed behavior:** Force registration wipes/reassigns line IDs for a file without checking active batches, descriptors, locks, or pending transactions.

**Impact:** Existing descriptors and lock records may reference IDs that no longer exist or now resolve to unrelated lines. The docstring warns the caller, but the API does not enforce the warning.

**Required correction:** Reject force re-registration when any non-terminal batch or recoverable transaction references the file. Require an explicit administrative migration/rebase command that invalidates or remaps references and records an audit event.

### OP-027 — `validate_post()` releases locks even when validation fails

**Severity:** Medium/High  
**Confidence:** High  
**Location:** `scripts/validator.py`, `validate_post()`

**Observed behavior:** After evaluating syntax and invariants, the function sets batch status to committed/failed and calls `release_locks(batch_id)` regardless of pass/fail.

**Impact:** A failed batch can retain partially applied file changes while releasing its range locks. Another batch can then plan against or mutate the same region before the failed batch is repaired or rolled back.

**Required correction:** Failed validation must enter a non-terminal `FAILED_NEEDS_REMEDIATION` or `ROLLBACK_REQUIRED` state and retain locks until the operator explicitly chooses repair, rollback, or abandon-with-risk. Lock release must be tied to a terminal, verified state transition.

### OP-028 — Plan validation can be invalidated between validation and apply

**Severity:** High  
**Confidence:** High  
**Location:** `scripts/validator.py`, `validate_plan()`; `scripts/engine.py`, `apply_descriptor()`

**Observed behavior:** Validation resolves IDs, computes conflicts and acquires logical locks. Apply later reloads state and checks a descriptor target. There is no immutable validated-plan snapshot, project revision token, or lock held continuously across all relevant operations.

**Impact:** External edits, concurrent commands, or metadata changes after validation can invalidate the plan. Per-descriptor target hashes mitigate some cases but do not guarantee that all plan assumptions remain true.

**Required correction:** Persist a signed/hashed plan manifest containing file revisions, descriptor hashes, resolved resources, dependency graph, validators, and policy version. At apply start and before each commit, verify the plan's assumptions. Revalidate or stop when any relevant state changes.

### OP-029 — Domino search is a heuristic, not dependency analysis

**Severity:** Medium  
**Confidence:** High  
**Location:** `scripts/domino.py`, `_mechanical_candidates()`; `references/limitations.md`

**Observed behavior:** Candidate discovery relies on literal/regex textual similarity or hints. It does not discover semantic dependencies without shared wording and does not recursively trace every derived descriptor by default.

**Impact:** A clean domino queue means the declared candidate queue was resolved; it does not prove that all semantic cascades in the project were found.

**Required correction:** Preserve the human/model review role, but label output as heuristic discovery. Add optional language-aware symbol/reference indexes and dependency providers (AST, imports, route maps, schema references, configuration references). Require explicit coverage declarations for domains that cannot be mechanically scanned.

### OP-030 — Region inventory can be resolved without proving the declared disposition

**Severity:** Medium  
**Confidence:** High  
**Location:** `scripts/inventory.py`, `resolve()`

**Observed behavior:** `transferred_with_edit` requires at least one descriptor ID and verifies that IDs exist. `transferred_verbatim` and `excluded` rely on operator-entered disposition/note. The code does not prove that a source range was copied, that linked descriptors cover the range, or that an exclusion has an adequate reason.

**Impact:** Inventory completion proves that each declared range has a recorded disposition, not that transfer/exclusion is correct or complete.

**Required correction:** Clarify semantics in reports. For stronger assurance, attach source range hashes, destination range references, descriptor coverage mapping, and explicit reason requirements. Validate that linked descriptors actually target the declared source or destination content where such a relationship is expected.

### OP-031 — Invariant exceptions are line-number based and can become stale

**Severity:** Medium  
**Confidence:** High  
**Location:** `scripts/validator.py`, `validate_post()` accepted-match handling; invariant schema docs

**Observed behavior:** Accepted matches are stored by line number and excluded from counts by current line number. Line numbers can change after edits.

**Impact:** An exception can silently apply to a different occurrence after earlier lines are inserted/deleted, or stop applying to the intended occurrence.

**Required correction:** Bind exceptions to stable match identity: file ID, line ID or structural node ID, exact matched text hash, and optional context fingerprint. Revalidate each exception and fail if it no longer resolves uniquely.

### OP-032 — Regex patterns are not consistently prevalidated or bounded

**Severity:** Medium  
**Confidence:** Medium  
**Location:** `scripts/validator.py`, `registry.scan_pattern()`, invariant creation and domino search

**Observed behavior:** Regex patterns are passed to Python's `re` engine. The reviewed code does not show a uniform compile-time validation policy, timeout, input-size bound, or protection against pathological backtracking.

**Impact:** Invalid patterns can fail during execution; pathological patterns can consume excessive CPU on large files. If inputs are model-generated or untrusted, regex denial-of-service is a concern.

**Required correction:** Compile patterns at descriptor/invariant creation, report syntax errors before plan validation, bound input size and execution time (or use a linear-time engine for untrusted patterns), and distinguish literal search from regex search explicitly.

### OP-033 — File encoding and binary-file policy are underspecified

**Severity:** Medium  
**Confidence:** High  
**Location:** `scripts/storage.py`, `read_lines()`, `write_lines()`; registration workflow

**Observed behavior:** Files are read as UTF-8 text. No explicit binary-file rejection, BOM handling, encoding detection, decode-error policy, or byte-preserving mode is visible.

**Impact:** Non-UTF-8 or binary files may fail or be corrupted. UTF-8 BOM and final-newline details may be lost.

**Required correction:** Declare supported file classes. Reject binary/unsupported encodings clearly. Store encoding/BOM/newline metadata. Offer byte-preserving operations or restrict the platform to a documented UTF-8 text profile.

### OP-034 — Post-validation does not verify registry/file consistency

**Severity:** High  
**Confidence:** High  
**Location:** `scripts/validator.py`, `validate_post()`; `scripts/registry.py`

**Observed behavior:** Post-validation checks descriptor statuses, configured syntax checkers, and invariants. It does not independently reconstruct the live file-to-line-ID mapping and compare it with the registry.

**Impact:** A batch can pass while the registry contains stale positions or the file has external changes outside the checked invariants.

**Required correction:** Add a mandatory registry consistency validator. It must check line count, line identity mapping, file revision/hash, duplicate positions, tombstones, monotonic IDs, and per-file snapshot metadata. Any unresolved drift blocks commit.

## 11. Lower-priority engineering and maintainability findings

### OP-035 — Module responsibilities are too broad

`engine.py` owns descriptor creation, state transitions, mutation, recovery, undo, categories, constraints and checkpoint advancement. `validator.py` owns planning, locks, syntax checks, invariants and post-validation. This increases coupling and makes it difficult to reason about transaction boundaries.

**Recommendation:** Split domain models, planning, operation preparation, transaction execution, recovery, undo, validators, and persistence adapters into separate modules with narrow contracts.

### OP-036 — Storage layer exposes low-level persistence helpers without transaction context

Functions such as `save_registry()`, `save_descriptors()`, `save_active_locks()` and `wal_append()` can be called independently. This makes it easy for future code to persist one part of state without the others.

**Recommendation:** Move state mutations behind a transaction/repository API. Keep raw serialization private to the persistence adapter.

### OP-037 — State files have no visible schema version/migration framework

The JSON structures are documented, but the reviewed storage functions do not enforce a versioned schema or migration pipeline.

**Recommendation:** Add project-state schema version, per-record schema version, migrations, compatibility checks and backup-before-migration behavior.

### OP-038 — `new_batch()` and helper ID generation need stronger invariants

The code includes a thoughtful maximum-existing-batch-number calculation, but the operation is still a read-then-write allocation without locking. Other ID helpers use list length/count. These patterns are not safe under concurrency or manual/imported state anomalies.

**Recommendation:** Use one transactional sequence allocator or collision-resistant IDs with a stable display sequence.

### OP-039 — Error and audit records lack a unified correlation model

WAL events, validation records, checkpoints and CLI responses do not consistently share a transaction ID, operation attempt ID, schema version, actor, host/process identity, and causal parent.

**Recommendation:** Add a correlation envelope to every state-changing event and response.

### OP-040 — No test or CI infrastructure is included

The archive contains no test files, dependency manifest, test runner configuration, CI workflow, or coverage configuration.

**Impact:** There is no packaged, repeatable evidence that the documented behavior is preserved across changes.

**Recommendation:** Make tests and CI part of the product, not an optional downstream addition. The acceptance suite in Part IV is mandatory for the refactor.

---

# Part III — Conclusions

## 12. What should be preserved

The following concepts are valuable and should remain architectural foundations:

1. **LLM/planner versus deterministic executor separation.** Keep the model responsible for intent and semantic judgment, not mutable file bookkeeping.
2. **Descriptors as reviewable atomic change intents.** Retain explicit preconditions, payloads, provenance, dependencies and outcomes.
3. **Stable identities rather than raw line numbers.** Preserve tombstones and monotonic identity allocation, but bind them to verified file revisions.
4. **Preflight plan validation.** Keep task gates, coverage checks, constraints and dependency planning.
5. **Explicit domino review.** Preserve it as candidate discovery plus human/model decision, not as a claim of complete semantic analysis.
6. **Region inventory.** Preserve explicit disposition of source regions for assembly/transplant tasks.
7. **Independent postconditions.** Continue to verify actual resulting state rather than trusting the planner's declaration.
8. **Auditability and resumability.** Keep durable history, but implement them through a real transaction journal.

## 13. What must change before responsible use

The highest-risk issues are not cosmetic. They concern whether the platform can safely mutate files and recover after interruption.

Required before production or high-value project use:

- fix START insertion replay;
- validate move destinations before mutation;
- introduce atomic staged file writes and a transaction/recovery protocol;
- make every operation recoverable, including delete, move and undo;
- model destination and boundary resources in planning/locking;
- enforce project-root path containment;
- detect external file drift before applying;
- retain locks for failed/unresolved batches;
- validate file/registry consistency before commit;
- add deterministic fault-injection tests.

## 14. Recommended target architecture

The recommended target is a small transactional file-change engine, not a broad rewrite into a distributed system. Keep the current CLI and conceptual workflow where possible, but replace the internal mutation protocol.

```text
CLI / API
   |
   v
Application Service
   |-- Batch Service
   |-- Descriptor Service
   |-- Plan Builder / Resource Graph
   |-- Validation Orchestrator
   |
   v
Execution Coordinator
   |-- Operation Preparer (pure/read-only)
   |-- Transaction Manager
   |-- Recovery Manager
   |-- Undo / Rollback Planner
   |
   +-----------------------------+
   |                             |
   v                             v
Project Snapshot / Registry    Durable Journal / State Store
   |                             |
   v                             v
Atomic File Commit Adapter     Transaction Records / Checkpoints
   |
   v
Post-Commit Validators
   |-- Registry Consistency
   |-- Syntax / AST / Tests
   |-- Invariants
   |-- Coverage / Inventory
   |-- Diff / Hash Verification
```

### 14.1. Architectural rules

- Only the transaction manager may commit source-file changes.
- Operation preparation must be pure/read-only.
- A plan must be validated against a specific project revision.
- Every committed operation must have a durable journal transaction ID.
- Every transaction must be recoverable after process termination at any persistence boundary.
- A failed or ambiguous transaction must block further writes until reconciled.
- Every validator must report pass/fail/skipped/blocked distinctly.
- All file paths must be constrained by an explicit project-root policy.
- No CLI handler may mutate state by directly calling a low-level storage write outside a transaction.

---

# Part IV — Technical Specification for Refactoring

## 15. Refactoring objective

Refactor Operational Platform into a deterministic, transaction-oriented execution engine that can safely apply, recover, verify and reverse file changes described by structured descriptors.

The refactor must preserve the existing user workflow and core concepts while correcting the reliability, safety, concurrency, path, validation and observability weaknesses documented above.

### 15.1. Non-goals

The refactor is not required to:

- infer all semantic dependencies automatically;
- replace human/model judgment in architecture or business-rule analysis;
- guarantee semantic correctness solely through textual hashes;
- become a distributed multi-host transaction coordinator;
- support arbitrary binary file mutation;
- provide full Git replacement functionality;
- make all programming languages structurally parseable in the first release.

The system must clearly state these boundaries and fail safely where it cannot prove a required condition.

## 16. Functional requirements

### FR-001 — Preserve the descriptor workflow

The platform shall continue to support the current five core operation types and existing batch concepts. Existing CLI commands should remain compatible where feasible. Breaking changes must be versioned and documented.

### FR-002 — Typed descriptor schema

Each descriptor shall be validated against an explicit schema before it is persisted. The schema shall include:

- schema version;
- descriptor ID;
- batch ID;
- operation type;
- canonical source file ID/path;
- source range or insertion anchor;
- destination file/anchor for destination operations;
- expected file revision and target content hash;
- payload reference and full payload digest;
- dependency IDs;
- provenance and optional classification metadata;
- creation timestamp and actor;
- lifecycle status;
- last transaction ID;
- operation-specific recovery manifest.

Operation-specific fields must be mutually validated. Irrelevant fields should be rejected or explicitly ignored by schema version, not silently accepted.

### FR-003 — Pure operation preparation

For every operation, the engine shall first build a prepared-operation object without changing any project file or persistent state. Preparation must:

1. load a consistent project snapshot;
2. resolve every source and destination identity;
3. validate range ordering and bounds;
4. validate destination rules;
5. verify expected hashes and file revisions;
6. compute the exact resulting file bytes;
7. compute the resulting registry state;
8. compute before/after hashes and metadata;
9. identify all resources read and written;
10. produce a deterministic operation manifest.

If any precondition fails, preparation must return a typed conflict and leave project state unchanged.

### FR-004 — START boundary semantics

`START` shall be represented as a first-class boundary resource, not as an unconditional successful pre-state check. The prepared manifest shall include the file revision, beginning-of-file fingerprint, expected pre-state and exact post-state. Retry/recovery must never blindly insert a second copy.

### FR-005 — Destination validation

For `move_range` and `copy_range`, destination anchors must be resolved and validated during preparation. `move_range` must reject a destination within the source range before any file or metadata write. Destination anchors must be represented in conflict detection and locking.

### FR-006 — Plan simulation

The planner shall simulate descriptors in dependency order against an in-memory projected state. A later descriptor may refer to an identity created by an earlier descriptor only if that dependency is explicit and the projected identity is resolvable. Invalid future references must fail plan validation.

### FR-007 — Resource read/write sets

Each prepared descriptor shall expose typed read and write resources, including:

- source line IDs/ranges;
- source file revision;
- destination anchor/gap/boundary;
- destination file revision;
- created identities;
- protected ranges;
- any project-level metadata resource required for commit.

Conflict detection shall operate on these resources. The resource model shall be shared by planning, lock acquisition and execution precondition checks.

### FR-008 — Atomic single-file commit

For a single-file transaction, the engine shall:

1. write the complete new file image to a temporary file in the same directory;
2. flush and fsync the temporary file when the configured durability level requires it;
3. preserve required file metadata;
4. atomically replace the target file where the platform supports it;
5. fsync the containing directory where supported;
6. commit matching registry/descriptor/journal state through the transaction manager;
7. verify the committed file hash and registry consistency.

The implementation shall document weaker platform/filesystem guarantees.

### FR-009 — Recoverable multi-file transaction

Cross-file move/copy shall be represented as one logical transaction with a manifest containing every affected file and registry image. The system shall use a recoverable prepare/commit protocol. Recovery must produce either the complete pre-state or complete committed post-state. It must never report success if only one side of a move was committed.

### FR-010 — Durable transaction journal

Each transaction shall have a unique ID and explicit states, at minimum:

- `CREATED`
- `PREPARED`
- `COMMIT_DECIDED`
- `FILES_STAGED`
- `FILES_COMMITTED`
- `METADATA_COMMITTED`
- `COMMITTED`
- `ABORTED`
- `RECOVERY_REQUIRED`

The exact state machine may be simplified only if the implementation can prove equivalent crash recovery. Journal records must be versioned, sequenced, checksummed and correlated. The durability contract must state which transitions are fsynced.

### FR-011 — Recovery manager

On startup and before any new write, the platform shall scan for incomplete transactions. Recovery must be idempotent. It shall:

- validate journal integrity;
- inspect target and staged file hashes;
- reconcile files and metadata according to the recorded transaction decision;
- avoid guessing when evidence is ambiguous;
- move ambiguous transactions to `RECOVERY_REQUIRED`;
- block conflicting writes until resolution;
- produce a machine-readable recovery report.

Recovery must cover all operations, including undo and cross-file operations.

### FR-012 — Undo and rollback

Undo shall be implemented as a journaled inverse transaction. Every inverse must have explicit preconditions and expected resulting hashes. The platform shall support:

- undo of one descriptor;
- rollback of a batch in reverse dependency/application order;
- recovery of an interrupted undo/rollback;
- rejection of unsafe out-of-order undo;
- explicit policy for line-ID restoration versus new identity allocation.

If the current file no longer matches the inverse's expected post-state, undo must stop without mutation.

### FR-013 — Failed validation state and lock lifecycle

A batch that fails post-validation shall not automatically release its locks if it has applied changes. It shall enter a remediation state. Locks may be released only after one of:

- successful commit and verification;
- successful rollback to pre-batch state;
- explicit operator abandonment with a risk acknowledgement and audit record.

### FR-014 — External drift detection

Before plan validation and before each transaction commit, the engine shall verify that each affected file still matches its registered revision/snapshot. External changes must cause a conflict and require rebase/re-registration or explicit reconciliation.

### FR-015 — File/registry consistency validator

A mandatory validator shall compare the physical file and registry. It shall detect:

- line count mismatch;
- duplicate live positions;
- missing or out-of-range positions;
- inconsistent live line ordering;
- unexpected file hash/revision;
- invalid tombstone/sequence state;
- encoding/newline metadata drift.

The batch cannot be committed while consistency is unknown or failed.

### FR-016 — Validator result model

Every validator shall return a structured result with:

- validator ID and version;
- scope/file(s);
- status: `PASS`, `FAIL`, `SKIPPED_OPTIONAL`, `BLOCKED_REQUIRED`, or `ERROR`;
- evidence and diagnostics;
- execution duration;
- tool/version information;
- whether the result is required by policy.

A required validator that is unavailable must block commit. A skipped optional validator must never be described as a pass.

### FR-017 — Validation providers

The validation subsystem shall support pluggable providers. Initial providers should include:

- UTF-8/text integrity;
- Python syntax;
- JavaScript syntax;
- optional TypeScript compiler check when configured;
- JSON parse validation;
- HTML/XML parse validation where practical;
- configured project test command;
- configured lint/type-check/build command;
- regex occurrence invariant;
- explicitly heuristic delimiter-count invariant;
- AST/token-aware checks when a parser provider is installed.

The system shall not pretend that a syntax check proves semantic correctness.

### FR-018 — Invariant exception identity

Accepted matches shall be tied to stable match identity, not only current line number. At minimum store file ID, line ID where available, exact match text hash, context fingerprint and note. Ambiguous or stale exceptions must fail validation and require review.

### FR-019 — Project-root path sandbox

By default, all managed paths must resolve inside the canonical project root. Reject path traversal, disallowed absolute paths and symlink escapes. External paths require an explicit allowlist policy. Re-check the resolved path at commit time.

### FR-020 — Safe import/export

Batch import shall validate archive paths, member types, duplicate names, file counts, expanded size, compression ratio and all JSON/blob schemas. Extract one member at a time into a private temporary directory. Verify full blob digests before merging. Import must itself be transactional and must not partially merge a batch.

### FR-021 — State schema versioning

Every persistent state root shall contain a schema version. The platform shall provide deterministic migrations, backup-before-migration, compatibility checks and a read-only inspection mode for unsupported future versions.

### FR-022 — Stable CLI contract

All CLI commands shall return a consistent JSON envelope by default:

```json
{
  "ok": true,
  "status": "committed",
  "command": "apply-next",
  "batch_id": "batch_0001",
  "transaction_id": "...",
  "data": {},
  "warnings": [],
  "errors": []
}
```

The exact fields may differ, but the envelope and exit-code mapping must be documented and stable. Text/diff output must be explicit opt-in modes.

### FR-023 — Typed errors

Define stable error codes for at least:

- invalid command/arguments;
- invalid descriptor schema;
- missing file/identity;
- stale revision/hash conflict;
- range/destination conflict;
- dependency conflict/cycle;
- protected-range violation;
- lock conflict;
- recovery required;
- journal corruption;
- blob corruption;
- path sandbox violation;
- validation failure;
- storage/I/O failure;
- unexpected internal error.

Every error must state whether a transaction was created, prepared, committed, aborted, or left for recovery.

### FR-024 — Audit and correlation

Every state-changing event shall include transaction ID, batch ID, descriptor ID where applicable, event sequence, schema version, timestamp, actor, host/process identity, and causal reference. Sensitive payloads should not be duplicated unnecessarily in logs; hashes and references should be used.

### FR-025 — Testability and fault injection

The transaction manager and storage adapter shall expose injectable failure points for tests. Production code must not depend on test-only behavior. The test suite must be able to terminate/fail after each persistence boundary and then run recovery.

---

## 17. Non-functional requirements

### NFR-001 — Data safety

No operation may modify a source file before all operation-specific validation has completed. No ambiguous state may be silently interpreted as success.

### NFR-002 — Idempotency

Applying or recovering the same transaction repeatedly must converge to one identical committed state. A transaction must never apply its payload twice.

### NFR-003 — Determinism

Given the same project snapshot, descriptors, policies and tool versions, plan output and prepared file images must be deterministic.

### NFR-004 — Auditability

Every state transition must be reconstructable from durable records and verified snapshots.

### NFR-005 — Portability

The platform shall document and test behavior on supported operating systems and filesystems. Atomic replacement and fsync guarantees must not be overstated.

### NFR-006 — Performance

The refactor should avoid rewriting unaffected files and avoid repeatedly loading the entire WAL for every descriptor. Journal indexing/compaction may be introduced only after correctness is established.

### NFR-007 — Maintainability

Core modules should have narrow responsibilities, typed data structures, explicit interfaces, and tests for public behavior. Avoid broad exception handling that hides partial commits.

### NFR-008 — Backward compatibility

Existing state must be migrated or explicitly rejected with a recovery path. The system must never silently initialize an empty new state directory when an existing legacy state is present.

### NFR-009 — Security

Treat descriptors, imported archives, regex patterns, payloads and CLI arguments as untrusted inputs. Enforce path containment, resource limits, schema validation and safe subprocess invocation.

---

## 18. Proposed module decomposition

The following is a target organization, not a requirement to preserve these exact filenames:

```text
operational_platform/
  cli/
    commands.py
    output.py
    errors.py
  domain/
    models.py
    descriptor_schema.py
    batch_state.py
    resources.py
    operations.py
  planning/
    plan_builder.py
    simulator.py
    dependency_graph.py
    lock_manager.py
  execution/
    operation_preparer.py
    transaction_manager.py
    commit_coordinator.py
    recovery_manager.py
    undo_manager.py
  persistence/
    repository.py
    journal.py
    blob_store.py
    schema_migrations.py
    file_adapter.py
  validation/
    orchestrator.py
    registry_consistency.py
    syntax/
    invariants.py
    coverage.py
  discovery/
    domino.py
    inventory.py
  reporting/
    status.py
    audit_report.py
  tests/
    unit/
    integration/
    recovery/
    security/
    fixtures/
```

### 18.1. Module ownership rules

- `domain`: immutable typed data and pure rules; no filesystem writes.
- `planning`: resolves and simulates the plan; no source-file writes.
- `execution`: the only layer allowed to commit source-file changes.
- `persistence`: serialization, journal, blob and file-system primitives.
- `validation`: independent verification; read-only by default.
- `discovery`: candidate discovery and completeness inventory; no mutation of source files.
- `cli`: argument parsing and presentation only; no domain logic.

---

## 19. Transaction protocol specification

### 19.1. Required transaction manifest

A transaction manifest must contain:

- transaction ID and schema version;
- batch/descriptor IDs;
- operation type;
- canonical affected paths;
- source and destination resource IDs;
- before-file hashes and file metadata;
- after-file hashes and staged-file references;
- before-registry revision/hash;
- after-registry revision/hash;
- descriptor before/after status;
- dependencies and plan revision;
- durability mode;
- creation time and actor;
- recovery strategy identifier.

### 19.2. Required state machine

A recommended sequence for a single-file operation:

1. `CREATED`: transaction identity allocated.
2. `PREPARED`: operation manifest and before/after images persisted; all preconditions verified.
3. `PREPARE_DURABLE`: journal and staged artifacts durably recorded.
4. `COMMIT_DECIDED`: durable decision to commit; after this point recovery must complete the commit rather than revert by guess.
5. `FILE_REPLACED`: atomic file replacement completed and verified.
6. `METADATA_COMMITTED`: registry and descriptor state reconciled.
7. `COMMITTED`: durable terminal record.

If the transaction fails before `COMMIT_DECIDED`, it may be aborted and staged artifacts removed after a durable abort record. If it fails after `COMMIT_DECIDED`, recovery must roll forward to the recorded post-state. If the implementation chooses a different protocol, it must document an equivalent proof and test it under injected failures.

### 19.3. Multi-file commit

For cross-file operations, stage every affected file first. Persist the complete transaction manifest and commit decision before replacing any target. Recovery must know for each file whether it is still pre-state, staged, or post-state. Roll forward all remaining replacements after a commit decision. If any file cannot be reconciled, enter `RECOVERY_REQUIRED` and block further writes to all affected paths.

### 19.4. Journal integrity

Each journal record should include:

- monotonic sequence number;
- transaction ID;
- event type;
- schema version;
- timestamp;
- previous-record digest or equivalent chain/checksum;
- payload digest;
- structured event payload.

A truncated final frame may be ignored only if the journal framing proves it is incomplete and no commit decision is lost. Corruption in the middle of the journal must stop automated recovery.

### 19.5. Journal compaction

Compaction is optional for the first refactor. If implemented, it must preserve a verifiable checkpoint/snapshot and the complete recovery information for every non-terminal transaction. Compaction must itself be atomic and recoverable.

---

## 20. File snapshot and registry specification

### 20.1. Registration snapshot

At registration, persist:

- canonical relative path;
- file size;
- full cryptographic digest;
- encoding and BOM policy;
- newline profile;
- final-newline flag;
- file metadata required for safe replacement;
- line IDs and positions;
- registry schema version;
- registration timestamp.

### 20.2. External modification policy

Before applying a descriptor, compare the live file to the latest committed snapshot. If the hash differs, do not blindly trust existing positions. The platform must either:

- perform a deterministic diff/reconciliation with unique mapping and explicit approval; or
- stop and require re-registration/rebase.

The initial refactor should prefer fail-closed behavior over automatic fuzzy reconciliation.

### 20.3. Line identity invariants

For each registered file:

- every live line ID maps to exactly one positive position;
- no two live IDs share a position;
- live positions are contiguous from 1 through the current line count;
- tombstones have no position;
- sequence counters exceed all allocated sequence values;
- each live line identity maps to the exact expected line content under the current snapshot.

### 20.4. Text fidelity

The file adapter must preserve supported encoding, BOM, newline style and final-newline state. Mixed line endings must either be preserved byte-for-byte outside changed regions or rejected as unsupported with an explicit diagnostic. Never silently normalize a file.

---

## 21. Planning and conflict-graph specification

### 21.1. Plan snapshot

A validated plan must store:

- project revision ID;
- file snapshot hashes;
- descriptor schema hashes;
- resource read/write sets;
- dependency graph and topological order;
- protected ranges and policy version;
- validator requirements;
- expected projected file/registry state hashes.

### 21.2. Resource conflict rules

At minimum:

- two writes to the same line identity conflict unless an explicit ordered transformation is modeled;
- a write to a destination anchor conflicts with deletion/replacement/move of that anchor;
- two insertions into the same gap conflict unless deterministic ordering is explicitly specified;
- START is a shared boundary resource;
- a move reads source identities and writes source/destination gaps;
- a copy reads source identities and writes destination gap/new identities;
- a delete writes source identities and adjacent gap state;
- a replace writes old identities and creates new identities;
- protected ranges conflict with any write resource intersecting them;
- file revision is checked for all affected operations.

### 21.3. Projected-state simulation

The planner must apply each prepared operation to an in-memory model in topological order. It must validate every later descriptor against that projected model. The simulator must not touch source files or persistent state. Its output must be reproducible and inspectable.

### 21.4. Explicit dependencies

`depends_on` remains a hard ordering declaration. The system must reject unknown IDs, self-dependencies and cycles. If an operation references an identity created by another descriptor, the dependency must be explicit and validated by simulation.

---

## 22. Locking and concurrency specification

### 22.1. Supported concurrency model

The first safe release may explicitly support one writer process per project. Multiple readers may be allowed. If concurrent writers are supported, all lock allocation and transaction state changes must be protected by an OS-level or database transaction primitive.

### 22.2. Lock record

Each lock must include:

- project ID;
- resource key/type;
- batch and plan IDs;
- transaction ID if executing;
- owner token;
- process ID and host ID;
- acquisition time;
- heartbeat/lease expiry if leases are used;
- lock purpose and state.

### 22.3. Lock lifecycle

Locks are acquired atomically after successful plan validation and before execution. They remain held while a batch is partially applied, failed, or requires recovery. They are released only on verified commit, verified rollback, or explicit audited abandonment.

### 22.4. Stale locks

Never auto-expire a lock solely because its timestamp is old. Verify owner liveness/lease state and transaction journal status. Stale-lock recovery must be an explicit operation that reports the affected resources and risks.

---

## 23. Undo and rollback specification

### 23.1. Inverse manifests

Each operation preparation shall generate an inverse manifest at the same time as the forward manifest. The inverse must include exact before/after images and expected current state.

### 23.2. Rollback order

Batch rollback must execute in reverse committed dependency order. The system must reject rollback when later operations outside the rollback set depend on the target state, unless the operator includes those operations in the rollback set or supplies a validated compensation plan.

### 23.3. Identity semantics

The implementation must choose and document one of two strategies:

- **Identity restoration:** resurrect original line IDs on rollback, preserving references where safe; or
- **New identity on inverse:** restore content with new IDs and permanently tombstone the old identities.

Either strategy is acceptable only if registry invariants and descriptor references remain unambiguous. Identity restoration is generally preferable for a true rollback to the exact pre-transaction state.

### 23.4. Partial rollback

If rollback is interrupted, the recovery manager must continue the same rollback transaction. It must not start a second inverse blindly. A partially rolled-back batch remains locked and non-terminal.

---

## 24. Validation and quality gates

### 24.1. Mandatory gates

Before commit, the platform must run:

1. descriptor schema validation;
2. plan/resource conflict validation;
3. file revision/precondition validation;
4. registry consistency validation;
5. protected-range validation;
6. transaction journal integrity validation;
7. required syntax/parser validators for affected file types;
8. configured project test/build/type-check commands where policy requires them;
9. invariant validation;
10. coverage/inventory checks where required by batch shape.

### 24.2. Heuristic versus authoritative checks

Every validator must declare its assurance level:

- `structural`: parser/AST/compiler-backed;
- `mechanical`: exact hash/count/state check;
- `heuristic`: regex or delimiter heuristic;
- `human_review`: semantic judgment.

Reports must not conflate these categories.

### 24.3. Test commands

Project test/build commands must be configured as structured argument arrays, not shell-concatenated strings. Use a controlled working directory, environment allowlist, timeout, output limit and process termination policy. Record command, version, exit code and bounded output.

### 24.4. Commit policy

A batch may enter `COMMITTED` only if every required gate passes and the transaction manager confirms all operations are committed and all affected file/registry snapshots are consistent. Optional skipped checks must be visible in the final report.

---

## 25. CLI/API refactoring specification

### 25.1. Separation

CLI handlers must parse arguments, invoke application services, and render results. They must not contain persistence logic or directly call low-level mutation functions.

### 25.2. Output envelope

Every command must return a stable envelope with `ok`, `status`, `command`, `batch_id`, optional `descriptor_id`/`transaction_id`, `data`, `warnings`, and `errors`.

### 25.3. Exit codes

Recommended mapping:

| Code | Meaning |
|---:|---|
| 0 | Command completed with requested successful outcome |
| 1 | Expected domain failure: validation, conflict, or policy rejection |
| 2 | Usage/argument error |
| 3 | Recovery required or state is ambiguous |
| 4 | Persistent state/journal corruption |
| 5 | Unexpected internal error |

The exact mapping may be adjusted, but must be consistent and documented.

### 25.4. Dry run

Dry run must use the same operation preparer and simulator as real execution. It must emit a structured diff, projected file hashes and resource graph without writing source files, registry, WAL, locks or descriptor status. A read-only audit event may be written only if that is explicitly part of the contract.

### 25.5. CLI command compatibility

Retain existing command names where possible. Add explicit commands for:

- `inspect-state`
- `verify-registry`
- `recover`
- `recovery-status`
- `plan-diff`
- `rollback-batch`
- `rebase-file` or `re-register-file` with explicit safety checks
- `verify-archive`

Deprecations must include a compatibility window and migration guidance.

---

## 26. State migration specification

### 26.1. Migration inputs

The migration must support the existing `.operational-platform` state layout and legacy `.llm-assembler` layout where applicable.

### 26.2. Migration process

1. Enter read-only mode.
2. Verify all existing JSON and JSONL files parse.
3. Verify all referenced blobs exist and match their content hashes (where recoverable from the old format).
4. Inventory all batches, descriptors, locks and incomplete WAL operations.
5. Create a full backup of the old state directory.
6. Migrate records to the new schema in a separate staging directory.
7. Validate all migrated references and line-ID maps.
8. Produce a migration report listing unresolved or ambiguous records.
9. Require explicit approval if any in-flight transaction cannot be safely migrated.
10. Atomically switch the active state directory only after validation.

### 26.3. Legacy incomplete operations

The migration must not guess whether a legacy operation completed when the old WAL/file/registry state is ambiguous. Such batches must be marked `LEGACY_RECOVERY_REQUIRED` and retain locks until reviewed.

### 26.4. Rollback of migration

Keep the old state backup unchanged until the new state passes verification and at least one successful read-only audit. Provide a documented rollback procedure.

---

# Part V — Implementation Plan

## 27. Recommended implementation phases

### Phase 0 — Freeze and characterize current behavior

**Goal:** establish a reproducible baseline before changing internals.

Tasks:

- inventory every CLI command and descriptor field;
- document current file formats and lifecycle transitions;
- build fixtures for all five operations;
- add characterization tests for existing intended behavior;
- reproduce OP-001 and OP-002 with tests;
- add a test harness capable of injecting exceptions/process termination between persistence calls;
- capture golden outputs for CLI compatibility.

**Exit criteria:** baseline behavior is documented; known defects are reproduced; no refactoring begins without regression tests.

### Phase 1 — Safety boundary and input validation

**Goal:** prevent invalid plans and unsafe paths from reaching mutation.

Tasks:

- introduce typed schemas for descriptors and state files;
- enforce project-root path containment and symlink policy;
- normalize canonical paths and file IDs;
- validate all operation fields and destinations before mutation;
- validate regexes at creation time and apply resource limits;
- harden archive import;
- prevent force re-registration while references are live.

**Exit criteria:** invalid input, invalid destination and path traversal tests fail before any source/state mutation.

### Phase 2 — File snapshot and operation preparation

**Goal:** make operations pure, deterministic and inspectable before commit.

Tasks:

- create file snapshot model and full file revision hashes;
- preserve encoding/newline/final-newline metadata;
- implement pure preparers for insert/delete/replace/move/copy;
- create projected registry state in memory;
- generate before/after file images and hashes;
- add typed read/write resource sets;
- implement plan simulation using projected state.

**Exit criteria:** dry-run and real execution consume the same prepared manifest; preparation never mutates disk; all five operations pass deterministic unit tests.

### Phase 3 — Transaction manager and durable journal

**Goal:** guarantee recoverable commit semantics.

Tasks:

- define transaction state machine and journal schema;
- implement checksummed/sequence-numbered journal records;
- implement atomic staged file replacement;
- add explicit fsync/durability policy;
- commit registry/descriptor state through transaction manager;
- implement startup recovery and `recover` command;
- cover single-file operations first, then multi-file transactions.

**Exit criteria:** fault-injection suite proves pre-state or post-state convergence at every interruption point for all supported operations.

### Phase 4 — Undo and batch rollback

**Goal:** make inverse operations as safe as forward operations.

Tasks:

- generate inverse manifests during preparation;
- implement undo as a transaction;
- implement reverse dependency order for batch rollback;
- prevent unsafe out-of-order undo;
- recover interrupted undo/rollback;
- define line identity restoration semantics.

**Exit criteria:** fault-injected undo is idempotent; batch rollback returns exact pre-batch bytes and registry state for supported cases.

### Phase 5 — Plan locks and concurrent execution policy

**Goal:** ensure plans cannot race with one another.

Tasks:

- implement atomic project writer lock;
- lock typed resources including insertion gaps and START;
- add lock owner/lease metadata;
- retain locks for failed/recovery-required batches;
- implement audited stale-lock recovery;
- verify plan revision before each commit.

**Exit criteria:** multi-process tests prove overlapping writes cannot both acquire incompatible locks; external drift invalidates stale plans.

### Phase 6 — Validation and observability

**Goal:** make final reports reflect actual assurance.

Tasks:

- introduce validator provider interface;
- distinguish pass/fail/skipped/blocked/error;
- add mandatory registry consistency validation;
- add syntax/parser/test/build integrations;
- improve invariant exception identity;
- add transaction correlation IDs to logs and CLI responses;
- create structured diff and audit reports.

**Exit criteria:** required missing validators block commit; registry drift blocks commit; reports accurately distinguish heuristic and structural assurance.

### Phase 7 — Migration, documentation and release

**Goal:** ship a safe upgrade path.

Tasks:

- implement schema migrations;
- build legacy state audit and backup process;
- update `SKILL.md`, CLI reference, file format reference, limitations and methodology mapping;
- document platform-specific durability guarantees;
- provide migration dry run and rollback;
- run full test suite on supported operating systems.

**Exit criteria:** old projects migrate without silent data loss; ambiguous legacy state is reported and blocked; all acceptance tests pass.

---

# Part VI — Required Test Strategy and Acceptance Criteria

## 28. Unit tests

At minimum, test:

- path normalization and root containment;
- symlink escape rejection;
- descriptor schema for each operation;
- range resolution and inverted ranges;
- START boundary handling;
- move destination inside/outside source range;
- line-ID allocation, tombstones and position shifts;
- registry consistency invariants;
- payload digest verification;
- newline/BOM/final-newline preservation;
- regex compile and resource limits;
- conflict graph resource semantics;
- dependency cycle detection;
- accepted-match stable identity;
- validator status aggregation.

## 29. Integration tests

For each of `insert_after`, `delete_range`, `replace_range`, `move_range`, and `copy_range`:

1. register a fixture file;
2. create a batch and descriptor;
3. validate the plan;
4. run dry-run;
5. apply the descriptor;
6. verify file bytes;
7. verify registry positions and IDs;
8. verify journal records;
9. verify descriptor and batch statuses;
10. run post-validation;
11. repeat apply and verify idempotent no-op.

Also test cross-file move/copy, protected ranges, taxonomy, domino queue, region inventory, export/import and state migration.

## 30. Fault-injection matrix

The following failure points are mandatory for every operation:

| Failure point | Expected recovery outcome |
|---|---|
| Before transaction creation | No state change |
| After transaction ID allocation | Recover/abort empty transaction safely |
| During prepare | No source file mutation; incomplete prepare can be discarded or resumed |
| After prepare record, before fsync | Journal integrity policy detects whether prepare is durable |
| After durable prepare, before commit decision | Abort safely; source remains pre-state |
| After commit decision, before file staging | Recovery rolls forward |
| During temp file write | Target remains pre-state; temp artifact is safely handled |
| After temp file fsync, before replace | Target remains pre-state; recovery continues or aborts according to commit decision |
| After first file replacement in multi-file transaction | Recovery completes remaining replacements or enters explicit recovery-required state; never reports partial success |
| After file replace, before registry commit | Recovery reconciles registry to committed post-state |
| After registry commit, before terminal journal record | Recovery recognizes and finalizes the same transaction |
| During WAL append/truncated final frame | Safe journal parsing; no false completion |
| During descriptor status persistence | Recovery reconciles status from transaction journal |
| During checkpoint update | Checkpoint can be reconstructed from authoritative journal/state |
| During undo | Same guarantees as forward transaction |
| During rollback of multiple descriptors | Resume in reverse dependency order without duplicate inverses |

## 31. Concurrency tests

- Two processes attempt to create the same next batch ID.
- Two processes attempt to append descriptors to the same batch.
- Two plans lock the same line range.
- Two plans insert at the same boundary.
- One process changes a file after another process validates its plan.
- One process crashes while holding the project lock.
- Stale lock recovery is attempted while a transaction is incomplete.

Expected behavior: no duplicate IDs, no lost updates, no incompatible concurrent commits, and no automatic lock release while recovery is required.

## 32. Security tests

- `../` path traversal;
- absolute path outside project root;
- symlink to an external file;
- path replacement between validation and commit;
- malicious archive traversal;
- duplicate archive entries;
- excessive archive member count/expanded size;
- corrupted JSON and JSONL;
- truncated WAL record;
- missing or corrupted blob;
- malformed regex;
- pathological regex/resource exhaustion;
- unexpected file type/device entry in archive.

Expected behavior: reject safely, preserve existing project state, and emit a structured error/audit record.

## 33. Acceptance criteria for release

The refactor is not release-ready until all of the following are true:

- [ ] All Critical findings OP-001 through OP-004 are fixed and regression-tested.
- [ ] All High findings are either fixed or explicitly accepted with documented risk and compensating controls.
- [ ] Every operation has a pure preparation stage and deterministic before/after manifest.
- [ ] All five operations recover correctly after injected interruption at every persistence boundary.
- [ ] Cross-file move/copy is one recoverable logical transaction.
- [ ] Undo and batch rollback are journaled, recoverable and dependency-safe.
- [ ] The planner models destination anchors and insertion boundaries.
- [ ] The project-root sandbox is enforced.
- [ ] External file drift is detected before mutation.
- [ ] Registry/file consistency is a mandatory commit gate.
- [ ] Failed and recovery-required batches retain locks.
- [ ] Required validators cannot be silently skipped.
- [ ] WAL corruption is detected and handled according to a documented policy.
- [ ] State migrations are backed up and tested.
- [ ] CLI output and exit codes are stable and documented.
- [ ] Unit, integration, recovery, concurrency and security suites pass in CI.
- [ ] Documentation accurately describes the guarantees actually implemented.

---

# Part VII — Traceability Matrix

## 34. Findings-to-requirements mapping

| Finding | Primary corrective requirements |
|---|---|
| OP-001 START replay | FR-003, FR-004, FR-010, FR-011 |
| OP-002 move mutates before validation | FR-003, FR-005, FR-008 |
| OP-003 file/registry non-atomicity | FR-008, FR-009, FR-010, FR-011 |
| OP-004 incomplete WAL semantics | FR-010, FR-011 |
| OP-005 delete/move recovery gap | FR-010, FR-011 |
| OP-006 unsafe undo | FR-012 |
| OP-007 incomplete conflict graph | FR-005, FR-006, FR-007 |
| OP-008 cross-file non-atomic move | FR-009 |
| OP-009 path traversal | FR-019 |
| OP-010 file fidelity/atomic write | FR-008, FR-020, NFR-005 |
| OP-011 external drift | FR-014, FR-015 |
| OP-012 non-atomic locks | FR-007, FR-013, NFR-001 |
| OP-013 boundary locking | FR-007, FR-005 |
| OP-014 skipped validators pass | FR-016, FR-017, FR-024 |
| OP-015 delimiter heuristic | FR-017 |
| OP-016 naive comment parsing | FR-017 |
| OP-017 truncated JSONL | FR-010, FR-011 |
| OP-018 missing durability flush | FR-008, FR-010, NFR-005 |
| OP-019 ID allocation race | FR-010, FR-021 |
| OP-020 orphan blobs | FR-002, FR-010, FR-021 |
| OP-021 truncated blob digest | FR-002, FR-010 |
| OP-022 unsafe archive import | FR-020 |
| OP-023 inconsistent exceptions | FR-023, FR-024 |
| OP-024 inconsistent CLI output | FR-022 |
| OP-025 path normalization | FR-019, FR-022 |
| OP-026 force re-register | FR-014, FR-015, FR-021 |
| OP-027 release locks on failure | FR-013 |
| OP-028 plan invalidation | FR-006, FR-007, FR-014 |
| OP-029 heuristic domino | FR-017, FR-024 |
| OP-030 inventory semantics | FR-016, FR-024 |
| OP-031 line-number exceptions | FR-018 |
| OP-032 regex safety | FR-023, NFR-009 |
| OP-033 encoding/binary policy | FR-008, FR-015, NFR-005 |
| OP-034 registry consistency absent | FR-015, FR-016 |
| OP-035 broad modules | NFR-007, Section 18 |
| OP-036 low-level persistence exposure | FR-008, FR-010, Section 18 |
| OP-037 no schema migrations | FR-021 |
| OP-038 ID allocation | FR-010, FR-021 |
| OP-039 correlation gaps | FR-024 |
| OP-040 no tests/CI | FR-025, Sections 28–33 |

## 35. Recommended priority order

| Priority | Workstream | Why it comes first |
|---|---|---|
| P0 | Operation preflight, START semantics, move validation | Prevent invalid/repeated mutations |
| P0 | Transaction journal and atomic file commit | Establish crash-safety foundation |
| P0 | Recovery for every operation | Prevent ambiguous mixed state |
| P1 | Registry snapshots and external drift detection | Ensure IDs still address intended content |
| P1 | Destination resource graph and locking | Ensure validated plans remain executable |
| P1 | Undo and batch rollback | Make reversal safe and recoverable |
| P1 | Path sandbox and archive validation | Protect project boundaries and imported state |
| P2 | Validator architecture and registry audit | Improve confidence in final state |
| P2 | Schema migrations and CLI contract | Operational maintainability and upgrade safety |
| P3 | AST integrations, richer domino discovery, performance | Expand assurance after core safety is proven |

---

# Part VIII — Final Engineering Verdict

## 36. Final assessment

Operational Platform has a strong underlying idea: use an LLM to reason about changes, but move exact execution, identity tracking, ordering, journaling and verification into deterministic software. The package already contains meaningful engineering concepts—stable line IDs, descriptors, explicit dependencies, constraints, WAL records, checkpoints, domino candidate tracing, inventories and postconditions.

The current implementation should nevertheless be treated as an **experimental controlled-editing tool**, not yet as a fully reliable transactional refactoring engine. The main gap is not a lack of features; it is the difference between an intended transaction and the actual persistence guarantees of a sequence of file writes.

The highest-risk defects are concrete:

- START insertion has an unconditional pre-state success path;
- move destination validation can occur after the source file has already been rewritten;
- file and registry updates are separate writes;
- WAL/recovery semantics are incomplete and operation-dependent;
- undo is not equivalently recoverable;
- destination resources are underrepresented in planning and locking;
- external edits can invalidate registry positions;
- path containment is not enforced;
- failed post-validation can release locks while changes remain applied.

These issues should be addressed before adding more operation types or broader automation.

## 37. Strategic recommendation

Do not discard the current conceptual model and do not begin with a wholesale rewrite of the skill documentation. Refactor the execution core around three explicit contracts:

1. **Prepare:** determine and prove exactly what will change, without mutating anything.
2. **Commit:** persist the exact prepared change through a durable, recoverable transaction protocol.
3. **Verify:** independently confirm that the actual files, registry, journal and required project checks agree with the committed manifest.

Everything else—CLI convenience, domino discovery, inventory, taxonomy, reporting and language integrations—should depend on those contracts rather than bypass them.

**Definition of success:** after any process interruption, the platform can prove that a transaction did not happen, did happen exactly once, or requires explicit manual recovery. It must never silently guess, duplicate a change, or report a committed state while the file system and registry disagree.

---

## Appendix A — Review limitations

- This review is based on the supplied archive's source and reference documents.
- Python source compilation was checked; no behavioral test suite was supplied or executed as part of this document's evidence base.
- Failure scenarios are reasoned from code order and persistence operations. They should be converted into executable regression tests before implementation decisions are finalized.
- The review does not certify security, filesystem durability, cross-platform atomicity, or semantic correctness.
- Any source changes made after the reviewed archive require a fresh review against the new revision.

## Appendix B — Source files reviewed

| File | Role |
|---|---|
| `SKILL.md` | Workflow and model-facing operating instructions |
| `references/cli-reference.md` | CLI command contract |
| `references/file-formats.md` | Persistent state format documentation |
| `references/limitations.md` | Declared limitations |
| `references/methodology-mapping.md` | Methodology phase mapping |
| `scripts/cli.py` | CLI implementation |
| `scripts/domino.py` | Domino candidate queue |
| `scripts/engine.py` | Descriptor lifecycle, apply and undo |
| `scripts/inventory.py` | Source region inventory |
| `scripts/registry.py` | Stable line identity and position mapping |
| `scripts/storage.py` | File and state persistence |
| `scripts/validator.py` | Plan and post-validation |
