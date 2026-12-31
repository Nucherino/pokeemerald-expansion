---
id: DOC-025
team: docs
owner_team: art
title: Who builds an animation proposal before the owner picks, and where
status: implementing
resume: -
priority: normal
needs_owner: yes
owner_yes: 2026-12-30: Best practice: trial builds. Each proposal gets a trial build in a worktree of its own, by an agent the orchestrator starts; never merged; the picked one becomes a ticket with your yes. [The option the owner chose, as it was put to them on Dec 30; answered at 19:34 UTC.]
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: a follow-up from QA of DOC-020 (the animation brief)
evidence: QA of DOC-020 (its Log, Dec 30, commit ff024f0a): agents/teams/animation.md, "Before the pick", step 2 says "The change, then the build" and names nobody who makes the change and no place where it is made; the same brief speaks to the lead as "you" and says every change needs the owner's yes; agents/teams/README.md, "Who does what", says a lead never changes the game; CLAUDE.md says a ticket marked needs_owner is not built before the yes. The brief's last paragraph says of a proposal that is not picked "its files go back to the commit they came from": every move's animation is in the one file app/data/battle_anim_scripts.s.
depends_on: DOC-020
paths: agents/teams/animation.md, agents/teams/README.md
assignee: doc-keeper-159
reviewer: -
tests: python3 tests/docs_check.py; python3 tests/tools_check.py
tokens: 0
---

## What
The owner picks an animation from two sheets, one before the change and one after it. The sheet after the change
needs a ROM that holds the change, so somebody builds the change before the owner has said yes. The brief does not
say who, or where:
- It speaks to the team's lead, and a lead never changes the game.
- `CLAUDE.md` says a ticket that needs the owner is not built before the yes. The brief does not say whether a
  trial build that is never merged counts as building the ticket.
- All moves share one script file. With two proposals in one checkout, putting the file back for the one that was
  not picked also throws away the one that was, and a sheet "after" shows the earlier proposals too.
- The switch for the narrowed tests is in a header that most of the game includes: turning it on and back
  recompiles widely and leaves the header newer than the ROM, and `agents/teams/worktree.sh` then refuses that
  build for a new worktree until `make` has run again. The brief does not warn of it.
- The brief points to `tests/README.md` for the narrowed tests; that guide does not show `TESTS=` with a test's
  name (`docs/WORKFLOWS.md`, "Build", shows it with a file's name only).

## Expected outcome
The owner has said how an animation proposal reaches them, and the brief names who builds it, where, and what
happens to a build that is not picked.

## Proposed change
Three options; the owner picks one.
- A, best practice: a trial build in a worktree of its own, one for each proposal, made by an agent the
  orchestrator starts (the animation artist's seat), never merged and never pushed. The owner sees the two sheets.
  The picked proposal becomes a ticket with the owner's yes and is built again by a coder from the artist's
  change; the worktrees of the others are removed. The brief and the teams' guide say that a trial build is not
  the ticket's build and reaches no lasting branch.
- B, best for us: as A, and the trial builds of one round run one after another on the orchestrator's machine
  (each needs the whole build and four cores), at most ten moves a round, as the brief's "Cost" says. The round
  itself still starts only on the owner's word.
- C: nothing is built before the yes. The owner picks from the sheet before the change and the proposal's words
  (which command, how many frames); the sheet after the change comes with the built ticket, and the owner can
  still say no then.

## Accepted when
- The owner's dated yes names the option.
- `agents/teams/animation.md` says who makes the change, in which worktree, and what is done with a proposal that
  is not picked; with A or B it warns that the tests' switch leaves the header newer than the ROM.
- The teams' guide agrees with it; `python3 tests/docs_check.py` and `python3 tests/tools_check.py` pass.
- No file of the game changes.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-r.md.
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "Best practice: trial builds. Each proposal gets a trial build in a worktree of its own, by an agent the orchestrator starts; never merged; the picked one becomes a ticket with your yes. [The option the owner chose, as it was put to them on Dec 30; answered at 19:34 UTC.]"
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-31, the orchestrator: assignee set to 'doc-keeper-159' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. the owner's yes of Dec 30 names option A; a documents ticket, written by one writer in a worktree of its own beside the two builders (no file of theirs is its)
