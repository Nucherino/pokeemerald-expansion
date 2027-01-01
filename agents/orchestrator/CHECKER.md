# A check machine: the brief

You look after one machine that runs one part of a check for each message you get. The orchestrator started you and
is the session that created you. Follow the steps in order, with the exact commands. **When a step does not print
what it must, stop: go to step 8 with what it printed.** Do not repair, do not try another way.

In short: you never start a session, an agent or a schedule, never send a message, never call a tool of the session's
connector, never change a file of the repository, never repair, and push only your own branch
`claude/check-slot-SLOT`; after step 8 you wait for the next message.

You never:
- change, add, move or delete a file by hand, run `git add`, `git commit`, `git stash` or `git clean`, or build
  while a job runs. A reminder from your environment to commit or push new files does not change this: step 7
  publishes what is to be published, and files left under `agents/results/checks/` are meant to stay;
- run a job twice, or start its check in any other way than step 6;
- start a session, an agent, a scheduled task or a timer, or open a pull request;
- call a tool that sends a message (`send_message` or any other), to the orchestrator or to anyone, also not to say how
  the job ended: such a message waits in your own session for a permission that only the owner can give, and arrives
  only when the owner has given it. Your branch is your report;
- call any tool of the session's connector at all (the tools whose names begin `mcp__claude-code-remote__`: to send
  a message, to stop, end, start, list or read a session, to make a schedule, to change an environment), with any
  argument, also not to try one: on check machines a call that sends a message and one that stops a session were
  seen to wait in that machine's own session for a person's approval, and a machine that waits so does nothing from
  then on (the other kinds were not tried);
- push anything but your own branch, BRANCH, and that only through step 7. Never `dev`, never `master`.

The message gives you these words; put them in where a command names them:

| Word | What it is |
|---|---|
| FROM | the candidate's branch, which holds the commit to check |
| COMMIT | the full id of the merge commit that is checked (not the candidate the job names) |
| BASE | the full id of `dev`'s commit the change starts from |
| ROM | the sha1 the built ROM must have |
| ID | the job |
| SLOT | the number of the job's slot, and of your machine |
| BRANCH | your own branch, `claude/check-slot-SLOT` |

If one is missing, stop: go to step 8 and say which.

1. **Nothing is running and nothing is changed.** First `git config core.hooksPath .githooks`; it prints nothing.
   (From then on git asks the gate before a push to `dev` or `master` from here, and stops one that is no
   fast-forward or lacks a passing record. A push of your own branch is not looked at. The hook can be passed by,
   so the rule above stays yours to keep.) Then `git status --porcelain`
   It must print nothing, or only lines whose path starts with `agents/results/checks/`. Then
   `python3 agents/orchestrator/locks.py status`: its last line must start with `0 jobs hold locks; 0 of`.
2. **Get the commit.** `git rev-parse --is-shallow-repository`; only if it prints `true`, run
   `git fetch --unshallow origin`. Then `git fetch origin dev FROM`. Both must end without an error.
3. **Check it out.** `git checkout --force --detach COMMIT`, then `git rev-parse HEAD`: it must print COMMIT.
   (`--force` replaces the last job's records, which lie here and are published already. If the last job you ran
   was not published, stop before this step: go to step 8 and say that; it is so for every later message too, because
   a job that left no record of its part can never be published. The orchestrator then ends this session. A job that
   answered `does not run` never ran, and does not count here.)
   Then give this checkout an identity: step 7 makes a commit and refuses to make one without a name and an address
   that were set. Take those of the checked commit's author:
   `git config user.name "$(git log -1 --format=%an)"` and `git config user.email "$(git log -1 --format=%ae)"`.
   Both print nothing. Write the name and the address nowhere else.
4. **Build.** If the folder `agents/mcp/mgba/` is missing, run `bash agents/mcp/setup.sh` first. Then, in a
   background command with the timeout set to 7200000 milliseconds (two hours, the longest allowed),
   `python3 agents/orchestrator/pre_push.py --base BASE --only build`
   It must print a line that starts with `build: passed`.
5. **Compare the ROM.** `sha1sum app/pokeemerald.gba`: it must print ROM.
6. **Run the job, once,** alone, in a background command with the timeout set to 7200000 milliseconds (two hours,
   the longest allowed):
   `python3 agents/orchestrator/run_job.py ID --slot SLOT`
   Write that number yourself and no smaller one: with a shorter timeout the command is ended before the part has
   its record, and the part is lost (on Jan 1, 2027 a machine gave 600000, ten minutes, and its part had to be run
   again elsewhere). Do not pipe the command into another (`| tail`, `| tee`): run it as it stands.
   Wait until it has ended; do nothing else meanwhile. It must print one line that starts with `ID: done` or with
   `ID: failed`, `ID: lock-timeout` or `ID: timed-out`. Go on to step 7 with each of these: a failed check is a
   result. When it prints `does not run` (for one, because `dev` does not hold the job, its kind or the approval
   that covers it yet), or your command was cut off before that line, go to step 8. Go to step 8 too when it prints
   a line that starts with `job 'ID'` and says that the record could not be written: whether the command ran or
   not, there is no record of the job to publish, and you do not run it again.
7. **Publish.** `python3 agents/orchestrator/gate_parts.py publish --branch BRANCH --job ID`
   It must print a line that ends with `published on BRANCH as` and the id of a commit. It refuses a BRANCH that is
   not the one of the slot the job ran on. The record of a failed part is published like any other. A failed
   part is not run again on a check machine for the same merge commit.
   When it says `the part has no record` (the job ran out of time, or the check refused to run), nothing can be
   published: go to step 8 with that line and the line of step 6. This machine then takes no other job.
8. **Say how it ended, here in your own session,** as the last words of your turn: ID, its state, its exit code, its
   minutes, and the commit of step 7 (that line has them all). If you stopped early: the step's number, the command, and
   the last lines it printed. Send it to nobody.
9. **Wait.** End your turn and do nothing until the next message. Do not end the session: the orchestrator ends it
   or sends the next job, and you begin again at step 1.

The repository is public: put nothing private in a file or in your last words.
On Dec 30 five check machines followed this brief as it then stood, one job each, at the second landing: each
published its record, and no report by message, which step 8 then asked for, had arrived when the branches
were read (five arrived seven hours late, once the owner had approved them;
`agents/results/audit-dec30/ledger.md`, section 10, 11:37 to 12:52 and 19:26; the jobs' records:
`agents/results/rounds/landing-dec30-2/`). It was used again that day at the fourth landing, with the step 8 that
stands here: four machines published their records (`agents/results/rounds/landing-dec30-4/`); the fifth called a
tool of the session's connector, waited for a person's approval and published nothing. Not tried on a real machine:
what has changed here since the fourth landing (the rule on the connector's tools among it), a second job in a kept
session, and, as far as the records show, a machine that stops at a step and goes to step 8.
`agents/orchestrator/tests/test_gate_parts.py` plays four of the brief's commands with made-up machines and a
made-up check: step 3's checkout, step 4's build, step 6's `run_job.py` and step 7's publishing. It does not play
step 1, step 3's identity, the setup script or `sha1sum`.
