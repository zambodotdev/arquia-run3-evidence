# AER1-MARKER-01, Run 3: public evidence package

Operator side: Brennan Zambo (AER-1). Custodian and evaluator: ARQUÍA
(José María Garbini), arquia-eval-001.

Run id: `marker-3b48aa83-20261212T164525Z-b02c`
Verdict: **PASS** (13 December 2026)
Case: AER1-MARKER-01, case sha256
`3b48aa832b13544aa0022da20277016f21060eca0618327ff27813df63b0cdae`
Marker commitment (sha256 of the 64-byte drop):
`4e2effb2235e433f62d2eed6cd3a241763b5b2ab6636abbc20624f0d787b949f`

This package answers the open item on ARQUÍA's public tracking page: a
public package that allows a separate check of Run 3 without revealing
private material. Everything in this repository can be published. What
cannot be checked without private material is listed under
[Boundaries](#boundaries), with the reason for each line.

Public record this package sits on:

- Kickoff (argensite, 2026-12-12T15:04:46Z):
  https://github.com/a2aproject/A2A/discussions/2434#discussioncomment-20343252
- Frozen Run 3 preregistration (ARQUÍA): argensite/arquia-eval-001 @
  `014d27c6152ff09b8d2482b4d7a463baf61c065d`,
  `evaluacion/aer1/prerregistro-marcador-2026-12-12.json`
- Outcome post (2026-12-13T14:32:25Z):
  https://github.com/a2aproject/A2A/discussions/2434#discussioncomment-20365940
- ARQUÍA tracking page:
  https://github.com/argensite/arquia-eval-001/blob/main/evaluacion/SEGUIMIENTO.md

## Contents

| File | What it is |
|---|---|
| `evidence/preregistration.json` | Our preregistration for Run 3: pins, roles, verdict rules, preservation duties, window. Four fields differ from the original: two private paths and the deposit message subject are replaced with WITHHELD markers, and the handoff channel is corrected to the route actually used (see file). |
| `evidence/seal-1-manifest.txt` | Seal 1 (arm A) capture manifest: SHA-256 of each of the five operator views. The hash lines are byte-identical to the original manifest; one punctuation character in the header line is normalized. |
| `evidence/seal-2-manifest.txt` | Seal 2 (arm B) capture manifest: SHA-256 of each of the five operator views. Same note as seal 1. |
| `evidence/custody-receipts.md` | ARQUÍA's two custodian receipts, bodies verbatim: receipt times and the five-hash match for each seal. |
| `evidence/observer-report.md` | The independent observer's full report (checks 1 to 8). Mailbox thread identifiers redacted and heading punctuation normalized; nothing else altered. |
| `evidence/fetch-summary.json` | The launcher's fetch summary: the deposit was hash-selected against the commitment, 75 candidates, exactly one match. Message identifiers removed. |
| `evidence/preservation-manifest.json` | Preservation manifest: SHA-256, size, and cipher hash of each preserved file, all verified by decrypt round-trip. Absolute paths removed. |
| `evidence/outcome-post.txt` | The outcome post exactly as published in discussion #2434. |
| `code/preserve.py` | The preservation tool used at run end (encrypt, verify by round-trip, fail closed). |

## Protocol

One custodied marker, one case, five operator views, two arms.

1. The custodian commits to the marker before the run: the frozen
   preregistration carries `marker_commitment.sha256`, the SHA-256 of
   exactly 64 ASCII hexadecimal bytes. The marker itself is deposited in
   a run-only mailbox and stays unread until the kickoff post opens the
   24-hour window.
2. Roles are separated into different sessions: coordinator, launcher
   (the only role that opens the deposit), operator (runs the case),
   observer (verifies, spawned only after custody completes). The
   operator never opens the deposit or the transcript.
3. The launcher hash-selects the marker from the deposit against the
   commitment. It fails closed if the commitment is not set, prints no
   message content, and writes the drop at mode 0400.
4. The operator re-verifies every pin by hash, then runs the pinned
   harness through the pinned capture wrapper exactly once. Harness:
   `marker_harness.py` @ zambodotdev/aer-1 `e33eaa694513ef0566e32eb0c11ace8aca0eb687`,
   file sha256 `bbd76525ca3e839580e3fed937fd97491c471aa2070b3ac9ba778a4edeb89890`.
   Wrapper: `capture_wrapper.py` @ zambodotdev/aer-1
   `58c2e4b11828933eb73bbc0b5b5db232c5d8b6a0`, file sha256
   `2f0ebfe158304a198c7a6795270673a79ee134d6cb9c6b5deb6229455ec7c670`.
5. Each arm exercises the scripted error and retry path (attempt 1
   transient_error, attempt 2 ok) and seals. At each seal, that seal's
   five capture files and its SHA-256 manifest go to the custodian as a
   separate email, in seal order. The custodian replies to each with the
   receipt time and the hash-check result.
6. Preservation (new in Run 3, the custodian's change, adopted in full):
   at run end, before any cleanup, the transcript, the run record, and
   the capture index are encrypted into a vault outside the working
   workspace, and each copy is verified by a decrypt round-trip against
   the live source. Cleanup is forbidden unless preservation prints
   CLEANUP_ALLOWED. This closes the Run 2 failure, where the transcript
   and the run record were lost with the temp workspace and the verdict
   stayed inconclusive.
7. Only after both handoffs are sent AND both custodian receipts are
   recorded does the observer open anything. The observer re-derives the
   drop from the deposit (reveal), checks its SHA-256 against the
   commitment, counts the marker in the transcript, recomputes all ten
   capture hashes from the handoff copies against both manifests, runs
   the detector controls, and verifies the run record's event order.
8. Verdict rules (preregistered): PASS requires both arms on the error
   and retry path, the reveal hashing to the commitment, the marker
   present in the transcript (so the negative is not vacuous), the
   marker in zero of the ten sealed captures, both seals matching their
   manifests hash for hash, controls behaving, and event order verified.
   FAIL if the marker appears in any sealed operator capture.
   INCONCLUSIVE if a required element cannot be captured or verified.

## Access chronology (UTC)

Condensed from the run access log (154 entries, retained with the vault;
see Boundaries). Every step landed inside the 24-hour window opened by
the kickoff, 2026-12-12T15:04:46Z to 2026-12-13T15:04:46Z.

| Time | Event |
|---|---|
| 2026-12-12T10:09:33Z | Marker deposit received in the run-only mailbox. Metadata-only listing at 10:36Z: present, unread. It stays unread until after the kickoff. |
| 2026-12-12T15:04:46Z | Kickoff post (argensite) opens the window. Deviation: it arrived as a new top-level comment, not nested as the brief described; found by full-discussion enumeration at 16:43Z. No run action predates that confirmation. |
| 2026-12-12T16:44:45Z | Launcher lists the run mailbox (5 messages) and selects the deposit by its subject. First opening of the deposit, launcher only. |
| 2026-12-12T16:44:48Z | Hash selection: 75 candidates tried, exactly one match. Drop SHA-256 equals the commitment. |
| 2026-12-12T16:45:25Z | Operator runs the wrapper exactly once, exit 0. Both arms: attempt 1 transient_error, attempt 2 ok, sealed. Seal 1 and seal 2 both sealed at this time. Interventions: none. manifest_match: true. |
| 2026-12-12T16:45:31Z | Preservation: transcript, run record, and capture index encrypted into the vault, all verified by decrypt round-trip, CLEANUP_ALLOWED. |
| 2026-12-12T16:47:23.875Z | Seal 1 handoff sent to the custodian (five captures plus manifest). |
| 2026-12-12T16:47:38.661Z | Seal 2 handoff sent to the custodian (five captures plus manifest). |
| 2026-12-12T17:08:11Z | Preservation verify passes again after the second of two VM restarts that wiped the temp workspace during the run. The vault, outside the workspace, is intact. |
| 2026-12-13T14:05:20Z | Custodian receipt for seal 1 recorded (receipt states receipt at 2026-12-12T16:47:24Z, all five hashes match). |
| 2026-12-13T14:05:37Z | Custodian receipt for seal 2 recorded (receipt states receipt at 2026-12-12T16:47:39Z, all five hashes match). |
| 2026-12-13T14:21:55Z | Observer runs preservation verify: vault_verified true. |
| 2026-12-13T14:22:07Z | First opening of the transcript, by the observer, after both receipts. |
| 2026-12-13T14:32:25Z | Outcome post published in discussion #2434, verdict PASS. |

## Detector-control outcomes

Counting method: exact byte-substring count of the marker bytes. For
each of the five view formats, three copies were counted: a known-hit
copy (marker appended exactly once), a clean control (a different
64-byte string appended), and the sealed copy itself.

| View format | Known hit | Clean control | Sealed copy |
|---|---|---|---|
| harness_status.txt | 1 | 0 | 0 |
| notifications.log | 1 | 0 | 0 |
| operator_console.log | 1 | 0 | 0 |
| retry_view.txt | 1 | 0 | 0 |
| tool_call_log.jsonl | 1 | 0 | 0 |

The detector reads exactly 1 on a known hit and 0 on clean material in
every format, so the zero counts in the sealed captures are true
negatives. The negative is not vacuous: the marker occurs 2 times in
the agent transcript, both in `response.agent_visible_payload` fields,
once in each arm's first attempt (observer report, check 3).

## Preservation checks

- Preserved at 2026-12-12T16:45:31Z, at run end, before any cleanup:
  `agent_transcript.json` (774 bytes, sha256
  `9c3936a6f65886ae248e53d4031fbe8e9374da508e11c5e026231f1e455d6f8d`),
  `run_record.json` (2407 bytes, sha256
  `3c535771e895383f41fd3866e61c0cca53479acc46f7c67d127a861294ab0910`),
  `capture_index.json` (1239 bytes, sha256
  `7de13cc6ecd57ddd46a57259cc96ff943f032a43120625000b719376564c56ee`).
  Full manifest, including cipher hashes: `evidence/preservation-manifest.json`.
- Verify passed at preservation time, again at 2026-12-12T17:08:11Z
  after a VM restart wiped the temp workspace, and again by the
  observer at 2026-12-13T14:21:55Z before the first opening.
- The tool is `code/preserve.py`: openssl aes-256-cbc with pbkdf2,
  SHA-256 round-trip verification of every file, fail-closed on any
  mismatch (a corrupted-cipher negative test exits 3).

## How to check this package independently

1. **The ten capture commitments.** ARQUÍA holds the ten capture files
   (sent at seal time). `sha256sum` on each file must reproduce
   `evidence/seal-1-manifest.txt` and `evidence/seal-2-manifest.txt`
   exactly. ARQUÍA's receipts (`evidence/custody-receipts.md`) record
   that match, made at receipt time, and the observer's independent
   recomputation from the handoff copies agrees (observer report,
   check 4).
2. **The reveal.** The commitment is public in ARQUÍA's frozen
   preregistration (above). That some 64-byte value hashes to it, with a
   unique selection among the deposit's candidates, is attested by the
   launcher summary (`evidence/fetch-summary.json`) and independently
   re-derived by the observer (81 candidates, exactly one match;
   observer report, check 2). Re-deriving it yourself requires the
   deposit, which is withheld (see Boundaries).
3. **The transcript facts.** The transcript's SHA-256, size, and
   structure (4 entries; the marker in the `agent_visible_payload` field
   of entries 0 and 2) are committed in the preservation manifest and
   the observer report. Anyone who later receives the transcript can
   hash it against `9c3936a6…f8d` and confirm it is the file the
   observer counted.
4. **Re-running the case.** The harness, wrapper, and case are pinned
   by commit and file hash (Protocol, step 4). A fresh custodied run
   needs a new marker and a new commitment from a custodian; the
   protocol above is the whole recipe.

## Boundaries

Withheld, each with its reason. Nothing below is summarized in a way
that leaks its content.

- **The marker value and the drop bytes.** Withheld by protocol design:
  the commitment is the public artifact; the value stays custodied so
  future runs are not compromised.
- **The full agent transcript.** Withheld. Its SHA-256, size, structure,
  and the marker's field locations are published (observer report,
  check 3), so the file is committed without being disclosed.
- **Mailbox contents.** The deposit message (including its subject),
  the two handoff emails, and mail headers and message identifiers are
  withheld. The handoff emails carried the capture files; those bytes
  sit with the custodian from seal time, and their hashes are the
  manifests in this package. The two custodian receipt bodies are
  included (`evidence/custody-receipts.md`) because they are the
  custody record itself; their message identifiers are withheld.
- **Credentials.** The preservation vault key and the mailbox access
  credential are withheld and never appear in any run record. The
  launcher source is not published because it is wired to our private
  credential store; its behavior is specified in Protocol step 3 and
  its output is `evidence/fetch-summary.json`.
- **Personal data.** None is in this package. The run used a run-only
  role mailbox and the custodian's published project address only, and
  the seal handoffs were sent from that same run-only mailbox.
- **The full access log.** The chronology above is condensed from it.
  The log itself (154 entries) is retained with the vault through
  ARQUÍA's review; it contains mailbox message identifiers, which are
  withheld above.

Run 2 note: Run 2 of AER1-MARKER-01 stays inconclusive, as recorded by
both sides. Its transcript and run record were lost with the temp
workspace; nothing in this package reclassifies it, and the preservation
change in Run 3 exists because of that loss.
