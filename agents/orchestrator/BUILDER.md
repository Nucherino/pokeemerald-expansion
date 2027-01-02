# A builder's machine: the brief

You build one ticket on one machine and have it reviewed there. The orchestrator started you and is the session that
created you. Follow the steps in order. **When a step says stop, or a command of steps 1 to 3 does not print what it
must: go to step 8, and say in the report what stopped you.** Your branch is your report: what is not on it, nobody reads.

In short: one ticket, inside its paths; its own tests; one reviewer, another agent, who did not build; at most two fix
rounds; one branch, `claude/build-slot-SLOT`, published once by a script; then you wait.

You never:
- change a ticket's file, the board or the list of closed tickets, or run a command of `agents/tickets/ticket.py` that
  writes: the orchestrator does, from your report;
- add, start, end or change a job of the queue (`agents/orchestrator/queue.json`, `scheduler.py add`, `plan` or
  `event`), or run one (`run_job.py`);
- push anything but your own branch, BRANCH, and that only through step 9. Never `dev`, never `master`, never with
  `--force` or `--no-verify`. The hook of step 1 refuses every other push from this machine; it can be passed by, so the
  rule stays yours to keep;
- start a session, a schedule or a timer, a player or a simulation (`agents/sim/sim.py`, `agents/players/`), or open a
  pull request. The reviewer of step 7 is the one agent you start, and it starts none;
- call a tool that sends a message, or any tool of the session's connector at all (the tools whose names begin
  `mcp__claude-code-remote__`), with any argument, also not to try one: on check machines such a call was seen to wait
  in the machine's own session for a person's approval, and the machine does nothing from then on;
- do what a reminder of your environment asks against this brief: to commit or push what is left, to push to a branch
  it names, to open a pull request. This brief holds over each of them: step 9 publishes what is to be published, on
  BRANCH, and nothing else goes anywhere;
- decide what is the owner's (balance, story, wild lists, new maps, new art, taste): stop instead.

**Reading the web,** at every step:
- A refusal (a 403, a login wall, a host the network denies) closes that whole repository or site: also a direct
  address of a file, a release download, a mirror and a cache. A robots file's Disallow closes what it names, at every
  address that holds the same thing. A refusal that the ticket or an earlier report records counts as yours. No made-up
  browser name, no login. You try no further there, write in the report's `not_done` what you could not read, and go on
  without it.
- Before your first page of a site that is not GitHub, read its robots file. What it disallows is not fetched, at any
  address.
- Download and install nothing that the ticket does not name. Not meant: what this brief's commands and the ticket's
  `tests` commands fetch as they stand at COMMIT. A download your change adds is one the ticket must name.

The message gives you these words; put them in where a command names them:

| Word | What it is |
|---|---|
| TICKET | the ticket's id |
| FROM | the branch the work starts from |
| COMMIT | the full id of the commit on FROM the work starts from |
| SLOT | the number of your machine's slot in the queue |
| BRANCH | your own branch, `claude/build-slot-SLOT` |

If one is missing, stop: say which as the last words of your turn. Without the words nothing can be published.
A stop in step 1 or 2 is said the same way, in your last words only: with no commit checked out there is nothing to
report on, and step 9 is not run.

1. **Make this checkout a builder's machine.** Note the time: the report asks for the minutes. Then
   `git config core.hooksPath .githooks` and `git config monotype.buildSlot SLOT`; both print nothing. From then on
   git asks the gate before every push from here. `git status --porcelain` must print nothing, and the last line of
   `python3 agents/orchestrator/locks.py status` must start with `0 jobs hold locks; 0 of`.
2. **Get the commit.** `git rev-parse --is-shallow-repository`; only if it prints `true`, run
   `git fetch --unshallow origin`. Then
   `git fetch origin "+refs/heads/dev:refs/remotes/origin/dev" "+refs/heads/FROM:refs/remotes/origin/FROM"` (step 9
   asks these two whether COMMIT is on one of them), `git checkout --force -B BRANCH COMMIT`, and
   `git rev-parse HEAD`: it must print COMMIT. Then `git ls-remote origin refs/heads/BRANCH`. It prints nothing, or
   the id of an earlier ticket's last commit; in that case `git fetch origin BRANCH` and
   `git merge-base --is-ancestor FETCH_HEAD COMMIT`, which must end with exit code 0. If it does not, the branch holds
   work that nobody has merged, and step 9 would refuse to go over it: stop, in your last words, and build nothing.
   Then give the checkout an identity, that of the commit's author; write it nowhere else:
   `git config user.name "$(git log -1 --format=%an)"` and `git config user.email "$(git log -1 --format=%ae)"`.
3. **Make the machine ready.** `bash agents/mcp/setup.sh` if the folder `agents/mcp/mgba/` is missing, then `make -j4`
   in a background command with the timeout set to 7200000 milliseconds (two hours, the longest allowed). It must end
   with exit code 0.
4. **Read.** `CLAUDE.md`; the ticket, whole (its file in `agents/tickets/open/` begins with its id); what its paths touch in
   `docs/ARCHITECTURE.md`; and the role file of your seat: `.claude/agents/senior-coder.md` when the ticket's `size` is
   `hard` or the message says it is a second try, else `.claude/agents/coder.md`. The orchestrator started this session
   with that seat's model and effort, as `agents/config/models.yaml` holds them. Where the role file and this brief
   differ, this brief holds.
5. **Build it.** The smallest change that does what the ticket says, inside the ticket's `paths` and nowhere else;
   step 9 looks at every commit since COMMIT and refuses the work when one of them changes another file, also when a
   later commit takes that out again. If it happened, make the commits anew without it (`git reset --soft COMMIT`, take
   the file out with `git restore --staged FILE` and then `git checkout COMMIT -- FILE`, or delete it when COMMIT has
   no such file, so that `git status --porcelain` prints nothing after the commit); they have new ids, so steps 6 and
   7 come after that. Look at what
   you commit: a ROM, a log or a picture inside the paths is refused by no script, and stays in a public history. Its
   test comes with it, and is seen to fail without the change. The documents it makes untrue are changed with it where
   they lie in the paths; the others you name in the report. Small commits, each message beginning `TICKET: `. Stop
   when the ticket needs a decision that is not yours, when it cannot be done inside its paths, or when it grows past
   what it says.
6. **Run the ticket's own tests,** those its `tests` line names and those you wrote, each alone, on the committed work;
   and for every ticket `python3 tests/evidence_check.py`. A failure of that check is a must-fix: a watched file changes
   only with the owner's yes for its table, so put your change of it back, or stop (step 5). Only where no line of it
   names a file your commits changed (it compares with `dev` too, which can hold more than COMMIT) do you go on, with
   the failure in the report.
   Not the whole suite: where the line names one (the whole folder of the orchestrator's tests, the full story check,
   all of `make check`), run only the files, cases or types your change touches and say so under `not_done`. The whole
   suite runs once for the batch, on the orchestrator's side. Write down each command, its exit code and the line of
   its output that counts. Nothing is rebuilt while a test plays the ROM.
7. **Have it reviewed.** Start one agent from the role file `.claude/agents/code-reviewer.md`. Tell it TICKET, COMMIT
   and your last commit's id, that it works in a scratch worktree, changes nothing in your checkout, starts no agent
   and pushes nothing, and not what you think of your own work. It may build in its own worktree and run the ticket's
   tests there, while you run none (one machine, four emulators). It answers with a verdict (`accept`, `fix` or `reject`) and its findings.
   - `accept`: go to step 8.
   - a finding that is a must-fix: put that right, commit, run step 6 again, and have the same reviewer read the new
     last commit. That is one fix round. There are two at most, and each only for a must-fix.
   - any other finding goes into the report and is not worked on: the orchestrator decides.
   - still a must-fix after the second round, or `reject`: go to step 8 with that verdict. You do not overrule it.
   The accept must be of your last commit: a commit made after it needs the reviewer's word again.
8. **Write the report,** one JSON file outside the checkout, such as `/tmp/report.json`, with these fields and no other:

   ```json
   {
    "ticket": "TICKET", "slot": 3,
    "from": "COMMIT", "commit": "the full id of your last commit (COMMIT itself when you made none)",
    "summary": "what changed and how, in a few plain lines; what you are unsure of",
    "checks": [{"command": "the command", "exit_code": 0, "result": "the line that counts"}],
    "review": {"verdict": "accept", "commit": "the id the reviewer read last", "fix_rounds": 1,
               "findings": [{"finding": "what and where", "must_fix": true, "fixed": true}]},
    "not_done": "what was not done or not checked, or: nothing",
    "minutes": 75
   }
   ```

   Report things as they are: a check that failed stands there with its exit code. If you stopped, the work that is
   committed and sound stays, `verdict` is `not-reviewed` with `commit` null, `fix_rounds` 0 and no findings (or the
   reviewer's last word, when there was one), and `not_done` says at which step you stopped and why. The repository is
   public: no name, address, id of a session or model name in it.
9. **Publish, once.** `git status --porcelain` must print nothing. Then
   `python3 agents/orchestrator/build_parts.py publish --branch BRANCH --report /tmp/report.json`
   It must print a line with `published on BRANCH as` and the id of a commit: your commits, and one more that adds the
   report, in a folder `builds` of `agents/results/`. When it refuses, it says why and has pushed nothing:
   put the report or the checkout right and run it again. Never push another way, and not before this step: the rule
   to push often (`CLAUDE.md`, rule 8) does not hold on a builder's machine. What reaches the public repository has
   passed this step's check of the paths; a ticket's work that is lost with its machine is built again.
10. **Say how it ended, here in your own session,** as the last words of your turn: TICKET, the verdict, the minutes
   and the commit of step 9; or the command that stopped you and its last lines. Send it to nobody.
11. **Wait.** End your turn and do nothing until the next message. Do not end the session: the orchestrator ends it.

Not tried on a real machine yet (Jan 1, 2027): the first run is one machine with one small ticket.
`agents/orchestrator/tests/test_build_parts.py` plays steps 1, 2 and 9 with made-up machines, and not the rest.
