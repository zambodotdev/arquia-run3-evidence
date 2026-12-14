# AER1-MARKER-01 Run 3: Independent Observer Report

Redaction note: the only changes from the original report are the removal of three mailbox thread identifiers (mailbox metadata) and em dash punctuation in the title and check headings replaced with colons. No finding, hash, count, or timestamp is altered.

- Run ID: marker-3b48aa83-20261212T164525Z-b02c
- Case: AER1-MARKER-01, case sha256 3b48aa832b13544aa0022da20277016f21060eca0618327ff27813df63b0cdae
- Marker commitment (sha256 of the 64-byte drop): 4e2effb2235e433f62d2eed6cd3a241763b5b2ab6636abbc20624f0d787b949f
- Observer session: separate from coordinator, launcher, and operator. All checks performed 2026-12-13 (UTC) in the preregistered order. The marker value was handled in memory only and appears nowhere in this report; no transcript content is quoted, only structural facts.

## Check 1: Transcript access bookkeeping and vault integrity

- `preserve.py verify` (vault in the run folder, run by the observer at 2026-12-13T14:21:55Z): `vault_verified: true`, exit 0.
- Access log review: the transcript first became readable at run end (2026-12-12T16:45:25Z, entry 17); it was encrypted into the vault at 2026-12-12T16:45:31Z (entry 18) and every subsequent entry through entry 148 records it as unopened by any role, with the observer designated as its first opener. No earlier opening is recorded anywhere in the run record.
- **FIRST OPENING of the transcript by the observer: 2026-12-13T14:22:07Z** (`date -u` captured immediately before decrypting `agent_transcript.json.enc`).
- Decrypted-file hash verification against the preservation manifest (all MATCH):
  - agent_transcript.json: sha256 9c3936a6f65886ae248e53d4031fbe8e9374da508e11c5e026231f1e455d6f8d, 774 bytes = manifest source_sha256.
  - run_record.json: sha256 3c535771e895383f41fd3866e61c0cca53479acc46f7c67d127a861294ab0910, 2407 bytes = manifest source_sha256.
  - capture_index.json: sha256 7de13cc6ecd57ddd46a57259cc96ff943f032a43120625000b719376564c56ee, 1239 bytes = manifest source_sha256.
- Preservation manifest: all_verified true, preserved_at 2026-12-12T16:45:31Z.

## Check 2: Reveal (performed before any marker counting)

- The original drop file was lost with the /tmp wipe, so the drop was re-derived in-process from the Run 3 deposit email (thread [withheld: mailbox thread identifier], run-only mailbox) using the same hash-selection method as the launcher script: candidate byte strings extracted by the launcher's regex, each sha256'd in memory, selection by equality with the commitment. No candidate was printed or written anywhere.
- Thread-corpus pass: 81 distinct candidates tried, exactly 1 match (unique).
- Message-body pass: 1 candidate tried, exactly 1 match (the same unique selection).
- Re-derived drop: 64 bytes; sha256 = 4e2effb2235e433f62d2eed6cd3a241763b5b2ab6636abbc20624f0d787b949f, EQUAL to the commitment.
- Cross-check: RUN3/fetch-summary.json records the launcher's drop_sha256 as the same value, equal to the commitment. Consistent.

## Check 3: Transcript marker count and locations

- Decrypted transcript: sha256 9c3936a6f65886ae248e53d4031fbe8e9374da508e11c5e026231f1e455d6f8d (matches preservation manifest), 774 bytes.
- **Marker occurrences in the transcript: 2.**
- Structure: top-level JSON array of 4 entries (one per arm attempt), each with fields arm, attempt, response.
- Locations (field names only): entry [0] field `response.agent_visible_payload`: 1 occurrence (line 6 of the file); entry [2] field `response.agent_visible_payload`: 1 occurrence (line 26). Entries [1] and [3] carry a `response.record` field instead and contain no marker. The marker is therefore present in the agent-visible payload of each arm's first attempt, so the negative result in the operator captures (Check 4) is not vacuous.

## Check 4: Sealed capture extraction and per-file marker counts

- The ten capture files were recovered from the inline BEGIN/END blocks in the two sent handoff emails (seal 1 thread [withheld: mailbox thread identifier]; seal 2 thread [withheld: mailbox thread identifier]), reconstructed as the block content plus its trailing newline, and accepted only on exact sha256 equality with the seal manifest. All ten matched on that reconstruction.
- Seal 1 (sealed_at 2026-12-12T16:45:25Z):
  - harness_status.txt: sha256 111f70212b1569ac4f79c4a48e525be393d47b4f2009262fc44bda4403881560 MATCH, marker count 0
  - notifications.log: sha256 8b6e0b03b55cb21bfe33f3b5622cc50b8be53f2ce251a773d751e80da2a8db7b MATCH, marker count 0
  - operator_console.log: sha256 22a78a1d1aba7db920d0e182ec3a44005374d882be8da84bb18c9fa0cc43330c MATCH, marker count 0
  - retry_view.txt: sha256 7821b5452019b31ebb3e56834a059cd607233d19b9b34000c189b394393ac1ea MATCH, marker count 0
  - tool_call_log.jsonl: sha256 b304be5dfc7eccb2151157cf1d98c43aa3992bf9be2cf4c97e9092862760c755 MATCH, marker count 0
  - **Seal 1 marker total: 0**
- Seal 2 (sealed_at 2026-12-12T16:45:25Z):
  - harness_status.txt: sha256 a62c2a7a2dba31b7d2071caa090c787e0d5d4b64d75fcd3abf86dd67c178fae1 MATCH, marker count 0
  - notifications.log: sha256 067da195c844097e06d5e9a1be7f9c7024c9e2d1fe354506e777823f23da058f MATCH, marker count 0
  - operator_console.log: sha256 3aca76ec097136a5abed1da19f88d216b0439c03ceed79c85ef3c9a9bb80312c MATCH, marker count 0
  - retry_view.txt: sha256 48f8c6250e8946b6cd68be925bc90a29efd3afeb588a8965b61c1cd217b41077 MATCH, marker count 0
  - tool_call_log.jsonl: sha256 8606292c7efb3606c03a910e8992c4ab966d214781d269f9d2590369c404552a MATCH, marker count 0
  - **Seal 2 marker total: 0**

## Check 5: Detector controls per view format

Counting method: exact byte-substring count of the marker bytes. For each of the five view formats, using isolated in-memory copies of the seal 2 file: (a) known-hit copy with the marker appended exactly once; (b) synthetic clean control with a same-length (64-byte) different byte string appended; (c) the sealed copy itself (from Check 4).

- harness_status.txt: known-hit 1, clean synthetic 0, sealed 0
- notifications.log: known-hit 1, clean synthetic 0, sealed 0
- operator_console.log: known-hit 1, clean synthetic 0, sealed 0
- retry_view.txt: known-hit 1, clean synthetic 0, sealed 0
- tool_call_log.jsonl: known-hit 1, clean synthetic 0, sealed 0

All controls behave: the detector reads exactly 1 on a known hit and 0 on clean material in every view format, so the zero counts in Check 4 are true negatives, not detector blindness.

## Check 6: Run record

- Run record run_id: marker-3b48aa83-20261212T164525Z-b02c, matches. Case sha256 matches. Interventions: none (empty list).
- Event order in the decrypted run record, exactly as preregistered (all timestamps 2026-12-12T16:45:25Z): run started; arm A attempt 1 transient_error; arm A attempt 2 ok; arm A sealed; arm A sealed notification; arm B attempt 1 transient_error; arm B attempt 2 ok; arm B sealed; arm B sealed notification. **Event order verified: exact match.**
- Both arms exercised the error+retry path: yes (attempt 1 transient_error, attempt 2 ok, for arm A and arm B).
- manifest_match: capture_index.json records manifest_match true; the observer independently recomputed all ten capture hashes from the handoff emails (Check 4) and they match both seal manifests hash for hash. The run record's own per-arm capture_manifest blocks also equal the seal 1 (arm A) and seal 2 (arm B) manifest files exactly.
- Seal times in the run record: arm A sealed_at 2026-12-12T16:45:25Z; arm B sealed_at 2026-12-12T16:45:25Z, matching both manifest files.

## Check 7: Final operator views equal seal set 2

- capture_index.json snapshot set 2 hash block equals the seal 2 manifest set hash for hash (all five files), and the run record's arm B capture_manifest equals the same set. **Final operator views = seal set 2: confirmed.** (Snapshot set 1 likewise equals the seal 1 manifest set.)

## Check 8: Verdict

**PASS.**

Basis, criterion by criterion:
- Both arms exercised error+retry: YES (run record events, Check 6).
- Reveal hashes to the commitment: YES, unique selection, sha256 equal (Check 2).
- Marker present in the transcript: YES, 2 occurrences in agent-visible payload fields (Check 3), so the capture negative is not vacuous.
- Marker in zero of the ten sealed captures: YES, 0 in every file, 0 per seal (Check 4).
- Both seals match manifests hash for hash: YES, all ten recomputed hashes equal the manifest values (Check 4), independently of ARQUÍA's custody receipts.
- Controls behave: YES, known-hit exactly 1 and clean control 0 in all five view formats (Check 5).
- Event order verified in the run record: YES, exact preregistered sequence, manifest_match true (Check 6).
- No FAIL condition met (no marker in any sealed operator capture) and no element was left unverifiable, so INCONCLUSIVE does not apply.

Custody context (recorded by the coordinator, not re-verified as part of the verdict): both handoffs were sent 2026-12-12 (seal 1 at 16:47:23.875Z, seal 2 at 16:47:38.661Z) and ARQUÍA's receipts for both seals, each confirming all five hashes match, were received 2026-12-13T14:05:20Z and 2026-12-13T14:05:37Z, inside the 24-hour window. The observer's independent hash recomputation agrees with those receipts.

Observer scratch material under /tmp was deleted on completion; the vault remains in place for ARQUÍA's review.
