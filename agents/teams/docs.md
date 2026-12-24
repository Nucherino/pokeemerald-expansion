# Docs team (tickets `DOC`)

**Goal.** A person who opens the repository understands what each folder is and how the game is made; every command
in a document works; no document says what is no longer true.

**A round** (after each batch of merges)
1. `git diff --stat LAST..HEAD`, where LAST is the commit of the last docs round (`agents/results/rounds.md`).
2. A `doc-keeper` gets the diff and fixes the documents it touches.
3. Run the commands the changed documents name, once each (not the long ones: check their script's `--help`).

**The documents and what each owns**: `docs/README.md`. A fact lives in one document; the others point to it.

**Rules.** `CLAUDE.md` holds rules, not how-tos, and stays under 80 lines. Every top folder has a README of what it is
and how it connects to the rest. The repository is public: no names, addresses, ids or raw session logs anywhere.
