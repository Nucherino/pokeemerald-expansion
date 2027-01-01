# QA of the tools batch (the fourteenth landing's candidate, c4a0bdaf)

Jan 1, 2027. By a QA agent that built and reviewed none of it. The candidate is `dev` plus one commit with the
session branch's files outside the game; the game is as on `dev` (the game diff is empty; 60 files changed, none
under `app/`).

**Recommendation: ready. Must-fix: none.**

| Ticket | Word | What was made to fail |
|---|---|---|
| TLS-153 | ready | Without a build: one line, exit 3. Removing the guard or `needs_build` fails its tests. The table gains only `needs_build: true` on `sets` and a comment; no file asks for less. The guard's word for `check_sets.py` is owed at the landing. |
| TLS-160 | ready | Bad inputs refused; two mutations caught. "A new art ticket's is" holds only for a made-up ticket: 58 art tickets cite a picture, 2 one that git holds. |
| TLS-194 | ready | Three mutations caught, the first try's fault among them; the replay's output is unchanged. Its listed test command fails to import, on `dev` too; from the tests folder, 117 OK. |
| TLS-210 | ready | With the old script the three new test cases fail. |
| TLS-223 | ready | A full run with a lock folder of its own left only `guard.lock`, no queue files. |
| TLS-229 | ready | The old `ticket.py` fails the new tests; a page edited by hand is reported. |
| TLS-270 | as at 137b041a | Its files are byte-identical. |
| TLS-309 | as at 137b041a | Identical but for `tests/tools_check.py`, which differs only by TLS-153's lines. |

**Should-fix**

1. No document or brief names `backup.py sheet` or `cited`.
2. Removing `keep_sheets_out()` from `aggregate.main` leaves its 73 tests green (the code works; no test holds it).
3. `docs/WORKFLOWS.md`, "Jobs and locks", lags TLS-194: tag ids are now held on this machine too, and reasons that
   cannot be printed are refused.
4. `docs/ops/how-to/14-escalate-owner-gated-work.md`, Rollback, leaves out TLS-229's exception for shared paths, which its Log asked for.
5. "Every count is a floor" remains (`docs/WORKFLOWS.md` about line 1351, `agents/teams/README.md` about line 295).

No sentence in `docs/WORKFLOWS.md`, `tests/README.md` or `docs/HANDOFF.md` is made untrue by the game batch's absence.

**Commands, all exit 0:** `pre_push.py --list`: 20 of 20 checks (the table changed, and no rule knows `clip.py`),
guards gate, gate-inputs, approvals, check-scripts, test-folders; `tools_check` 264 OK, 3 skipped; the orchestrator's
tests 1028 OK; `test_routing` 29 OK; `check_config` 0 faults; `docs_check` 234 documents, 0 missing, 0 stale;
`evidence_check` 0 changed or missing; `ticket.py check` 580 tickets, 0 faults; `reference.py --check` 6 pages, 0
differ; `check_sets` no output; simulator tests 4 OK; calibration tests 42 OK; calibration check 0 faults; game
tables 64 OK; palettes 0 failures; `check_server` all passed; `check_play` 35 ok, 0 FAIL. The two play checks first
failed in QA's clone because the emulator opens a dialog for a ROM under `/tmp`; with another temporary folder they
passed, and no tracked file changed.

**Not checked:** build, unit tests, smoke, harness, double-KO, story (the gate runs them); filming with `clip.py`
or `anim_sheet.py` on this game; `anim_sheet --out` on a pool machine; the team digest's code (identity only).
