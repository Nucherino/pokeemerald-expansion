# The orchestrator, the audit of Dec 30: a test of the locks that fails while another program's emulator runs on the machine

## One test of the locks fails whenever an emulator that no lock holds runs on the machine
team: tools
owner_team: engineering
priority: high
size: small
seen: 2
needs_owner: no
evidence: two records of the push gate's check `orchestrator-tests` at the commit that records the simulator job's cloud run (Dec 30, 22:52 and 23:08 UTC, kept as `agents/results/audit-dec30/evidence/sim-run2-record-orchestrator-tests-failed.json` and `agents/results/audit-dec30/evidence/sim-run2-record-orchestrator-tests-failed-2.json`): 702 tests, one failure both times, `test_locks.Run.test_the_commands_exit_code_and_the_lock_while_it_runs`; the text it read was the job's line, then "an emulator outside the locks: process ...", where its pattern expects "1 jobs hold locks" straight after the job's line. Both times a builder's emulator ran in another worktree at that minute. `agents/orchestrator/tests/test_locks.py`: the test starts `locks.py status` as a program of its own, which reads the machine's real programs; its own comment says "a kind without emulators: real ones do not matter"
paths: agents/orchestrator/tests/test_locks.py
tests: cd agents/orchestrator/tests && python3 -m unittest test_locks

### What
The test `Run.test_the_commands_exit_code_and_the_lock_while_it_runs` asks `locks.py status`, started as a
program of its own, what the locks hold while a job runs, and expects the job's line to be followed at once by
"1 jobs hold locks". `status` also prints one line for every emulator on the machine that no lock holds, between
those two. Such an emulator is not the test's and not a fault: the lock script reports it rightly. So the check
`orchestrator-tests` of the push gate fails whenever a builder, a reviewer or QA plays the game in another
worktree at that minute, and a push waits for a quiet machine. It happened twice in a row on Dec 30. The other
tests of the file that read programs do so inside the test's own process, where the file's helpers keep the
machine's programs out; this one's question runs outside it.

### Expected outcome
The test holds what it was written to hold (the command's exit code comes back, the lock is held while the
command runs and freed after it) whatever else runs on the machine, and it still fails when the job's line is
missing, is not `running`, or the count of jobs is wrong.

### Proposed change
In `agents/orchestrator/tests/test_locks.py` only: the test reads the job's line and the count and lets the
lines "an emulator outside the locks: ..." between them be what the machine has. One more test, or one more
case of this one, shows the same with a stand-in emulator of the file's own helper alive (a line for it is
there, the job's line and the count are right). `locks.py` is not changed: its report is right. Whoever builds
it also reads the other tests of the file that start `locks.py` as a program of its own, and names in the
report any that the machine's real emulators could fail; a fault of that kind that needs more than a line of
the test is a new ticket, not this one.

### Accepted when
- With a stand-in emulator that no lock holds alive on the machine, the test passes; without one it passes; the
  whole file passes both ways.
- The test fails when the job's line is taken out of the text it reads, when the line does not end `running`,
  and when the count is not 1 (each shown in memory, not by changing the script).
- No other test's expectation changed, `agents/orchestrator/locks.py` is unchanged, and the two stored records
  of the failure are untouched.
- A reviewer that did not build it has read the old test against the lock script and says in its own words
  that the old expectation was the test's fault and not the script's; QA has run the file on the merged state.
