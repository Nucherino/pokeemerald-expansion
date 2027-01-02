# The teams

Each team looks at one side of the game and proposes tickets for [`../tickets`](../tickets/BOARD.md). The orchestrator (the
Claude session the owner talks to) starts a team, reads its report, reviews what gets built and brings the owner the
decisions. A round starts only when the owner says so.

| Team | Looks for | Reads first (no tokens) | May cost tokens | Brief |
|---|---|---|---|---|
| balance | fights too hard or too easy against the win targets | the simulator, the tables of finished games | real first tries by players | [balance.md](balance.md) |
| bugs | things that break or block the game | test suite, smoke test, story check | players | [bugs.md](bugs.md) |
| ui | screens that are unclear, crowded or broken | sheets of screens from a saved game | an inspector per sheet | [ui.md](ui.md) |
| text | typos, lines that overflow, lines that say the wrong thing | the story check's sheets of text boxes | an inspector per sheet | [text.md](text.md) |
| animation | moves that should feel stronger | sheets of a move's frames | an inspector per sheet | [animation.md](animation.md) |
| sprites | sprites that are misplaced, clipped or the wrong colour | the players' album sheets | an inspector per sheet | [sprites.md](sprites.md) |
| story | scenes that contradict each other, stretches with nothing to do, people and villains without reasons | `docs/STORY.md`, the story check's steps, the players' reports | a researcher; players, for pacing | [story.md](story.md) |
| maps | places without a look of their own, dead ends, walks back that add nothing, places the story lacks | the game's map files read as data, the players' album sheets | an inspector per sheet; a researcher | [maps.md](maps.md) |
| docs | documents that no longer match the code | the diff since the last round | a doc-keeper | [docs.md](docs.md) |
| tools | faults of the players' own tools, so they are not taken for game bugs | the tools' checks, hint and stuck logs | a coder per fix | [tools.md](tools.md) |
| release | a patch people can play | release build, smoke test on it, showcase | none | [release.md](release.md) |

There is no team of coders: any approved ticket goes to a `coder`, whichever team proposed it.

Each team belongs to one of the owner's teams (`owner_team` in a ticket). Four of those have a lead: art (ui,
sprites, animation, maps), player-experience (story, text), balance (balance) and engineering (bugs, tools). Docs
belongs to documentation and release to qa, which have none. In a proposal round one lead leads all the teams of
its owner team, and the engineering lead leads the documents too ("A proposal round").

The whole setup in one picture: [`docs/team-setup.png`](../../docs/team-setup.png).

## The goal, and what each part does for it

The owner's goal, in their words (Jan 2, 2027): "your goal is to make the best ROM hack ever made, make sure your
agents and teams understand your goal and how their mission impacts the system." The orchestrator puts the goal
and the seat's own line from this table into every brief it hands out.

What "best" means here is what a player meets: a game that never breaks, is fair and hard in the right places,
reads and looks like one game, and gives each of the 18 types a run of its own worth playing to the end. Nobody
can check that alone, so each seat holds one part of it, and a part that is done carelessly is met by a player.

| Seat or team | What it does for the goal | What a player meets when it is done badly |
|---|---|---|
| balance | every boss is a fair fight for every type, at the level a player really has | a wall nobody of one type gets past, or a boss that falls over |
| bugs, tools | the game never breaks, and the tools tell a game's fault from their own | a crash, a blocked road, or a fix of something that was never broken |
| story, text | the player knows why they go somewhere, and every line says what is true | a scene that contradicts another, a hint that sends them wrong |
| ui, sprites, animation, maps (art) | the game looks like one game, and a screen says what it must at a glance | a screen that looks pasted in, a sprite that does not belong |
| docs | the next builder reads what is true | a change built on a rule that no longer holds |
| lead, analyst | proposals come from evidence, and the owner gets a clear choice | work on what nobody needed; a decision made on a guess |
| coder, senior-coder | one ticket, built as written, with the test that fails without it | a fault that comes back, because nothing watches for it |
| reviewer | the last reader who tries to make the change fail before a player does | the fault the builder could not see in their own work |
| QA | runs it again, in a checkout of its own, and believes no report | "passed" that was only claimed |
| inspector | looks at the picture, so that a screen is judged by what it shows | a cut-off word on a screen everyone "checked" |
| check machine | the whole story is played through before every landing, in parts | a story step that broke three changes ago |
| player, caretaker | the only evidence of how the game feels to play: levels, walls, what was missed | a game tuned to numbers nobody ever played |
| release | a patch that works on a visitor's first try | the best game, and a download that does not start |
| orchestrator | the parts fit: the right work in the right order, the owner's decisions asked once and kept | good parts that do not make one game |

## Who does what

| Role | Runs as | Does | Never |
|---|---|---|---|
| Owner | the person | decides what the game should be; starts rounds; says yes to balance, story, wild lists, new maps, new art, redesigns | |
| Orchestrator | the main Claude session | starts every agent (leads, inspectors, coders), reviews every change, merges, keeps the documents and the board current | builds a `needs_owner` ticket before the yes |
| Team lead | `team-lead`: Opus, high effort | runs the team's scripts, reads digests, proposes tickets in its report (the orchestrator files them); in a proposal round it leads all the teams of one of the owner's teams | changes the game, starts players, a simulator run or other agents, runs `ticket.py` |
| Analyst | `analyst`: Sonnet, high effort; some seats differ ("The seats") | analyses stored evidence for one team, returns findings and proposals; as a team's researcher in a proposal round it also reads the web ([research.md](research.md)) | changes anything, starts a simulator run or a player |
| Artist | `artist`: Sonnet, high effort; the art director differs ("The seats") | proposes and validates art; as a team's researcher in a proposal round it also reads the web ([research.md](research.md)) | puts new art into the game |
| Inspector | `inspector`: Sonnet, low effort; the style reviewer differs ("The seats") | looks at pictures for a lead (the orchestrator starts it), returns a short list; as the style reviewer it accepts a new picture or sends it back ([art-style.md](art-style.md)) | files tickets itself; as the style reviewer, draws |
| Coder | `coder`: Sonnet, high effort | builds one small or normal ticket and runs its checks | commits to `dev` or `master` |
| Senior coder | `senior-coder`: Opus, medium effort | builds a hard ticket, or one a coder could not finish | |
| Doc-keeper | `doc-keeper`: Haiku, medium effort; more for the architecture's documents ("The seats") | fixes documents after a merge | changes the game |
| Code reviewer | `code-reviewer`: Sonnet, medium effort | reads one change it did not build against its ticket, tries to make it fail, reports findings | changes or approves anything |
| QA | `qa-release`: Sonnet, high effort | checks merged work it neither built nor reviewed, in a checkout of its own; runs the checks again | commits to the branch the work is on |
| Player | Haiku, high effort, started by `agents/players/playthrough.py`; "The cycle", step 5, says which games Sonnet plays | plays like a person and reports through the `bug` tool | reads the code |

The roles are defined in [`.claude/agents/`](../../.claude/agents), and
[`agents/config/models.yaml`](../config/models.yaml) holds the seats in force (the owner's table, decided Dec 30):
every seat with its model and effort, the role file that serves it, and the launchers' own defaults. "The seats"
below says the same. A role file has one model and one effort: it carries the setting most of its seats have, and
where a seat's own differs the orchestrator gives the seat's model and effort at each start. `check_config.py`
fails when a role file, a seat's launcher or a table here says something else, when a seat has no role file and is
not one of those listed without, when a launcher sets a model or an effort in a second way (in a Python launcher a flag
named once more, even in a comment, counts; an unquoted flag and its value inside a command written as one string
can take the place of the one in `playthrough.py`'s usage line and is not seen, nor are some other forms that the
script's first lines name), or when one of the project's two settings files, the head of a command's or a skill's
file under `.claude/`, or another tracked script sets a model or an effort.
In a script it finds the client's variables for them, and the flags (`--model`, `--fallback-model`, `--effort`, `-m`)
only where the script names the program as `claude`. That search of scripts does not read the game under `app/`
(`app/dev_scripts/` it does), `tests/`, `agents/orchestrator/tests/` or `check_config.py` itself; the search for the
retired model table's names does read `tests/`. The search of scripts does not find a flag put together at run time
or handed to another script that passes it on, or `-m` before a word that is neither a model's name nor a
variable named for one.
It also fails when a role file in `.claude/agents/` writes one of the keys it compares (`name`, `model`, `effort`,
`maxTurns`, `disallowedTools`, `tools`) other than on a line that starts with it, or when YAML's reader, where the
PyYAML package is installed, cannot read that head or takes from it a value that does not pass.
The search of heads does not find a head that does not start on the first line, a file in UTF-16, or what is behind
a link (a tracked link in or in place of a `.claude/` folder is a fault of its own). It finds a key written with
YAML escapes, a tag, an anchor or `?`; without the PyYAML package, some rarer forms that only YAML's reader knows
are not found. Nor does the check see a model typed
on a command line, put into a job, given at an agent's start or held in a user's own settings, commands or skills.
Run by hand, neither `playthrough.py` nor `batch.sh` has a default model: a start names it. The effort, unless
named, is low in `playthrough.py` and high in `batch.sh`. For `playthrough.py`, `models.yaml` says `none`; for
`batch.sh` it says the seat's own model, which `check_config.py` wants there and which never reaches the launcher.
Rounds are started through `batch.sh`.

**What a role file gives its seat.** A seat that does not build (every role file but `coder` and `senior-coder`) names
its tools on the `tools` line of its role file (the owner's yes of Dec 30), and is to be given no other: none that
sends a message, publishes or starts an agent, none of a connector and none of the repository's `gba` server. Only
`artist` and `doc-keeper` have the tools that edit files, and the inspector has no shell. A shell can write, so the
list narrows what a reviewer, QA, an analyst or a lead holds and does not make it unable to change a file.
`check_config.py` fails when such a file has no `tools` line or names tools with a `*`. The probe below was made
before the lists, so it does not show what a seat is offered with one.
The inspector's line names `ToolSearch` too, and on Jan 1, 2027 the runtime gave it none: it was offered `Read` and
`Glob` alone, with nothing to load later, which is the likely reason. The seat probe passes such a seat and says
`no tool search` ([that day's result](../work/ideas-1/probe-jan01/README.md), written before the probe did so).

Claude Code watches `.claude/agents/` while a session runs: a role file that is added or changed there counts from the
next start of an agent on, with no restart (its documentation, `code.claude.com/docs/en/sub-agents`, read on Dec 31,
2026; and seen that day: a session that had begun before `analyst.md` and `artist.md` existed started both by their
names). The exception it names is a folder added with `--add-dir`, which is not watched. It did not hold once: on Jan 1,
2027, in a cloud session begun before `code-reviewer.md` got its `tools` line, a reviewer started after the change was
still offered tools outside the line, and the session had not listed its agents again. The cause was not established.
So what a changed header gives its seat is checked from a session begun after the change. Resumed in that same
session, the reviewer was held to its list. Where a role file is not there or
does not load, start a general-purpose agent with the file's text as its brief and the seat's model and effort. Such an
agent is not held by the role file's header: it has no list of tools, and it is offered the tools that start cloud
sessions and scheduled tasks, which every role file withholds (`python3 agents/orchestrator/check_config.py`). Only the
orchestrator starts those; say so in the brief.

**What an agent can really do.** Three things, each measured on Dec 29.
- No agent the orchestrator starts has the tool that starts another agent of the session, so the orchestrator starts
  every lead, inspector, coder and reviewer itself.
- The tools that start cloud sessions and scheduled tasks: an agent started from a role file is not offered them.
  Measured on a scratch project, and on Dec 30 with the real tools: one cloud session, begun after the role files had
  got the line that withholds them, started each of the 25 seats that had a role file then once. For each, the runtime's
  own list of withheld tools held all six names (five tools and the server that starts cloud sessions), and none of
  them was loadable, came back from the seat's tool search or was named by the seat as one it has
  ([the probe's result](../results/audit-dec30/probe/README.md)).
  Not measured: what a seat is offered in another kind of session, or after the runtime changes. An agent started
  without a role file, such as a reviewer in a workflow or the general-purpose agent above, is offered them.
- Every agent but a player, an interviewer (below) and the inspector (above) has a shell, and a shell can run any command on the machine:
  the emulator, the `claude` program itself, and the players' launcher, which starts paid sessions. The project's settings (`.claude/settings.json`) let
  no command run without a question (the owner's yes of Dec 30; until then they let `agents/players/fleet.sh play` run
  so, for the fleet's machines). That rule does not reach a machine's own `settings.local.json` in `.claude/`, a
  user's own settings or a session's permission mode, and a session whose mode does not ask can still run that
  line. Since TLS-099 it starts players only for a job the orchestrator has authorized on `dev` with the owner's
  dated yes ([`docs/WORKFLOWS.md`](../../docs/WORKFLOWS.md), "Players"); an empty list starts none. The launchers behind it
  (`batch.sh`, `playthrough.py`) still start players for whoever runs them.

So what keeps an agent from starting sessions is a setting where it has a role file, and for the rest a rule (the
sentence in its role file or brief, and "players only on the owner's word"): not a lock. A player is held more
tightly: `playthrough.py` starts it with no tools but the game's (the list is in the script, and a novice gets no
type chart), and the interviewer with none at all.

**What a role file tells its seat about commands that work through a folder.** Every role file holds the paragraph
below (the owner's yes of Dec 30). The orchestrator, the player, the interviewer and the caretaker have no role file
("The seats"); a player and an interviewer have no shell either (above). The paragraph's words are kept in
`check_config.py` (`FOLDER_RULE`), which fails when a role file in `.claude/agents/` or this guide does not hold them
word for word, as a paragraph of their own. An agent started without a role file has them only if its brief says so.

A command that works through a folder and everything below it (`chmod -R`, `rm -r`, `find` with `-delete` or `-exec`,
`git clean`, and any other like them) is run only with an absolute path that begins with your own scratch folder or
your own worktree and has no `..` in it, and only after `test -d` on that path has succeeded. Never give it a relative
path or `.`. Never give it a variable that could be empty (with `D` empty, `rm -r "$D/old"` removes `/old`). Never run
it after a `cd` whose failure the line does not stop at: write `cd X && ...`, not `cd X; ...`. A script of several
lines begins with `set -eu`. Nothing outside your own scratch folder and worktree is yours to change; if a command of
yours did change something there, report that first, with the command and the time.

**Why Sonnet at high effort for code.** Opus costs twice as much per token, and medium effort does not halve the
tokens a change takes, so Sonnet at high effort is the default. Opus at medium effort is for tickets marked `hard` and
for second tries, where one right answer is cheaper than three wrong ones. This is a starting rule, not a measurement:
the orchestrator reads each ticket's tokens from its agents' own records with
`python3 agents/orchestrator/agent_cost.py FOLDER --by-ticket` (builder, reviewer and fixer together; tickets from
before Dec 29 have a coder's own number or none), and the rule changes when the numbers say so.

### The seats

The owner moved the balance lead and the engineering lead to Opus on Jan 1, 2027, to spare the Fable family's own allowance; the art lead and the player-experience lead stay on Fable for now. The role file `team-lead` says Opus, so the orchestrator gives Fable at each start of those two.

| Seats | Runs with | Role file |
|---|---|---|
| balance.lead, engineering.lead | Opus, high effort | `team-lead` |
| player-experience.lead, art.lead | Fable, high effort | `team-lead` |
| balance.research-lead, player-experience.research-lead, engineering.architect | Fable, high effort | `analyst` |
| balance.simulation-analyst | Fable, medium effort | `analyst` |
| balance.encounter-analyst, balance.experiment-analyst, player-experience.playtest-coordinator, player-experience.research-analyst | Sonnet, high effort | `analyst` |
| art.art-director | Fable, high effort | `artist` |
| art.sprite-artist, art.animation-artist, art.environment-artist | Sonnet, high effort | `artist` |
| art.visual-qa | Sonnet, low effort | `inspector` |
| art.style-reviewer | Opus, medium effort | `inspector` |
| engineering.gameplay-programmer, engineering.infrastructure-programmer, engineering.graphics-programmer | Sonnet, high effort | `coder` |
| engineering.senior-coder | Opus, medium effort | `senior-coder` |
| engineering.code-reviewer | Sonnet, medium effort | `code-reviewer` |
| documentation-routine | Haiku, medium effort | `doc-keeper` |
| documentation-architectural | Sonnet, high effort | `doc-keeper` |
| qa-release | Sonnet, high effort | `qa-release` |
| orchestrator | Fable, session effort | none |
| player-experience.player | Haiku, high effort | none |
| player-experience.interviewer | Haiku, medium effort | none |
| caretaker | Haiku, medium effort | none |

A seat that has never worked is kept, and gets a first small task in the next round of its team, so that there is a
number for it (the owner, Dec 30, 2026). This starts no round: a round starts on the owner's word.

## A round

1. The owner names the team (and the budget, if any).
2. The orchestrator starts one `team-lead` with the team's name and the round's question.
3. The lead works through its brief, cheapest source first, and ends its report with a proposals file (`agents/tickets/README.md`); the orchestrator saves it and files it with `ticket.py propose`, which numbers the tickets. If it needs players, it says how many and why; the orchestrator asks the owner.
4. The orchestrator checks the proposed tickets (real? a duplicate? already known not to be a fault?), brings the owner those marked **Owner** and records each yes with its day and words (`ticket.py yes`); a ticket that needs one does not become `approved` without it. For the animation team, before the owner picks, each proposal gets a trial build: an artist the orchestrator starts makes it in a worktree of its own, and it is never merged; it is not the ticket's build (the owner, Dec 30, 2026; [animation.md](animation.md), "Before the pick").
   **A new picture: kit, reviewer, owner.** Before the owner sees one, the orchestrator starts a style reviewer on it, for a person on what the style kit made of it; one that is sent back goes to the artist again, three rounds at most ([art-style.md](art-style.md)).
5. Approved tickets go to coders: one ticket to a coder. The standard is a cloud machine for each builder, ten at once at most, counted in one pool of ten machines with the check machines (the owner's standing yes of Jan 1, 2027, with no end day: "set the number to five builders at once, sharing the pool of five machines with the check machines, make this the standard going forward with a standing yes approval from me"; raised from five to ten later that day, after the owner's "You have free rein to as manyVMs as you need"). A builder's machine runs the ticket's builder and its reviewer, two different agents, and the ticket's own tests; the whole test suite runs once for the batch, at QA and at the landing, and QA stays a third agent on the merged batch. The first run is one machine, then five. The machine's brief is [`BUILDER.md`](../orchestrator/BUILDER.md); the order of the steps is in [`docs/WORKFLOWS.md`](../../docs/WORKFLOWS.md), "Builders on machines of their own". Until that first run has passed, and whenever a ticket is built on the orchestrator's machine, builders work as follows. There each coder has its own git worktree. Several coders work at once only when the paths their tickets name do not overlap, three at most on one machine (the build needs its four cores). A coder that puts a review's findings right takes one of those three places, and so does an artist's trial build. Writers of documents (the doc-keeper seat) work beside them, each in a worktree of its own, while no file of a writer's is a coder's or another writer's (the owner's decision, Dec 30). The documents of one batch have one writer at a time, and one reviewer reads them (the owner, Dec 30, 2026). Reviewers and QA change nothing and are not counted. The orchestrator keeps the count.
   `sh agents/teams/worktree.sh ID` makes the folder with the finished build in it. It refuses when that build is not of
   the commit (a change or a new file under `app/` not committed, a file there newer than the ROM, a file taken out
   of `app/` by a commit made after the ROM was written, or a ROM older than the folder's own log of commits) and says
   what to do. It goes by the files' times and git's log, so it does not see a ROM whose time was set by hand.
   Coders do not run `ticket.py` there (it refuses to write in a worktree): a coder gives its log line in its report,
   and the orchestrator writes it into the ticket and moves it on. A reviewer's or QA's verdict it writes with
   `log --verdict ... --commit SHA`; the moves to `review` and `complete` then name the commit too
   ([`agents/tickets/README.md`](../tickets/README.md), "A verdict and its commit"). A ticket names its builder,
   its reviewer and its paths before it is built; the tool refuses one name as both and a second ticket on a path
   that is being built.
6. A `code-reviewer` that did not build the change reads it against its ticket and tries to make it fail; the orchestrator decides on its findings and has them fixed (its own work gets the same review). After an accept, `python3 agents/orchestrator/workflows/after_accept.py merge ID --worktree PATH --message FILE --accept FILE` makes the change one commit, runs the checks given with `--check` and moves the ticket to `review`, and `after_accept.py close ID --commit SHA --ready FILE` closes it after QA ([the folder's guide](../orchestrator/workflows/README.md), "After a reviewer's accept"). Before the change goes to `dev`, `python3 agents/orchestrator/pre_push.py` runs the checks its paths need and keeps their records, and the hook asks for them ([`docs/WORKFLOWS.md`](../../docs/WORKFLOWS.md), "Which checks for which change"). The records are for one commit, so the work reaches `dev` by fast-forward; a merge commit needs the checks run again for itself. Once after each batch's merges and before QA, the orchestrator runs the whole folder of its own tests (`python3 -m unittest discover -s agents/orchestrator/tests`: a script, no tokens, six to nine minutes); the push gate at the landing stays the last line of defence (the owner, Dec 30, 2026). The orchestrator's own practice, not the owner's ruling: a test found to depend on what else runs on the machine is named in each record and run alone once the machine is quiet, and merges go on, until a ticket has put it right. `qa-release` checks a merged batch in a checkout of its own; a ticket closes only on its `ready`, unless every path of it is a document or a record ([`agents/tickets/README.md`](../tickets/README.md), "When QA is asked"). `dev` goes to `master` once for a batch, checked by the same gate; GitHub refuses a force-push to either branch and its deletion, and GitHub's own checks are off ("The checks on GitHub"). A `doc-keeper` is started if documents were not updated with the change.
7. The round's cost and yield go into [`../results/rounds.md`](../results/rounds.md): tokens, tickets filed, tickets that were real.

## A proposal round

A round that only reads, researches and proposes. Nothing is built and the game does not change. It starts on the
owner's word like any round, and the owner's teams may work side by side in it (the owner, Dec 31, 2026).

What may run beside it (the owner, Dec 31, 2026):

- **a simulation**, on the orchestrator's own machine under the owner's standing yes ("The cycle", step 4), only for
  a number that an idea needs and nobody has yet, such as a League at level 90 or 95;
- **a small player test**, only where an idea cannot be judged without one, each on the owner's own yes for it.

Anything else such a run would add is written as a request to the owner.

| Owner team, and its lead's seat | Its teams | Each team's researcher: a seat that exists ("The seats") |
|---|---|---|
| art, `art.lead` | ui, sprites, animation, maps | ui: `art.art-director`; sprites: `art.sprite-artist`; animation: `art.animation-artist`; maps: `art.environment-artist` |
| player-experience, `player-experience.lead` | story, text | story: `player-experience.research-lead`; text: `player-experience.research-analyst` |
| balance, `balance.lead` | balance | `balance.research-lead`; the three analysts of balance read the stored tables |
| engineering, `engineering.lead` (it leads the documents too: the owner, Dec 31, 2026) | bugs, tools, docs | bugs, tools: `engineering.architect`; docs: `documentation-architectural` |
| qa: no lead, the orchestrator reads its reports | release | none |

1. **The owner** names the question and what the round may cost.
2. **Scripts first.** The orchestrator has each team's evidence made by the scripts its brief names (tables,
   sheets, lists) and cuts a large inventory into parts.
3. **Audit.** For each team an agent of its owner team's seats (an analyst, an artist; for docs a doc-keeper)
   reads that evidence against the team's brief and reports what is there, what is weak and what is not known. One
   agent a part: an agent that reaches its seat's limit of turns is ended, and it may then report nothing (seen
   with a writer of documents in the audit of Dec 30), so a part is small enough to end well before the limit
   (`agents/config/models.yaml` gives each role file's).
4. **Research.** Each team's researcher looks at what other hacks do and what their players say
   ([research.md](research.md)), and returns its rows for the round's source list and, for art from outside, its
   rights list; the orchestrator writes them in.
5. **Proposals.** Each lead reads its teams' audits and research as reports, never the raw material, and writes
   its proposals file. Where teams depend on each other the order is: the story's needs first; then maps, text and
   balance answer them; the look (ui, sprites, animation) follows. They meet in one campaign brief that the
   orchestrator keeps, not in messages between agents.
6. **Review.** An agent that took no part reads each proposals file, checks its evidence and its sources, and looks
   for what was not considered, with research of its own. A proposal of story, maps or balance that changes the
   campaign gets two reviews, one of them by the research lead of another owner team.
   **A new picture: kit, reviewer, owner.** A picture a proposal would show the owner goes to a style reviewer first, a person's through the style kit before that ([art-style.md](art-style.md)).
7. **QA** (`qa-release`) reads the reviewed proposals: are they true to the repository, complete, sourced, able to
   be tested, and do they fit each other? For each major proposal it also does research of its own
   ([research.md](research.md)): one other approach, and what another part of the community says, neither one
   already cited by the lead or a reviewer. Its word says a proposal is fit to be decided on. It is not the owner's
   yes.
8. **Whole options.** For a question about the whole campaign the orchestrator puts the accepted proposals together
   into at least three options, each a game that hangs together, and names where proposals cannot stand together.
9. **Filing.** The orchestrator files the proposals (`ticket.py propose`): every one that changes the game with
   `needs_owner: yes`, in the state `proposed`. It approves none of them. The owner picks, and a ticket is built
   only after its dated yes ("A round", steps 4 to 6). An idea that a review rejected or QA found not ready gets no
   second try and no ticket: the owner sees it in a short list with the reasons and may ask for it (the owner, Dec 31,
   2026).
10. **Records.** What an agent did not reach is named in the round's report and never counted as covered ([the scripts'
    guide](../orchestrator/workflows/README.md), "When a step did not finish"). The round's cost goes into
    [`../results/rounds.md`](../results/rounds.md), with the proposals filed and how many the reviews and QA sent back.

**A round's working papers.** While a round runs, its papers (the campaign brief, the source list `sources.csv`,
the rights list `rights.csv`, audits, research reports, reviews) are kept in `agents/work/ROUND/` and committed as
they grow ([`../work/README.md`](../work/README.md)). A file under `agents/results/` is stored evidence and may not
change once it is on `dev` (`tests/evidence_check.py`, apart from the few files its list `ALLOWED` names), so nothing
that is still being written goes there. When the round ends the orchestrator moves the papers to
`agents/results/ROUND/` in one commit.

## The cycle

The order in which rounds follow one another. On Dec 31, 2026 the owner asked for rounds that work from the code
and research alone between play rounds, and left the order to the orchestrator. Their answers of that day:
[the audit's ledger](../results/audit-dec30/ledger.md), section 4, rows O89 to O95.

1. **An idea round**: a proposal round ("A proposal round"). It works from the code, the stored evidence and
   research, the owner's teams side by side; nothing is built, and that section says what may run beside it.
2. **The owner picks.** The proposals are tickets in the state `proposed`; a ticket is built only after its dated
   yes.
3. **The build**: "A round", steps 4 to 6. One team at a time.
4. **The simulator**, on what changed for a boss. Every simulation is a job of the queue. On the orchestrator's own
   machine it runs under the owner's standing yes of Dec 31, 2026, good until Jan 7, 2027 and renewed by the owner
   after that; a job on a cloud machine needs its own yes ([`docs/WORKFLOWS.md`](../../docs/WORKFLOWS.md),
   "Balance").
5. **A play round**, on the owner's yes for that round. The default sizes the owner chose: a small one after each
   batch of changes (18 games, one a type), the full one (126 games, as round 4 ran) only before a release; the
   owner can name another size each time. **Who plays** (the owner, Dec 31, 2026): in the full one six games of each
   type by Haiku and one by Sonnet; for any shorter one the orchestrator requests one model by name, and
   the owner approves it or not.
6. **Each team reads its part**, scripts first: `python3 agents/orchestrator/aggregate.py ROUND`, then
   `python3 agents/orchestrator/digest.py ROUND`, then `python3 agents/orchestrator/team_digest.py ROUND`, and the
   same with `--team TEAM`; the picture sheets go to an inspector. The next idea round's audit starts from these. A
   lead starts from the digests and opens the lines they point to, not the games' raw logs.

- **Beside a play round only reading and research run**; proposals wait until each team has read its part of the
  play round (the owner, Dec 31, 2026). Nothing is built while one runs, and the ROM is never rebuilt while a
  player, a story check or a simulation runs ([`CLAUDE.md`](../../CLAUDE.md), rule 2).
- **No second play round before the teams have read the first**: the orchestrator's order of work, which the owner
  can change.
- **Every round starts on the owner's word.** A play round needs a yes of its own, and so does a simulator job on a
  cloud machine.

**What a play round gives each team, and what it cannot.** The interviewer's topics are those
`agents/orchestrator/team_digest.py` sends to the team; "answers" are the answers on them.

| Team | A play round gives it | It cannot give | Interviewer's topics |
|---|---|---|---|
| balance | answers; reports with its words; every battle, in each game's `battles.csv` | a boss fight no game had: the simulator | the fight, your team, training, the pace |
| bugs | the reports of kind `bug`, each with its picture and the save of its moment | a fault no player met or noticed: the tests and the story check | none |
| ui | answers; the `ui` reports (one asked for at each Badge) with their pictures | a screen no `ui` report names: `team_digest.py ROUND` lists those | what you saw |
| text | answers; reports with its words; the album's sheets of text boxes for an inspector | a line no game showed: nothing lists them | the words |
| animation | nothing on motion: the script lists reports with its words (round 4: one), but players see still pictures, so none speaks for or against an animation | all of it: it works from its own sheets and an inspector | none |
| sprites | answers; reports with its words; the album's sheets of Pokémon and bosses for an inspector | a Pokémon no game met | what you saw |
| story | answers; every line of `hints.md`; reports with its words, reviews among them | what no game reached | the story, the pace |
| maps | answers; where players asked the way (`hints.md`) and the tools found none (`stops.log`); reports with its words; the album's sheets of places for an inspector | a map no game entered: `--team maps` only names it | the places, what you saw |
| docs | nothing | all of it: it works from the diff | none |
| tools | `stops.log`, counted by place | a fault that stopped no game: the tools' own checks | none |
| release | nothing | all of it | none |

The answers come only where the round runs an interviewer (`INTERVIEW=1`); round 4's were asked before the topics'
openers and stand under no team. Its interviewers also ran on Sonnet, where the seat is Haiku's since Dec 30, 2026:
a new round's answers cannot be measured against round 4's as if only the questions had changed. Reports reach
balance, story, text, maps, sprites and animation by fixed words in them, so their counts are estimates: a count by
words can be too high or too low. A stored game does not keep its album's pictures: the sheets
(`uv run agents/players/album.py`) are made on the machine that played, while it lives.

At each Badge the note also asks one of three questions in turn, the owner's words of Dec 31 (`TEAM_QUESTIONS` in
`agents/mcp/play/books.py`): one for Story, one for Text, one for Maps. The answer is a report that names its team,
and the digest puts it under that team alone; so a round holds reports made for these three teams, and not only those
that a word sent there. A play round also asks the questions its idea round left open: the file `questions.csv` of
`agents/players/`, which the owner sees with the request for the round (TLS-264).

## Rules that keep the cost down

1. **Scripts before agents.** The simulator, the tests, the story check and the picture sheets cost nothing. An agent is for judgement only.
   **How many agents a kind of work may start** (the owner, Dec 29, after an audit and its follow-up used 75 agents and about 42.8 million weighted tokens):

   | Kind of work | Agents |
   |---|---|
   | Routine script work (tools, tests, documents) | none, unless one is needed; the orchestrator writes it, and one reviewer reads a batch |
   | A normal development round | one lead for each team the round concerns, and only the specialists it needs |
   | A full review | the leads of all four of the owner's teams (engineering, balance, player experience, art: `owner_team` in a ticket), each given summaries prepared by scripts, not raw material |
   | A proposal round (the owner, Dec 31, 2026) | the leads of the owner's teams it concerns, one researcher for each team, the agents its audits need (one a part), reviewers and QA ("A proposal round") |
   | The whole fleet of specialists | major play-test rounds only |

   Not every seat is started for every ticket. Whichever kind: only the orchestrator starts agents, cloud sessions and scheduled tasks; no lead, coder, reviewer or other agent does.
2. **One team at a time** when a round builds, plays or simulates. In a proposal round the owner's teams may work side by side (the owner, Dec 31, 2026; "A proposal round"). No round without the owner's word.
3. **No raw logs.** A lead reads tables and collected reports. One stretch of one game: `python3 agents/players/talk.py RUN FIRST LAST`.
4. **Pictures go to an inspector**, a sheet at a time, and come back as a list. A lead cannot start one: it names the sheets and what to look for, and the orchestrator starts the inspector and hands the lead its list. A lead that opens sheets itself fills its context. No round is on record in which a lead named the sheets and the orchestrator started the inspector for it (the rounds of Dec 25 had inspectors, and nothing says who named their sheets): the first art round is its first trial.
5. **Every game starts at the beginning.** The launcher cannot start a new game from a save; `--until N` ends one early, at N Badges. A finished game in `agents/saved_runs` can be restored and looked at (`uv run agents/players/backup.py restore RUN`). Starting from a save at a Badge is planned, not built.
6. **One ticket per fault.** Search before proposing; a repeat raises `seen`. A team whose round brings mostly repeats sleeps until the game changes.
7. **Caps.** Every role has a turn limit in its definition (`maxTurns`), and these bounds stay. An agent ended at its bound hands in no report; it is not restarted on the same question without a narrower one. The orchestrator splits a big documents ticket into parts for writers one after another (the owner, Dec 30, 2026). An agent that is asked again reads its whole history again. In the audit of Dec 30 the later turns of 14 such agents cost 5.66 million weighted tokens, their first runs 3.47 million; a fresh agent with the findings in its brief cost 0.1 to 0.4 million (`agents/results/audit-dec30/ledger.md`, section 8).
8. **Record it.** Tokens per ticket (`tokens` in the ticket) and per round (`rounds.md`), so the next decision has numbers. The session's own agents (leads, coders, reviewers) are counted by `agents/orchestrator/agent_cost.py` (`--session FILE` adds the orchestrator's own turns). It knows an agent only by its role and the words it was started with, and `--by-ticket` adds up only the agents whose words name one ticket: a lead, an inspector or an artist started without its team and its ticket or sheet in those words cannot be told apart afterwards. A round's players are separate sessions, most of a round's cost, and `playthrough.py` counts them itself (`ktok` in the report it prints, `ktokens` in `agents/results/playthrough_runs.csv`, which holds only the games on the machine that wrote it). The interviewers add theirs to a file `interview_cost.csv` in the results folder of the machine that asked (`interview.py`). `aggregate.py ROUND --from-branch` takes each machine's rows of both files, and the round's manifest totals them (`docs/WORKFLOWS.md`, "A round's evidence"). The fleet machines' own sessions are counted from the round's `caretakers.json`, which the orchestrator writes by hand when it ends each one; where the manifest says `unknown` for them, `rounds.md` gives them as an estimate. All weight tokens as the allowance does.
