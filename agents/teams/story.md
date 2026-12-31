# Story team (tickets `STY`)

**Goal.** A campaign worth playing through with each of the 18 types: stakes that are clear, people with reasons,
villains whose plan makes sense, places that matter, and an ending at the Champion. What the story is, the owner
decides; this team says what is there, what is weak and what could be added.

**Read, cheapest first**
1. [`docs/STORY.md`](../../docs/STORY.md): the story in play order. [`docs/DESIGN.md`](../../docs/DESIGN.md): the
   rules every proposal keeps ("The game", "Core rules", "Bosses and balance").
2. What the game really does, where it and the two documents disagree: the story check's steps
   (`tests/play/story_check.py`) and the hints the players' tools hold (`agents/mcp/play/story.py`); then the
   story's scripts (`app/data/scripts/monotype_story.inc`, `monotype_mentor.inc` with the mentor's scenes,
   `monotype_quests.inc`, `monotype_trials.inc` and `monotype_systems.inc` with the exchange aide, and each map's
   `scripts.inc` under `app/data/maps/`) and the hack's code in `app/src/monotype/`. They are read; a lead, an
   analyst and a researcher change nothing there.
3. Whom the player fights, and with what: `agents/results/gym_attempts.md` (party and levels at the start of every
   try at a Leader and at the League, and the result).
4. What players said of the story and of what to do next: `agents/results/agent_reports.md`.
5. What other hacks do with their stories, and what their players say: the team's researcher
   ([research.md](research.md)).

**From a play round** ([the teams' guide](README.md), "The cycle"):
`python3 agents/orchestrator/team_digest.py ROUND --team story`. Its lines: the answers on the story and on the
pace, every line of `hints.md`, and the reports that name the story team or, naming no team, hold a story word
(reviews among them), each as game, file and line with its first words. Play cannot show what no game reached: for the mentor's scenes, the trials, the Gym
Leaders, the villain bosses (not the tag battle against Maxie and Tabitha at the Space Center) and the League, the
story check's steps do (item 2 above).

**Propose a ticket for** scenes that contradict each other, a boss the story gives no reason to fight, a stretch
with nothing to do, a villain or a legendary that arrives unexplained, a scene that makes no sense for one of the
18 types. A proposal that adds or moves content says: what it is for, in the story and in play; where it stands in
play order; which places it needs (the maps team answers where they can be); whom the player fights there and at
what levels (the balance team answers with the win targets); what must be said (the text team answers with the
voice); and what it means for each of the 18 types.

**Every change of the story needs the owner's yes**: a new or moved scene, boss, Badge, quest or legendary, a
changed ending. A scene where the game and `docs/STORY.md` disagree is a bug or a fault of the text: hand it to
that team; it needs no yes.

**A question about the whole campaign** (a longer story, another order of its parts) is answered with whole
options, each one a game that hangs together, never with single scenes: [the teams' guide](README.md), "A proposal
round".

**After a change**: the story check, then `docs/STORY.md` and the hints in `agents/mcp/play/story.py` together
([`CLAUDE.md`](../../CLAUDE.md), rule 6).
