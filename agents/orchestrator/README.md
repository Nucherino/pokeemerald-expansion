# The orchestrator's scripts

What each file is for, one line each. The commands, with what they print and refuse, are in
[`docs/WORKFLOWS.md`](../../docs/WORKFLOWS.md) ("Which checks for which change", "Jobs and locks"); each script's
first lines say the rest. None of them starts a cloud session; `run_job.py` runs
what the queue holds and the owner approved, players included. The settings they read are in `agents/config/`.

`gate_parts.py collect` copies a failed part's record too, but no record that the gate could not count. It never
deletes a file and never writes over one that differs.

A failed part is not run again on a check machine for the same merge commit. The orchestrator does one of two things:
- it runs that one part on its own machine for the same commit, with no change of the queue: it takes the failed
  record that `collect` copied, `agents/results/checks/COMMIT/NAME.part-K-of-N.json` (the output names it), out by
  hand, then runs `python3 agents/orchestrator/pre_push.py --base BASE --only NAME --part K/N`;
- when the failure is a real fault of the candidate, it fixes the candidate: a new commit, a new plan, new jobs.
  Before that it gives the queue the records of the old jobs, or their slots stay in use (`docs/WORKFLOWS.md`,
  "When the candidate is given up").

The queue stops a failed part at once and does not offer it again (its kind has `retries: 0`). To have it run on a
check machine after all takes a new plan with new jobs, a new merge commit and every check again.

| File | What it is for |
|---|---|
| `pre_push.py` | the checks a change needs, their runs and records, and the gate the push hook asks |
| `gate_parts.py` | one check on several machines: plans the queue's jobs, publishes a machine's records, collects them |
| `scheduler.py` | the queue: which waiting job may go to which slot, what is held and why; it decides and records |
| `run_job.py` | runs one job of the queue on a machine, after checking that it is the queue's and of this commit and ROM |
| `locks.py` | one job a group of run folders, the machine's emulators counted, limits on waiting and on running |
| `job_auth.py` | whether a play job may start players here, and what the spending approval covers |
| `check_config.py` | the role files, the launchers and the teams guide say what `agents/config/models.yaml` says |
| `conf.py` | reads the settings files (a small, strict part of YAML) |
| `aggregate.py` | one round's games and jobs into its `manifest.json`; what is missing is said, not guessed |
| `digest.py` | counts a round's stored interview answers |
| `draw.py` | the seeded draw of temper and way of travel for a fleet's games |
| `agent_cost.py` | what a session and its agents cost, from the records the session leaves on the machine |
| `seat_probe.py` | plans and judges one probe of every seat |
| `authorized_jobs.json` | the play jobs the owner approved (`scheduler.py authorize` writes it) |
| `WORKER.md` | the brief of a pool machine that runs one job |
| `CHECKER.md` | the brief of a check machine that is kept for several parts of a check |
| `tests/` | their tests: `python3 -m unittest discover -s agents/orchestrator/tests` |
