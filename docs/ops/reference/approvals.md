# Who must say yes

Find the action in the table before you do it. "The owner" means the owner's own dated word, given for this
action. What does not count as a yes:
[guide 14, escalate owner-gated work](../how-to/14-escalate-owner-gated-work.md), "Preconditions". The list of
what stays closed without a yes is in [`docs/WORKFLOWS.md`](../../WORKFLOWS.md), "Jobs and locks"; the owner's own
words for it are in [the ledger](../../../agents/results/audit-dec30/ledger.md), section 4. It wins over "built
without asking" below. If in doubt, ask the orchestrator.

## The table

| Action | Who must say yes | Where the yes is recorded | What checks it: file, place |
|---|---|---|---|
| Bug fix, visual or text fault, tool fix, document | nobody, unless the closed list names it | - | [`CLAUDE.md`](../../../CLAUDE.md), "Who decides" (a rule, no script) |
| Balance, story, wild lists, new maps, new art | owner | ticket, `owner_yes` | `agents/tickets/ticket.py`, `move`: no `approved` when `needs_owner: yes` has no yes |
| A redesigned screen (three options as pictures) | owner | ticket, `owner_yes` | the same |
| Anything public: release, showcase wording, repository settings | owner | ticket, `owner_yes` | the same, only if the ticket says `needs_owner: yes` |
| A round of a team | owner | no field of its own | no script; [`agents/teams/README.md`](../../../agents/teams/README.md), "A round" |
| Other tokens beyond the session: a cloud session or agents outside the queue (such as the seat probe) | owner, each on its own exact request | ledger, section 4 (O10, O12, O18) | no script checks for a yes |
| Record what may be spent | owner | `agents/config/resources.yaml`, `spending` | `agents/orchestrator/job_auth.py`, `spending_fault`: whole and covering |
| Record a paid round (its kinds, machines and last moment) | owner, each round | `resources.yaml`, an entry of `spending.rounds` | `job_auth.py`, `rounds_fault`: whole; not that the owner said it |
| A queue job on a cloud slot, or with model sessions | owner, each job; spending approval too | the job's `owner_yes` in the queue | `agents/orchestrator/scheduler.py`, `held` |
| A builder's machine, in the queue | owner: the standing yes of Jan 1, 2027, with no end day, written into the job; five at once at most, the check machines counted with them | `resources.yaml`, `spending.builders`; the job's `owner_yes` | `scheduler.py`, `held`; `job_auth.py`, `builders_fault` |
| A simulator job in the queue | owner: a dated yes in each job. On the orchestrator's own machine that can be the standing yes of Dec 31, 2026 (until Jan 7, 2027) written into the job; on a cloud machine, a yes of its own | the job's `owner_yes` in the queue; the standing yes also in the ledger, section 4 (O95) | `scheduler.py`, `held`: a dated yes and its last day, not whether it is a standing one |
| Idle simulator work | owner, a list of such work | `resources.yaml`, `pool.idle_simulator_allowed` | `scheduler.py`, `held` |
| Players through `fleet.sh play` | owner, each job; spending approval too | `agents/orchestrator/authorized_jobs.json` on `dev` | `agents/orchestrator/job_auth.py`, `authorized` |
| Players by hand (`batch.sh`, `playthrough.py`) | owner | nowhere | no script ([the unsafe paths](unsafe-paths.md), path 2) |
| Change a seat's model or effort | owner | `agents/config/models.yaml` | `check_config.py` checks that files agree and that no project settings file, no head of a command or skill file under `.claude/` and no other tracked script it reads sets one, not the yes |
| Change `.claude/settings.json` | owner | ledger, section 4 (O21, which replaces O4) | `agents/orchestrator/check_config.py`, rule `unasked`: it fails for any content but an empty `allow`, and for the faults beside it that [`docs/WORKFLOWS.md`](../../WORKFLOWS.md), "Which checks for which change", lists; it does not check the yes. A push that changes the file needs a second party's word: `pre_push.py`, `unapproved`, guard `approvals` |
| Give `fleet.sh play` a rule in `.claude/settings.json` | owner | none: O21 added none | `check_config.py`, rule `unasked`: a rule there is a fault |
| Change the game or the ROM ([frozen surfaces](frozen-surfaces.md)) | as [`CLAUDE.md`](../../../CLAUDE.md), "Who decides", says for the change; the [standing list](../../WORKFLOWS.md), "What stays closed without the owner's yes", sends there | ticket, `owner_yes`, where it needs a yes | `ticket.py`, `move`, as above; `app/Makefile` is a guarded file (guard `gate-inputs`) |
| Change a stored file or one of the simulator's hashed files | the same two places. For either that is the owner: beyond what `ALLOWED` already lets through, a stored file or a hashed file changes only with a new line there, which changes a check, and a follow-up ticket that changes a check waits for the owner ([`CLAUDE.md`](../../../CLAUDE.md), "Who decides"); the list of what stays closed without the owner's yes names both ([`docs/WORKFLOWS.md`](../../WORKFLOWS.md), "Jobs and locks"); the audit asked the owner for the one such file it changed (O65) | the same; for either, a ticket with `owner_yes` | `tests/evidence_check.py` (`FOLDERS`, `FILES`) reports a change that `ALLOWED` does not allow; a push that changes the script needs a second party's word (guard `check-scripts`) |
| Turn GitHub's checks on, change branch protection | owner | ledger, section 4 (O3, O20) | no script |
| Change `CLAUDE.md`, in the audit of Dec 30 | owner sees each diff | ledger, section 4 (O11, O17) | no script |
| A pull request | owner asks for it | nowhere | no script |
| A ticket's change is reviewed | a reviewer who is not the builder | ticket, `reviewer` | `ticket.py` refuses one name as both |
| Leave one check out of the push gate | second party: owner, `code-reviewer` or `qa-release` | `agents/results/checks/COMMIT/NAME.json`, `skipped` | `agents/orchestrator/pre_push.py`, `gate` |
| Push a change to a guarded file | second party, as above | `agents/results/checks/COMMIT/guard-NAME.json` | `pre_push.py`, `unapproved` |
| Push to `master` | no yes of its own; O1 does not cover a skipped check | `test-routing.yaml`, `master.pushes_allowed` | `pre_push.py`, `gate` |

- A second party is never the one who built the change. Only that second party gives the word.
- No script can tell who typed a name or the owner's words. `ticket.py` and `scheduler.py` record what they get.
- By rule only the orchestrator writes a ticket, queues a job and lists a players' job.
- The guarded files: [the push gate's checks](push-gate-checks.md), "Guards".
- Each approval the owner gave, with what it does not cover: the ledger, section 4.

## What is in force today

Run these at the repository's root. They only read. Lines 1, 2 and 5 read your checkout; lines 3, 4 and 6 read
`dev` as last fetched. Line 2 also prints each recorded paid round, a `round: NAME` line, with its own last moment
(a `- ` stands before the entry's first key, whichever that is).

```
grep -e "^  approved:" -e "^  approved_on:" agents/config/resources.yaml
grep -E "^ +(- )?(round|kinds|machines|until):" agents/config/resources.yaml
git show origin/dev:agents/config/resources.yaml | grep -e "^  approved:" -e "^  marks:"
git show origin/dev:agents/orchestrator/authorized_jobs.json | grep '"jobs"'
python3 agents/orchestrator/check_config.py | grep "settings.json"
git show origin/dev:.claude/settings.json | sha1sum
```

On Dec 30 at 21:15 UTC, with `dev` at b1c92487 (lines 3, 4, 6) and a checkout that holds TLS-212 (line 5), and in a
checkout that holds TLS-307 (lines 1, 2; Jan 1, 2027), they printed what follows (comments cut at `...`).

```
  approved: true
  approved_on: "2026-12-30"
    kinds: [script-check, build, unit-tests, smoke, play-checks, story-check, gate-part]   # ...
    machines: 5                   # pool slots at once
    until: "no end day"
    kinds: [ticket-build]         # ...
    machines: 5                   # ...
    until: "no end day"
  approved: true
  marks: [150000000, 300000000, 450000000]   # weighted tokens at which the orchestrator stops and asks
 "jobs": []
checked the .claude/ folders for a link, the heads of the role files for a permission mode and hooks and those of the command and skill files for allowed tools (by YAML's reader and its own), the tracked files for a second settings file, and .claude/settings.json for an empty permissions.allow and nothing else: 0 faults
b5cd898327a430f1eee888e0da1654409b0027de  -
```

| Fact | What it means |
|---|---|
| Spending approval, your checkout (lines 1, 2) | `approved: true`: recorded; script-only checks and builders' machines on five slots together, `no end day`; no `round:` line, so no paid round is recorded: no simulator job on a slot and no players are covered |
| Spending approval, `dev` (line 3) | `approved: true`: `dev` records it; `approved: false`: it does not |
| Players' jobs, `dev` (line 4) | `"jobs": []`: none is authorized; the list is read from `dev` each time the play line asks |
| The play line (line 5) | the settings allow no command: the check's line says `0 faults`. The play line's own check of an authorized job (`job_auth.py`) is the gate |
| The settings on `dev` (line 6) | `b5cd...`: the file without the two `fleet.sh play` rules (TLS-115, the value of `sha1sum .claude/settings.json` in that checkout). `fd79...`: the file with them, as `dev` held it at d5928b57 |

What the settings file does not cover: a session's own mode, a user's own settings, local settings that git does
not track and the product's behaviour ([UNVERIFIED]); the rule `unasked` reads none of them. A session whose
mode does not ask can still run a command.

Branch protection: the ruleset was read back on Dec 30
([the stored answer](../../../agents/results/audit-dec30/evidence/branch-ruleset.json)). Whether it stands
today is [UNVERIFIED]: only GitHub shows it.
