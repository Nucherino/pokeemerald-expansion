export const meta = {
  name: 'ticket-wave',
  description: 'Tickets built by coders, three at once at most, each in its own worktree; each read by a reviewer that did not build it, fixed once by another coder, and looked at again',
  phases: [
    { title: 'Build', detail: 'one coder per ticket in its own worktree; three coders at once at most' },
    { title: 'Review', detail: 'a code-reviewer that did not build it tries to make it fail' },
    { title: 'Fix', detail: 'another coder puts right what must be fixed' },
    { title: 'Confirm', detail: 'the reviewer seat looks at the fixes' },
  ],
}

const SCRATCH = '/path/to/scratch'
const MAIN = '/home/user/pokeemerald-expansion'
const A = args
const KNOWN = A.known || ''
const MACHINE = A.machine || ''

// at most three coders (builders and fixers together) at once, as CLAUDE.md asks
function limiter(n) {
  let active = 0
  const waiting = []
  const next = () => {
    while (active < n && waiting.length) {
      active++
      const { fn, resolve, reject } = waiting.shift()
      fn().then(resolve, reject).finally(() => { active--; next() })
    }
  }
  return fn => new Promise((resolve, reject) => { waiting.push({ fn, resolve, reject }); next() })
}
const coderSlot = limiter(A.coders_at_once || 3)

const LIMITS = `Limits:
- ${MACHINE}
- Never \`make\`, never an emulator, nothing under tests/play/, no simulator, nothing under agents/players/ that starts a game: these tickets are scripts only, and the orchestrator runs the heavy checks.
- Start no agent, no session, no scheduled task; never the \`claude\` program, fleet.sh play, batch.sh, playthrough.py or interview.py.
- Do not run the writing words of agents/tickets/ticket.py; edit no ticket and not the board.
- Frozen, never changed directly or through a script, a generator or a test: everything under app/, agents/sim/sim.py, agents/sim/real_teams.py, agents/sim/calibration/, agents/saved_runs/, agents/mcp/saves/, every file that already exists under agents/results/, and .claude/settings.json (unless the ticket's paths name it).
- Never push. Scratch files only under ${SCRATCH}/ (a folder named after your ticket). The repository is public: no names of people, session ids or machine paths in any file, commit message or report.`

const BUILD_RULES = `Rules for this job (they add to your role file and win where they differ):
- Work only in your worktree; start every command there. Never change anything in ${MAIN} (the main checkout) or in another worktree.
- Change only the files the ticket's \`paths\` name, plus any file the orchestrator's notes below allow. If the work needs another file, do not edit it: name the file and the exact change in your report.
- Do NOT run step 3 of your role file's build (no make).
- Never weaken or delete a test to make it pass. If an existing test must change because the ticket changes what is true, say which test and why, and keep the output of its failure for your report.
- Commit on your worktree's branch only, with plain messages that start with the ticket's id. Do not push. Do not pass --author. A commit message holds no Co-Authored-By line, no model's name and no session link.`

const BUILD_OUT = `Your report is your final message, at most 1,500 tokens, in this order: 1. DONE or NOT DONE. 2. What changed, file by file, one line each. 3. For each bullet of the ticket's "Accepted when": the test or command that shows it, with its last lines. 4. Every check you ran, as the exact command and its last line; say plainly what you did not run. 5. The text for docs/WORKFLOWS.md or other documents outside your paths that the change makes untrue or that should describe it: the section's name and the exact new sentences. 6. Anything you are unsure of, and anything that needs the owner's decision. 7. One log line for the ticket.`

const BUILD_SCHEMA = {
  type: 'object',
  properties: {
    done: { type: 'boolean' },
    report: { type: 'string' },
    commits: { type: 'array', items: { type: 'string' } },
    files_changed: { type: 'array', items: { type: 'string' } },
    checks: { type: 'array', items: { type: 'object', properties: { command: { type: 'string' }, last_line: { type: 'string' }, passed: { type: 'boolean' } }, required: ['command', 'last_line', 'passed'] } },
    docs_text: { type: 'string' },
    outside_paths: { type: 'array', items: { type: 'string' } },
    log_line: { type: 'string' },
  },
  required: ['done', 'report', 'commits', 'files_changed', 'checks', 'log_line'],
}
const REVIEW_SCHEMA = {
  type: 'object',
  properties: {
    verdict: { type: 'string', enum: ['accept', 'fix', 'reject'] },
    summary: { type: 'string' },
    findings: { type: 'array', items: { type: 'object', properties: {
      severity: { type: 'string', enum: ['must-fix', 'should-fix', 'note'] },
      where: { type: 'string' }, what: { type: 'string' }, evidence: { type: 'string' },
      in_paths: { type: 'boolean' },
    }, required: ['severity', 'where', 'what', 'evidence', 'in_paths'] } },
    checks_rerun: { type: 'array', items: { type: 'object', properties: { command: { type: 'string' }, last_line: { type: 'string' }, passed: { type: 'boolean' } }, required: ['command', 'last_line', 'passed'] } },
    scope_ok: { type: 'boolean' },
    log_line: { type: 'string' },
  },
  required: ['verdict', 'summary', 'findings', 'checks_rerun', 'scope_ok', 'log_line'],
}

const wt = t => `/home/user/wt/${t.id}`
const base = t => t.base || A.base

function buildPrompt(t) {
  return `You are ${t.who}, the builder of ticket ${t.id} of the Pokémon Emerald Monotype project. Build this one ticket and nothing else.

Your worktree: ${wt(t)} (branch t/${t.id}, made from commit ${base(t)}). The ticket: ${t.file} in that worktree. Read the ticket fully first, its Log included (the Log may hold a decision that changes what is asked).

${BUILD_RULES}

${LIMITS}

The checks to run for this ticket, from your worktree, before you report: ${t.checks}

${KNOWN}

Notes from the orchestrator:
${t.notes || '(none)'}

${BUILD_OUT}`
}

function fixPrompt(t, findings, firstReport, afterAccept) {
  return `You are ${t.fixer || 'a coder'} who puts right what a reviewer found in ticket ${t.id} of the Pokémon Emerald Monotype project. You are neither its first builder nor its reviewer. Fix only these findings, in ${wt(t)} (branch t/${t.id}, the commits since ${base(t)}); the ticket is ${t.file} there (read it and its Log first).
${afterAccept ? `
The reviewer ACCEPTED the change; what follows are the points it would still put right. Fix each in the narrowest way that makes the code and its own texts true. Where a finding offers a choice between correcting a sentence and closing a gap, correct the sentence. Add no rule, option, refusal or pattern that the ticket does not ask for; if a finding cannot be fixed without one, leave it, and say so with the reason.
` : ''}
The findings (must-fix first; a should-fix is fixed too unless it would grow the change past the ticket: then say why not):
${JSON.stringify(findings, null, 1)}
${firstReport ? `\nWhat the first builder reported (a claim, not a fact):\n${firstReport}\n` : ''}
${BUILD_RULES}

${LIMITS}

Run again before you report: ${t.checks}

${KNOWN}

Notes from the orchestrator:
${t.fix_notes || t.notes || '(none)'}

${BUILD_OUT}`
}

function reviewPrompt(t, build) {
  return `You are the reviewer of ticket ${t.id} of the Pokémon Emerald Monotype project. You did not build it; another agent did (${t.who}). Do not trust its report: read the change and try to make it fail.

The change: in ${wt(t)}, the commits of branch t/${t.id} since ${base(t)} (git -C ${wt(t)} diff ${base(t)} HEAD). The ticket: ${t.file} in that worktree; read its Log too (it may hold a decision that changes what is asked).

What the builder reported (a claim, not a fact):
${build.report}

What to do:
1. Read the ticket, then the whole diff. Is every bullet of "Accepted when" met, and is each met by a test that would fail without the change? Prove at least two by breaking the change for a moment (edit one line, run the test, see it fail, restore with git checkout). The worktree must be exactly as you found it when you end: show \`git status --short\` and \`git rev-parse HEAD\`.
2. Run the ticket's checks yourself: ${t.checks}
3. Look for what the ticket did not ask for: a change outside the ticket's paths (the orchestrator's notes below may allow a file), a frozen file touched, an existing test weakened or removed, a refusal the code gave before and no longer gives, anything that could start a paid session.
4. Try three inputs the builder did not think of and say what happened.
${t.review_notes ? '\nNotes from the orchestrator:\n' + t.review_notes + '\n' : ''}
${KNOWN}

${LIMITS}
You change nothing for good and commit nothing.

For every finding set in_paths: true when what has to change lies in a file of the ticket's paths (or in one the orchestrator's notes allow), false when it lies elsewhere: a document, which a writer puts right at the merge, or a page that a script writes, which the orchestrator writes at the merge. A finding with in_paths false never makes the verdict "fix": name it, with its weight, so that the merge does not forget it.

Verdict: accept (nothing inside the ticket's paths must be fixed), fix (name each must-fix finding exactly, with the evidence), or reject (the approach is wrong; say why). Summary and findings together under 1,500 tokens.`
}

function confirmPrompt(t, findings, fix) {
  return `You are a reviewer of ticket ${t.id} of the Pokémon Emerald Monotype project. You built none of it. A review found faults; a coder says it fixed them. Check exactly that, in ${wt(t)} (branch t/${t.id}, the commits since ${base(t)}; the fixes are the last commits: ${JSON.stringify(fix.commits)}). The ticket: ${t.file} there; read its Log too.

The findings that were to be fixed:
${JSON.stringify(findings, null, 1)}

The fixer's report (a claim, not a fact):
${fix.report}

For each must-fix and should-fix finding: is it fixed, and does a test now show it (break the fix for a moment, see the test fail, restore with git checkout)? Did the fixes break or weaken anything else, or touch a file outside the ticket's paths that the notes do not allow? Then read the whole diff since ${base(t)} once as a first reviewer would: is every "Accepted when" bullet met? Run the checks again: ${t.checks}
${t.review_notes ? '\nNotes from the orchestrator:\n' + t.review_notes + '\n' : ''}
${KNOWN}

${LIMITS}
You change nothing for good and commit nothing; leave the worktree as you found it (show git status --short and git rev-parse HEAD).

Verdict accept, fix or reject. Under 1,200 tokens.`
}

const inside = f => (f.severity === 'must-fix' || f.severity === 'should-fix') && f.in_paths !== false
const fixable = r => r && (r.verdict === 'fix' || (A.fix_should && r.verdict === 'accept')) && r.findings.some(inside)
const toFix = r => r.findings.filter(inside)

async function one(t) {
  const out = { id: t.id }
  let findings = t.findings || null
  if (t.mode !== 'fix') {
    out.build = await coderSlot(() => agent(buildPrompt(t), { label: `build:${t.id}`, phase: 'Build', agentType: t.seat || 'coder', schema: BUILD_SCHEMA }))
    if (!out.build) return out
    // A builder that stops and says NOT DONE (a stop condition of its brief, a decision it asks for) comes back to the
    // orchestrator: no reviewer is asked to read nothing, and no second coder builds what was not decided (TLS-174).
    if ((out.build.done === false && !t.reviewed_as_built) || !(out.build.commits || []).length) { log(`${t.id}: the builder reports NOT DONE; back to the orchestrator`); return out }
    out.review = await agent(reviewPrompt(t, out.build), { label: `review:${t.id}`, phase: 'Review', agentType: 'code-reviewer', schema: REVIEW_SCHEMA })
    if (!fixable(out.review)) return out
    findings = toFix(out.review)
  }
  out.fix = await coderSlot(() => agent(fixPrompt(t, findings, t.first_report || (out.build && out.build.report), !!(out.review && out.review.verdict === 'accept')), { label: `fix:${t.id}`, phase: 'Fix', agentType: t.fix_seat || 'coder', schema: BUILD_SCHEMA }))
  if (!out.fix) return out
  out.confirm = await agent(confirmPrompt(t, findings, out.fix), { label: `confirm:${t.id}`, phase: 'Confirm', agentType: 'code-reviewer', schema: REVIEW_SCHEMA })
  return out
}

const results = await Promise.all(A.tickets.map(t => one(t).catch(e => ({ id: t.id, error: String(e && e.message || e) }))))
return results
