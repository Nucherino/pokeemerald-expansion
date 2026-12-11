# Project: monotype rom hack on pokeemerald-expansion

- Read `IDEAS.md` at the start of each session: it holds the design plan and open questions.
- Build the ROM: `make -j$(nproc)`
- Run the test suite: `make check -j$(nproc)`. Run it after gameplay changes.
- Then the playtest smoke test (all types × starters through the first battle, ~20 s): `uv run playtest/smoke.py`. Report any FAIL or WARN lines.
- Remotes: `origin` is the user's fork, `upstream` is rh-hideout/pokeemerald-expansion.
- The user often works from their phone, so keep replies short and easy to read on a small screen.
