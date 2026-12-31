# Working papers of a running round

One folder a round, `agents/work/ROUND/`, for what is still being written: the campaign brief, the source list,
the rights list, audits, research reports and reviews ([the teams' guide](../teams/README.md), "A proposal round";
[research.md](../teams/research.md) for the columns of the two lists). The orchestrator commits them as they grow.

When the round ends, the orchestrator moves the papers to `agents/results/ROUND/` in one commit. From then on they
are stored evidence and no longer change (`tests/evidence_check.py` holds the files under `agents/results/` to
what `dev` has, apart from the few that its list `ALLOWED` names).

Nothing private goes in: no names of private people, no ids, no raw session logs
([`CLAUDE.md`](../../CLAUDE.md), rule 9).
