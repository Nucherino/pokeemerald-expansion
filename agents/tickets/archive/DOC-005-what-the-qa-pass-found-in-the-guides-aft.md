---
id: DOC-005
team: docs
owner_team: documentation
title: What the QA pass found in the guides after the batch: a lead that still files, what an agent's shell can start, who may run the one allowed command
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: QA pass, Dec 29 (an agent that built and reviewed none of the batch)
evidence: agents/teams/README.md lines 3, 41 to 47, 60, 79; agents/teams/bugs.md:10; agents/tickets/README.md:40
depends_on: unknown
paths: `agents/teams/` (the guide and the briefs), `agents/tickets/README.md`, `agents/README.md`, `docs/README.md` (one sentence), `.claude/agents/coder.md`, `.claude/agents/senior-coder.md`.
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 353086
---

## What
After TLS-092 and DOC-004 were merged, with the orchestrator's own edits on top, the QA pass read the guides against
the role files and the code. Still wrong:
1. `agents/teams/README.md`, a round's step 3: "the lead ... files tickets", and its first line: "each team ... files
   tickets". The role file and the roles' table say a lead proposes and the orchestrator files. The briefs say "File a
   ticket when", "Before filing", "file it as a wish" (`balance.md`, `bugs.md`, `ui.md`, `animation.md`,
   `sprites.md`), and `agents/README.md` says "a team lead turns them into tickets".
2. The same guide, a round's rule 8: tokens per round are "counted by `agent_cost.py`". That script reads the
   session's agents only. A round's players are separate sessions, counted by `playthrough.py` itself, and they are
   most of a round's cost.
3. "What an agent can really do": "an agent ... cannot start another agent", and then "it can run any command". With
   a shell it can run the `claude` program, or the players' launcher, which starts paid sessions. The guide does
   not say so.
4. The same paragraph: "a machine of the fleet may run one command unasked". The setting (`.claude/settings.json`)
   is the project's: every session in a checkout of this repository may run `agents/players/fleet.sh play` without
   being asked, the orchestrator's and its agents' too, and that command starts paid players.
5. `agents/teams/bugs.md` tells the lead to write the failing case as a test in `tests/unit/monotype.c`; the role
   file says a lead never edits `tests/unit/`.
6. `agents/tickets/README.md`: `done` means "on `master`". The tickets of Dec 29 are merged into `dev` and
   closed; `master` is still at the audit's commit: this session pushes its own branch and `dev`.
7. The coder's role files say "never on `master`"; the guide says a coder never commits to `dev` or `master`.
8. `agents/tickets/README.md`, `tokens`: "what building and reviewing it cost". A ticket the orchestrator builds
   itself (TLS-093) holds only its reviewer's tokens: the orchestrator's own work is not in an agent's record.


## Proposed change
Put each right where it stands, in plain words, changing as little as possible.
1. A lead proposes; the orchestrator files. The briefs' headings become "Propose a ticket when" and the like.
2. Per ticket and per agent of the session: `agent_cost.py`. A round's players: the numbers `playthrough.py` prints.
3. and 4. Say both plainly: no tool to start an agent, but a shell that could start one; the one command that every
   session of the project may run unasked, and that it starts paid players. A rule holds both back, not a lock.
5. The lead describes the failing case so that a coder can write it as a test.
6. `done`: merged into `dev`, documents updated; `dev` reaches `master` in batches, and the handoff says which
   tickets are not there yet.
7. The role files say `dev` and `master`.
8. `tokens`: what its agents cost; the orchestrator's own work on it is not in the number.
Built by the orchestrator; read by an agent that did not write it.

## Accepted when
- `python3 tests/docs_check.py` and `python3 agents/orchestrator/check_config.py` end with 0.
- No sentence in the guides, the briefs or the role files says that a lead files a ticket or edits a test, and
  each of the eight points above is put right or named as left, with the reason.

## Paths
`agents/teams/` (the guide and the briefs), `agents/tickets/README.md`, `agents/README.md`, `docs/README.md` (one
sentence), `.claude/agents/coder.md`, `.claude/agents/senior-coder.md`.


## Log
- Dec 29, orchestrator: built it (the eight points).
- Dec 29, reader (an agent that did not write it): changes needed; 3 must fix, 5 should fix, 4 notes. Must: "no tool that starts another agent" was said of every agent, though one started without a role file is offered the tools that start cloud sessions; two more sentences where a team "files" (`agents/teams/README.md`, `docs/README.md`); the handoff does not yet name the tickets that are not on `master`. Should: the players' column is `ktok` in the printed report; interviewers and the machines' own sessions are counted elsewhere or nowhere; name the withheld tools; two briefs told the reader to edit scripts under `app/`; the coder's description still said `master` only.
- Dec 29, orchestrator: all put right; the handoff names the tickets in the same push. "What an agent can really do" is now three measured points and a conclusion. Left, named here: the picture `docs/team-setup.html` still says leads file tickets (it is dated as round 4 ran, and is redrawn with the four teams); a round's step 6 says `dev` is pushed to `master` once for a batch, which is the owner's rule in `CLAUDE.md`, while this session pushes only its own branch and `dev`. The reader's note on `fleet.sh` is TLS-095. `docs_check.py` and `check_config.py` pass.
