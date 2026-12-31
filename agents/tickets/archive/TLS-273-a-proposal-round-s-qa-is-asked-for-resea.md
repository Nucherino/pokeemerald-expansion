---
id: TLS-273
team: tools
owner_team: engineering
title: A proposal round's QA is asked for research of its own, and its form takes it
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 31: what the last look and QA of the documents left
evidence: QA of DOC-039 (Dec 31; its line in that ticket's Log), a should-fix. `agents/orchestrator/workflows/proposal-round.js`: the brief of the step `qa` asks whether a proposal is true to the repository, sourced, in its form and free of conflicts, and names no search; the form `FORMS.qa` has no field for research, while `FORMS.review` has `own_research`. `agents/teams/README.md`, "A proposal round", step 7, asks no research of QA either. `docs/NEXT_SESSION.md`, "Research": "Reviewers and QA must independently research alternatives and a different community perspective", the owner's own rule for the next phase.
depends_on: -
paths: agents/orchestrator/workflows/proposal-round.js, agents/orchestrator/workflows/README.md, agents/teams/README.md
assignee: coder
reviewer: code-reviewer
tests: node --check agents/orchestrator/workflows/proposal-round.js; python3 tests/docs_check.py
tokens: 0
---

## What
The owner's rule for the rounds of ideas asks reviewers and QA to research on their own. The script that runs
those rounds asks it of a reviewer only: its QA step has no such task and its form no place for what QA found.
A session that runs the rounds with the script as its guide says would skip the rule for QA without noticing.

## Expected outcome
The QA step of a proposal round asks QA for research of its own on each major proposal (another approach, and
what another part of the community says), with the same web rule as a reviewer, and its form holds the sources.

## Proposed change
`agents/orchestrator/workflows/proposal-round.js`: the brief of the step `qa` gains the task and the web rule;
`FORMS.qa` gains the field the review form has. The workflows' guide and step 7 of "A proposal round" in the
teams' guide say the same. It shares its script with TLS-271: build the two one after the other.

## Accepted when
- `node --check` passes, and a dry run of the step `qa` fills the new field.
- The two guides name QA's research, and `python3 tests/docs_check.py` finds 0 missing paths and 0 stale
  commands.
- Until it is built, `docs/NEXT_SESSION.md` tells the orchestrator to give QA that task itself.

## Decided
2026-12-31: complete. the reviewer accepted it and QA said ready at this commit


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bl.md.
- 2026-12-31, orchestrator: proposed to approved. a follow-up that changes no rule (the owner's O29): the script is made to follow the rule the owner's draft and the next session's prompt already state
- 2026-12-31, orchestrator: assignee set to 'coder' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. built after the audit's end, in the same session, before the week's allowance starts again; lands on dev only
- 2026-12-31, orchestrator: implementing to testing. built in a worktree; its tests ran there
- 2026-12-31, code-reviewer: verdict accept for commit cec5c962c2339f4bf2bc57aafb41d653d1174f6b: QA's brief and form hold together; a stand-in run shows the other four steps unchanged, dry and real, and the guides match the script. Notes only, for the merge.
- 2026-12-31, orchestrator: The line above: the reviewer's own words. Read by the orchestrator too, before the reviewer: only the step qa changes. At the merge the orchestrator wrapped one line of the guide and changed what had become untrue in docs/NEXT_SESSION.md and agents/teams/research.md; the handoff's lists follow at the wave's end. Not tried: a run by the Workflow tool.
- 2026-12-31, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: testing to review. merged into the audit's branch; QA reads this commit
- 2026-12-31, qa-release: verdict ready for commit cec5c962c2339f4bf2bc57aafb41d653d1174f6b: QA at cec5c962: only the qa step changes; stand-in runs, dry and real, fill own_research; required checks pass. No sentence outside the handoff still says QA's research is missing. Notes only.
- 2026-12-31, orchestrator: The line above: QA's own words. Its first note goes to TLS-271, which changes the same script: a place for what QA found (the other approach, the other view) also where a proposal is ready. The ticket's own test node --check cannot fail on this script; QA compiled its body as an async function, which does fail on a broken copy.
- 2026-12-31, orchestrator: review to complete. the reviewer accepted it and QA said ready at this commit
