# The orchestrator, the audit of Dec 31: what the tracing of the audits' findings left over

## The guides say what the stored evidence cannot show, and what the tracing of the findings left over
team: docs
owner_team: documentation
priority: normal
size: small
seen: 1
needs_owner: no
evidence: three QA agents traced each of the 156 findings of the audit's three stored audits at `522d1aa4` (Dec 31, 09:39 to 09:46 UTC): 11 had no end anywhere and 16 were carried only in part. The points of this ticket: BAL-F5, BAL-F9 and balance-missed-1 (balance), ART-F4, ART-F6, ART-F8, ART-F9 and ART-O4 (art), player-experience-missed-3, G-DOC-2 and G-ORC-6 (the orchestrator and the documents). Checked again by the orchestrator: `agents/results/gym_attempts.csv` holds the games `all54`, `r2x54`, `r3x54`, `r4e`, `r4f` and `r4s` and none of `r5b`; 38 stored tables of fights (60,526 rows) have no `config` column and no settings file; `balance_r2x54.md`, `balance_r3x54.md` and `monotype_ui_options.py` were taken out on Dec 27 with DOC-002 (`16d4482c`, `0c49bec5` on GitHub), so a finding that calls them unrecorded is wrong
paths: agents/sim/README.md, agents/teams/README.md, agents/teams/balance.md, agents/teams/ui.md, agents/teams/docs.md, docs/NEXT_SESSION.md, agents/results/audit-dec30/risks.md, docs/ops/reference/unsafe-paths.md
tests: python3 tests/docs_check.py; python3 agents/orchestrator/reference.py --check; python3 agents/orchestrator/check_config.py

### What
The next session begins with the teams reading stored evidence, and the guides do not say what that evidence
cannot show. The balance team's first source is a table of real games that were all played before the bosses were
changed on Dec 29. Thirty-eight older tables of fights hold no word of what made them. Old tickets cite two
reports and a script that a clean-up took out. Beside that, four small facts that the audit measured or found
stand only in its own records: what it costs to ask an agent again, how an agent's tokens can be told apart, that
no round is on record in which a lead named sheets for an inspector, and that round 4's interviewers ran on
another model than the seat has now.

### Expected outcome
Who reads a guide of a team learns there what the evidence covers and what it does not. No rule is new: each
sentence is a fact with its source, and what a rule would have to say is left to the owner's points.

### Proposed change
- `agents/sim/README.md`: the 38 tables without a settings file, and that no later fight can be matched with them.
- `agents/teams/balance.md`, step 1: which rounds the real games are from, that all were played before BAL-034,
  and where the two reports are that old tickets cite.
- `agents/teams/ui.md`: the script of decided options went on Dec 27.
- `agents/teams/README.md`: an agent is known in the cost table only by the words it was started with; what asking
  an agent again cost; no round on record shows the way pictures are to be looked at; round 4's interviewers.
- `agents/teams/docs.md`: the two sets of pages and the six that a script writes.
- `docs/NEXT_SESSION.md`: one clause beside the table of real games.
- `agents/results/audit-dec30/risks.md` and the page written from it: what rules alone hold, for paths 9 and 11 and
  for the art teams' generators.

### Accepted when
- Each added sentence is found true against the file, the commit or the table it names.
- The three checks named under `tests` pass.
- A reviewer that did not write them has read the sentences, and also the four commits of this audit whose
  document edits no record shows as read (`6be0ba49`, `c6d08474`, `a17f0343`, `e58dd02e`).

## A brief for the player-experience team: what its seats read after a play test and what they hand in
team: docs
owner_team: documentation
priority: normal
size: normal
seen: 1
needs_owner: no
evidence: agents/results/audit-dec30/audit/leads.json, player-experience: PLA-F7 (confirmed in part) and owner question 4 ("who writes the brief"), which was never put to the owner; the tracing of Dec 31. `agents/config/models.yaml` holds six seats of the team; three of them (research lead, playtest coordinator, research analyst) are named in that file, in the guide's table and nowhere else. The owner keeps the seats and gives each a first task (O79)
paths: agents/teams/player-experience.md, agents/teams/README.md, docs/README.md
tests: python3 tests/docs_check.py; python3 agents/orchestrator/check_config.py

### What
Every lens team has a brief in `agents/teams/`. The owner's team player-experience has none of its own: its lead
works from the briefs of text and story, and three of its seats have a model, an effort and a role file, and no
sentence that says what they read, what they do and what they hand in. A play test is what the owner plans next.

### Expected outcome
One page that a started seat can work from: for each of the team's seats its inputs (the round's digest, the
interviews by topic, the reports, the tables), its output with its length, and what it may not do.

### Proposed change
Write `agents/teams/player-experience.md` in the form of the other briefs, from what exists: the cycle, the
digest by team, the interviewer's topics, the request for a play test and the seats table. No seat, model, effort
or rule is new. Where the guide does not say who does a thing, the page says so and the owner is asked.

### Accepted when
- A reader who knows only the page can say for each seat what it reads and what it hands in.
- Every command and file the page names exists; the settings check and the documents check pass.
- It is written before the first play test's evidence is read.

## The simulator's fingerprint of a fight leaves out the program that steers the emulator
team: tools
owner_team: engineering
priority: normal
size: small
seen: 1
needs_owner: yes
evidence: agents/results/audit-dec30/audit/leads.json, balance: BAL-F6 (confirmed in part); the tracing of Dec 31; `agents/sim/sim.py`, `settings_of()`: the hash is of the mode, seed, skill, switches, the ROM, the save file, the team shapes, the emulator program and the two scripts `sim.py` and `real_teams.py`. It imports `agents/mcp/mcp_server.py`, which starts the emulator with `agents/mcp/harness.lua`; neither is in it. Neither file was changed during the audit (`git log d5928b57..a5f4a654`: no commit)
paths: agents/sim/sim.py, agents/sim/README.md
tests: python3 -m unittest discover -s agents/sim/tests

### What
Rows of fights are added up when their fingerprint (`config`) is the same, and kept apart when it is another. Two
files through which the simulator starts and steers the emulator are not in it. The players' tools change the same
two files. After such a change the fingerprint stays as it was, so fights made before and after it would be added
up as equal, whether or not the change alters a fight.

### Expected outcome
A change of the program that steers the emulator gives the fights made with it another fingerprint.

### Proposed change
`settings_of()` takes the two files' hashes beside those of the two scripts. The file `sim.py` changes with it, and
its own hash is part of every fingerprint, so this waits for the owner and belongs into the same change as TLS-136.

### Accepted when
- With one byte changed in either file, the settings file of a run names another configuration; with nothing
  changed, the same one.
- The simulator's guide says what the fingerprint covers.

## Two role files forbid the one ticket command that their checks need
team: tools
owner_team: engineering
priority: low
size: small
seen: 2
needs_owner: yes
evidence: agents/results/audit-dec30/audit/groups.json, G-QA, missed by the auditor (found by its verifier); the tracing of Dec 31. `.claude/agents/qa-release.md`, step 1, and `.claude/agents/code-reviewer.md`, step 2, say "run no `agents/tickets/ticket.py`"; the check `tickets`, which every change asks for (`agents/config/test-routing.yaml`, `always`), is `python3 agents/tickets/ticket.py check`, which only reads. In the audit some QA agents left that check out and said so, others ran it
paths: .claude/agents/qa-release.md, .claude/agents/code-reviewer.md
tests: python3 agents/orchestrator/check_config.py

### What
A QA agent is told to run the checks a change needs and is told not to run the script that one of them is. It
either leaves the check out or breaks a line of its role file.

### Expected outcome
The two role files say which ticket command an agent may run: `check`, which writes nothing.

### Proposed change
In both files "run no `agents/tickets/ticket.py`" becomes "run nothing of `agents/tickets/ticket.py` but `check`,
which only reads". Nothing else in them changes. The owner's yes comes first: the role files are the owner's.

### Accepted when
- The settings check passes with the two files.
- A reviewer reads the two sentences beside the script's `check` and finds no write in it.
