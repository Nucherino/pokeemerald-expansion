# Release team (tickets `REL`)

**Goal.** A patch a person can apply to their own Emerald ROM and play, and a page that shows what it is.

**A release** (scripts only; `docs/WORKFLOWS.md`, "Release")
1. The commit on `master` meets the rule on the checks (`docs/WORKFLOWS.md`, "Release").
2. `make release -j4`, the smoke test on the release ROM, the `.bps` patch.
3. The showcase's data from the same commit; the page updated.
4. A line in `docs/HANDOFF.md`: commit, date, what was checked.

**Needs the owner's yes**: every release, and anything public (the patch, the page, the repository's description).
