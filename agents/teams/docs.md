# Docs team (tickets `DOC`)

**Goal.** A person who opens the repository understands what each folder is and how the game is made; every command
in a document works; no document says what is no longer true.

**A round** (after each batch of merges)
1. `git diff --stat LAST..HEAD`, where LAST is the commit of the last docs round (`agents/results/rounds.md`).
2. A `doc-keeper` gets the diff and fixes the documents it touches.
3. Run the commands the changed documents name, once each (not the long ones: check their script's `--help`).
4. After a batch, run `python3 tests/docs_check.py --since LAST` and read each line it lists against the change: a page
   can be untrue although nobody edited it. The pages that name a changed file come first, then those that only name a
   folder with a change under it. The list holds the names of files and folders only, not a subject that a page
   describes in words alone, and not a page that names no more than a top folder (`agents/`, `tests/`). It does not see
   a file named only by a word in running text (no code span, block or link) or a name put together from parts, nor, on
   a page outside `app/`, a folder of the game named alone without `app/` (`src/`, `data/`).

**Before a merge that changes a script**, run `python3 tests/docs_check.py --since origin/dev` on the branch and read
the pages it lists.

**The documents and what each owns**: `docs/README.md`. A fact lives in one document; the others point to it. Two sets
of pages are each for one kind of reader and are not mixed: `docs/learn/` for a student, `docs/ops/` for an engineer.
Six pages of `docs/ops/reference/` are written by `python3 agents/orchestrator/reference.py` from the files they
describe (`docs/ops/reference/README.md` says which): the source is changed and the script run, never the page.

**Rules.** `CLAUDE.md` holds rules, not how-tos, and stays under 80 lines. Every top folder has a README of what it is
and how it connects to the rest. The repository is public: no names, addresses, ids or raw session logs anywhere.
A page shows a command's output only where the output does not move: no counts of tickets, no commit ids, no line
numbers.
