---
id: TLS-152
team: tools
owner_team: balance
title: A collected simulator job keeps its settings file, and the manifest sets the jobs side by side
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: what QA, the reviewers and the three leads found
evidence: agents/results/audit-dec30/audit/leads.json, balance: BAL-F4 and BAL-O3 (partly: the verifier's corrections), BAL-F6
depends_on: TLS-134
paths: agents/orchestrator/aggregate.py, agents/orchestrator/tests/test_aggregate.py
assignee: coder-73
reviewer: code-reviewer
tests: python3 -m unittest agents/orchestrator/tests/test_aggregate.py; python3 agents/orchestrator/aggregate.py r4 --check
tokens: 0
---

## What
`sim.py` writes a settings file beside its results. The collection from a machine's branch (TLS-111) takes the
results and leaves that file, so a collected run loses its expanded settings and the hash of its seeds. Nothing
sets two jobs' configurations side by side.

## Expected outcome
Every collected table can be told apart by ROM and configuration and fought again from its settings.

## Proposed change
The collection also takes the settings file beside each result file; the manifest lists each simulator job's
configuration hash and ROM; `--check` reports jobs of one lever setting that differ in configuration or ROM (not
jobs of different settings, which differ on purpose).

## Accepted when
- A test with made-up branches: the settings file arrives, the manifest lists hash and ROM, and two jobs of one
  setting with different ROMs are a GAP.
- `python3 agents/orchestrator/aggregate.py r4 --check` prints what it prints today.

## Decided
2026-12-30: complete. built by a coder, accepted by a reviewer that did not build it, merged with its documents (their own review: accept), and found ready by QA in a checkout of its own at the merged commit


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-i.md.
- 2026-12-30, the orchestrator: depends_on set to 'TLS-134' (it was '-').
- 2026-12-30, orchestrator: proposed to approved. a tool fix or a brief's correction that a verified finding of the audit of Dec 30 asks for; no decision about the game, the story or paid work
- 2026-12-30, orchestrator: From the review of TLS-134 (Dec 30, at `b84435a2`), for this ticket's builder: since TLS-134 a commit or a ROM's hash that is not 40 hex digits is a fault and is left out of the comparison, so one junk value beside two different real commits reads `comparable: unknown` where it read `no`. Do not read `unknown` as 'no difference seen'. A game's entry keeps `commit` and `rom_sha1` as written (also an empty value): filter with `is_hash`. And when a junk value is the reason for `unknown`, the GAP line still says the commit and the ROM are 'not recorded' (`why_unknown` in `collect`): put that line right here, with a test.
- 2026-12-30, orchestrator: From QA of TLS-134 (Dec 30, at `a1c7ef4b`), two notes for this ticket, the next on `agents/orchestrator/aggregate.py`: (1) the script's opening text says a missing game or job makes a round's comparability "unknown"; with two differing commits the script says "no" (QA ran it). Make the text say both. (2) `docs/ops/reference/evidence-manifest.md`, the row on `faults`, does not say that the hex letters of a commit or ROM hash must be small.
- 2026-12-30, orchestrator: assignee set to 'coder-73' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-73: coder-73, commit 08cbe1ee: the collection takes a simulator job's settings file; the manifest lists config, ROM and setting under `sim`; jobs of one setting that differ are a GAP; TLS-134's GAP-line and opening-text notes done. test_aggregate 25 OK, r4 --check unchanged, whole folder 475 with the 3 known load failures; three existing tests now give their made-up jobs a settings file. Open: whether the new GAP should fail --check; two documents outside the paths need the new sentences.
- 2026-12-30, code-reviewer: verdict accept for commit 08cbe1ee69bf196ea19760402a3c2cb5b1e42d7b: Review of TLS-152 at 08cbe1ee: accept, no must-fix. Should-fix: a settings-file ROM that differs from the record's ROM is not reported; the 200-character cut can make two settings' GAP lines read alike; the played-mode setting keys are untested. For the writer at merge: WORKFLOWS "A round's evidence", evidence-manifest.md and commands.md.
- 2026-12-30, orchestrator: The two lines above are the builder's and its reviewer's own (the reviewer accepts at `08cbe1ee`, with three points it would fix inside the ticket's paths and two questions for the orchestrator). Decided, and one more round is asked of another coder (coder-74) before the documents: (1) a settings file that names another ROM than the job's record is reported, and the round is then not shown comparable: the record says one ROM and the simulator says it fought on another; `--check` does not end with 0 for it. (2) Two finished jobs of one setting on one ROM with different configurations stay a GAP that changes neither `comparable` nor the exit code, as built: the hash covers more than the ROM, the line names both, and an analyst judges it. (3) A GAP line names its setting so that two settings cannot read alike after the cut. (4) The keys of a played run (teams, replay, after_loss, levels) get a test. (5) A settings file that cannot be read, one nested too deep included, reads as unknown and never ends the collection in a traceback. The reviewer's note for whatever commits a simulator machine's results (the settings file must be committed with the two CSV files, or the job reads as failed) goes to the machine's brief with the documents.
- 2026-12-30, coder-74: coder-74, commit 72d99a8c: a settings file naming another ROM than the record is a GAP and the round is not shown comparable; long settings in GAP lines end in a hash; a too deep or unreadable settings file reads as unknown; played-run keys tested. test_aggregate 29 OK, r4 --check unchanged, reference and docs checks clean; whole folder 479 with 8 failures (4 full disk, passed alone; 4 known load ones).
- 2026-12-30, code-reviewer: verdict accept for commit 72d99a8c3376b1d40cd4a17e9626ab6c3a699b81: Review of TLS-152 at 72d99a8c: accept. The four should-fix findings are fixed and shown by tests; aggregate test 29 OK; r4 --check is identical on the three scripts (exit 1); the orchestrator's folder ran 479 tests with 1 known load failure. Notes: evidence-manifest.md's `comparable` row should mention the settings-file ROM (writer, at the merge).
- 2026-12-30, orchestrator: The two lines above are the fixer's and the second look's own (accept at `72d99a8c`). The fixer's four failures of the whole folder that it names 'full disk' were the machine's: its disk allowance was used up for some minutes around 11:56 UTC by agents' scratch copies (the ledger's log); it ran that test file again alone and it passed. For the documents at the merge: docs/WORKFLOWS.md, 'A round's evidence', and the page of the evidence manifest (the rows `comparable`, `gaps`, `missing_results` and a new row `sim`), as the fixer's text proposes. Notes kept for TLS-154, which changes the same script next: a job record (not a settings file) nested too deep would probably still end in a traceback (`command_of`, `tries_of`); one line in `runs_in` that no test needs.
- 2026-12-30, code-reviewer: verdict accept for commit e8a10ce9198dc1bb400a045b6c34c385a39aae56: Review of the documents of TLS-152 at e8a10ce9198dc1bb400a045b6c34c385a39aae56: accept; the settings file, `sim` and the three gaps read as aggregate.py does them.
- 2026-12-30, code-reviewer: verdict accept for commit 8601cd6a05fdc5f62b8edf8beace657d83719de5: Second look at the documents of TLS-152 at 8601cd6a: accept; the diff was reread, docs_check, reference --check and ticket check passed.
- 2026-12-30, orchestrator: The two lines above are the documents' reviewer's own (it tried the three gaps in made-up job folders: another ROM gives the gap and makes `comparable` unknown; one setting with two configurations gives a gap and stays comparable; a missing or bad settings file reads unknown). The code (`72d99a8c`, accepted by its reviewer after one fix round) and its documents (doc-keeper-51, `ce6d156c`: docs/WORKFLOWS.md, the manifest's reference page, the learners' first diagram) are merged onto the audit's branch as one commit, `0a90e881`. The whole batch's tree at `16933118` equals the reviewed one at `8601cd6a` outside the records. `agents/orchestrator/WORKER.md` lists no result files, so it was not changed. QA is next.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: verdict ready for commit 0a90e881eac3d7113aa13d4b6ee0f1df46b7d172: QA of TLS-152 at 0a90e881: ready; the 8 new and 4 changed tests fail on the old script; r4 --check as before (exit 1); 1500 made-up rounds never read better than with the old script; linked and other jobs' settings files are not taken. Note: a half-bad settings file hides its other ROM.
- 2026-12-30, orchestrator: The line above is QA's own (qa-release, a checkout of its own at 8f013533; it built and reviewed nothing of this). Its notes, decided: a settings file with one run on another ROM and a second run with a bad config reads 'unknown' (the documents say the script does not say all three of every run): stays, passed to TLS-154; a command spelled ./agents/sim/sim.py gets no simulator entry and needs no settings file (the planner writes agents/sim/sim.py): passed to TLS-154; a missing settings file also fails the job, so 'only another ROM changes the exit code' is true of the three gaps only: the documents say what a missing file does. Closing on the reviewer's accept, the documents' reviewer's accept and this ready.
- 2026-12-30, orchestrator: review to complete. built by a coder, accepted by a reviewer that did not build it, merged with its documents (their own review: accept), and found ready by QA in a checkout of its own at the merged commit
