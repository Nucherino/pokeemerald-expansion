# QA of the batch on land/batch13

Commit 548fcff6aeed0aa28198f3af297ebb8f1024ef9d against origin/dev (4740e97e4c). Jan 1, 2027.

Recommendation for the batch: ready. No must-fix finding. Four should-fix points, below.

- TLS-248: ready.
- TLS-310: ready.
- The queue's entries and the round league-four: the numbers hold.

## Must-fix

None.

## Should-fix

### 1. Three pages are untrue now (TLS-248). Put them right in this landing.

CLAUDE.md, rule 6, says a document changes with what it describes. All three are unchanged in this batch.
When only what outlived a session holds the lock, the script now says `nothing was tried to stop what is left of the job ...`.

docs/ops/reference/lock-states.md, lines 39 to 40:
- "The next job that asks then stops none of it, a shell there neither: it says `could not stop all that was left of the job ...`, and the lock stays held until those programs end (...)."
- The test this sentence cites now expects the new words.
- Line 35 says "the same" as line 34, which quotes the old words. That is untrue for this one state.

docs/ops/how-to/11-triage-a-failed-lock.md, line 90:
- "what it may not stop, or could not, it names with `could not stop all that was left of the job ...`, and the lock stays held while it is counted". Untrue where the holder is only outlived.
- "Past the limit, where only that is left, the next job stops none of it, a shell there neither: it says `could not stop all that was left of the job ...`, and the lock stays held until those programs end." Untrue.

The same page, line 178:
- The row for `could not stop all ...` ends "where only that was left, nothing was tried". That case no longer prints this line.
- The table has no row for the new line.

docs/WORKFLOWS.md, lines 894 to 900:
- "What it may not stop, or could not, it names (`could not stop all that was left of the job ...`), and the lock stays held while ... or what outlived the first program of its session with the job's mark." Untrue for the outlived-only case.
- "Past the limit, where no program of the command's session and none of the `detached` programs is left, and only what outlived the first program of a session still holds, the next job stops none of it, a shell there neither: it says `could not stop all that was left of the job ...`, and the lock stays held until those programs end." Untrue.

### 2. "No signal is sent that is not sent today" is not literally true (TLS-248)

The ticket's "Proposed change" says it. The builder's report flagged both cases as unsure.

- Reproduced in a scratch copy, with a made-up session standing for a number given out again. Conditions: `run` ended with only outlived programs; the command's number now belongs to a session whose first program has ended; a shell with the job's mark was started after `run` ended; the limit is past. The old script leaves that shell alone. The new one stops it. The new line also says "its command still runs" about that other session.
- By reading: a starting shell of an older `run` inside a newer job is now counted, so it can be stopped. This is what point 2 asks for.
- The narrower "Accepted when" line (a killed `run` with a shell left behind) holds: that test passes.
- The reviewer's fourth finding says "nothing without the job's mark is stopped". That is true. The shell stopped here has the mark.
- My view: very narrow, and only the job's own shell. Record it in the ticket. Not a reason to hold it.

### 3. No reviewer's word is recorded for TLS-310

The ticket says `reviewer: -`, on this commit and on the session branch. Builder, reviewer and QA are to be three agents. QA's word is not a review. The ticket tool also faults a ticket past testing that has no reviewer.

### 4. The owner's quoted words have one word more than the copy given to me

- Recorded: "You have free rein to as manyVMs as you need".
- The copy of the owner's message in my task context: "You have free rein to as manyVMs you need so would there be anything else you could accomplish in 12 hours?"
- The second "as" is in agents/config/resources.yaml (both places), agents/teams/README.md, agents/work/ideas-1/ledger.md and the TLS-310 ticket.
- The meaning does not change. Please compare with the original message and correct it if the copy is right.

## Notes

- TLS-248, point 2 reaches further than "starting shells". The same function also decides which outlived sessions hold a lock and which emulators are counted to a job. Both can now count a process that was not counted before (mark names another folder, MONOTYPE_LOCKS names this one). Neither the report nor the ticket says so.
- docs/WORKFLOWS.md, line 307, "Nothing of this has run on a real machine yet (Jan 1, 2027)", is out of date: TLS-248 was built on one. Lines 145 and 306 say "then five" about the first run; that is history.
- docs/NEXT_SESSION.md, line 485, still says "up to five check machines", as the yes of Dec 30. It is the one place I found that still states five as a bound.
- BAL-035, the ticket's log: "Weakest types in weak hands: Grass and Water 60, Fighting and Psychic 65, Bug and Flying 70". Poison and Rock are also 70.
- BAL-035's "Accepted when" (the table filled in next-steps) is not met by this batch and was not claimed. The ticket stays open.
- The simulator's run files say `uncommitted: true`. The average job's run file names commit 6ca49a20, its record 4740e97e. The two commits differ only in the queue and result files; the ROM, settings and script hashes are the same in all three.
- The candidate does not hold the session branch's two later commits (TLS-310's build log, a TLS-309 note).
- The push asks a second party's word for four guards: gate, gate-inputs, approvals, test-folders. I gave none.
- A dry run of the queue from the committed copy prints LOOK lines for the four builder jobs on slots 2 to 5 (no "still running" for 31 minutes). The copy may be old.

## What else is in the batch

No game file. The only script changed is agents/orchestrator/locks.py. Beside the three items:
- ANI-036 and ANI-037 closed and archived (each has QA's ready line in its log).
- Ticket updates: the split test folder in paths; BAL-047, BUG-024, DOC-065, TLS-305 and TXT-044 approved; TLS-309 in review; BAL-038 to BAL-046 approved or being built.
- The board, the closed list and the handoff.
- Papers under agents/work/ideas-1/ (campaign plan, its check, research check, words for TXT-045, ledger).

## TLS-248: ready

Claims checked:
- The two new tests and the two for the new words fail on the old locks.py and pass on the new. Held: on the new script 5 of 5 OK (with the changed shell test), exit 0; on the old script 4 failures of 5, exit 1. Restored and compared.
- One point at a time: old `leave()` alone fails only its new test; old `of_this_folder()` alone fails only its new test.
- test_locks, test_scheduler and test_run_job pass. Held.
- `of_this_folder()` over 9 made-up pairs of the two variables: one verdict changes (mark names another folder, MONOTYPE_LOCKS names this one). Nothing counted before is uncounted now.
- `leave()` with no session keeps the recorded one. It can only add a reason to hold; by reading, no holder held before reads as gone.
- The documents to change are named in the builder's report, with old and new words. WORKFLOWS is named too.

Commands (in agents/orchestrator/tests):

| Command | Exit | Counting line |
|---|---|---|
| python3 -m unittest test_locks | 0 | Ran 70 tests in 95.054s, OK |
| python3 -m unittest test_scheduler | 0 | Ran 109 tests in 19.777s, OK |
| python3 -m unittest test_run_job | 0 | Ran 78 tests in 55.846s, OK |

## TLS-310: ready

Claims checked:
- Both numbers are 10. approved_on, kinds, end days and marks are unchanged.
- No script changed for it: the number is read from the settings.
- Ten held and the eleventh held, builders and checks together: tests show it.
- With the old 5 put back, the 8 chosen tests fail: both numbers 29 failures; covers alone 29; builders alone 28. With 10 they pass (Ran 8 tests, OK). Restored and compared.
- check_config 0 faults, docs_check clean, reference pages 0 differ, whole folder 1002 tests OK: all four the same as claimed.
- The pages changed to ten match the settings. The two settings commands in docs/ops/reference/approvals.md print what the page shows.
- The publish and collect patterns for builder branches allow slot numbers above 5.

## The queue and the round league-four: hold

Counted from the CSV files:

| Hands | Won | Fights | Per 100 | Claimed |
|---|---|---|---|---|
| weak | 271 (88 lost, 1 draw) | 360 | 75.3 | 271 of 360 |
| average | 510 | 540 | 94.4 | 510 of 540 |
| strong | 347 | 360 | 96.4 | 347 of 360 |

- Each job's record: exit code 0, state done, same commit and ROM. Size and sha1 of all nine result files match the records. Each command equals the queue's.
- The three commands differ only in the hands, the number of teams and the output paths.
- Every cell has 4 (average: 6) fights. Delta 4, partial advice, 5 bosses, 18 types.
- The summary files agree with the CSV files (percentages rounded down).
- Rooms in weak hands 81, 72, 76, 76, 71: as logged. Strong hands, Fighting 80 and Normal 90: as logged.
- The stored average row of league-above is also 510 of 540.
- Builders' entries: build-tls-248 done; BAL-038 to BAL-041 on slots 2 to 5; build-bal-042 stopped with its reason; build-bal-042-b on slot 1. This agrees with the handoff.

## The other checks

| Command | Exit | Counting line |
|---|---|---|
| python3 -m unittest discover (orchestrator folder, once) | 0 | Ran 1002 tests in 649.665s, OK |
| python3 agents/tickets/ticket.py check | 0 | 576 tickets, 0 faults |
| python3 tests/docs_check.py | 0 | 232 documents checked, 0 missing paths, 0 stale commands |
| python3 tests/evidence_check.py | 0 | 0 changed or missing |
| python3 agents/orchestrator/check_config.py | 0 | 5 lines, each 0 faults |
| python3 agents/orchestrator/reference.py --check | 0 | 6 reference pages checked, 0 differ |
| python3 tests/tools_check.py | 0 | Ran 257 tests in 97.649s, OK (skipped=4) |

The routing table asks six checks for this batch (pre_push.py with --list): docs, evidence, tickets, config, orchestrator tests, tools. All six ran here. The tools check printed one ResourceWarning about an unclosed file in a test's own temporary folder. I did not look up why 4 of its tests were skipped.

## Not run, not checked

- make, unit tests in the game, smoke, story check, play checks: not run, as told. No game file changed.
- The simulator jobs were not run again. I counted their stored files.
- The builder's own before-and-after script is not in the repository. I made smaller probes of my own.
- No real builder or check machine with ten slots.
- The times of the owner's messages, and that the owner was told "five to ten".
- The content of the papers under agents/work/ideas-1/.
- The other tickets' updates: checked only which fields changed. The owner's yes on BAL-038 to BAL-046 is word for word as on dev.
