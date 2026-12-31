export const meta = {
  name: 'merge-documents',
  description: 'The documents of merged tool fixes: written by a doc-keeper on the integration branch, one commit a ticket; read by a reviewer that wrote none of it; put right once by another writer and looked at again',
  phases: [
    { title: 'Write', detail: 'one doc-keeper, one commit a ticket', model: 'sonnet' },
    { title: 'Review', detail: 'a code-reviewer reads every changed sentence against the code' },
    { title: 'Fix', detail: 'another doc-keeper puts right what must be fixed', model: 'sonnet' },
    { title: 'Confirm', detail: 'the reviewer seat looks at the fixes' },
  ],
}
const A = args
const WT = A.worktree
const SCRATCH = '/path/to/scratch'
const WRITER = { agentType: 'doc-keeper', model: 'sonnet', effort: 'high' }

const COMMON = `THE PLACE: the ${A.one_branch ? "ticket's own" : 'integration'} branch ${A.branch} in the worktree ${WT} (start every command there). It holds ${A.one_branch ? 'the tool fix, as its builder (and a fixer, if there was one) committed it,' : 'the tool fixes as one commit each'} on top of ${A.base}:
${A.tickets.map(t => `- ${t.id}: commit ${t.code} (${t.what}); the ticket is ${t.file}`).join('\n')}
The fixes' builders and reviewers named the passages of the documents that are now out of date. Their words are ${A.proposals_inline ? 'at the end of this brief, under PROPOSALS' : 'in ' + A.proposals}: for each ticket the builder's proposed text (old sentence, new sentence) and the reviewers' findings. These are claims, not facts.

LIMITS:
- ${A.machine}
- Work only in ${WT}. Never change anything in /home/user/pokeemerald-expansion (the main checkout) or in another worktree.
- Never \`make\`, never an emulator, nothing under tests/play/, no simulator, nothing under agents/players/. Start no agent, no session, no scheduled task; never the \`claude\` program. Never run pre_push.py without \`--list\`.
- Do not run the writing words of agents/tickets/ticket.py (new, propose, set, yes, move, log, section, board); edit no ticket and not the board. \`ticket.py check\` only reads.
- Frozen, never changed directly or through a script: everything under app/, agents/sim/${A.sim_readme ? ' (but for the one document agents/sim/README.md, which may change where a ticket below names it)' : ''}, agents/saved_runs/, agents/mcp/saves/, every file that already exists under agents/results/, and .claude/settings.json.
- No code changes: not one line of a .py, .sh, .yaml or .json file${A.script_texts ? `, with these exceptions and no other: a passage of a script's own opening text (the text at the top of the file, never a line of code), as named here:\n${A.script_texts}\n  ` : '. '}If another script's own text is wrong, say so in your report.
- Never push. The repository is public: no names of people, session ids or machine paths in any file, commit message or report.${A.proposals_inline ? '\n\nPROPOSALS (the words of the builders and of the code reviewers; claims, not facts):\n' + A.proposals_inline : ''}`

const WRITE_RULES = `THE RULES OF THESE DOCUMENTS:
1. Every sentence you write is true of the code at the worktree's HEAD: read the function, or try it in a made-up repository or a temporary folder as the tests do, before you write it. Where a builder's proposed sentence is wrong or leaves something out, write what the code does and say in your report what you changed and why. Invent no option, command, path, state or behaviour.
2. A command shown as a step only reads. Where a page shows a command's output, run the command in the worktree and copy what it prints.
3. A fact lives in one document (docs/README.md says which). Change the passages that are now false; do not copy a passage into a second document.
4. Plain words, short sentences, present tense. The repository's own words. Lines of at most 115 characters outside tables.
5. docs/learn/ is a student's set and docs/ops/ an engineer's: neither links to the other, and a page of docs/learn/ explains every term before it uses it.
6. ${A.machines_note || 'No check machine has run yet (Dec 30): say nothing that reads as if one had.'}
7. Generated pages (docs/ops/reference/: the six that agents/orchestrator/reference.py writes) are never edited by hand. \`python3 agents/orchestrator/reference.py --check\` must end with 0 differ; if it does not, run \`python3 agents/orchestrator/reference.py\` and commit the page with the ticket whose change caused it.
8. \`python3 tests/docs_check.py\` must end with "0 missing paths, 0 stale commands".`

const WRITE_SCHEMA = { type: 'object', properties: {
  done: { type: 'boolean' },
  commits: { type: 'array', items: { type: 'object', properties: { ticket: { type: 'string' }, commit: { type: 'string' }, files: { type: 'array', items: { type: 'string' } } }, required: ['ticket', 'commit', 'files'] } },
  report: { type: 'string' },
  differs_from_builder: { type: 'array', items: { type: 'string' } },
  searched_unchanged: { type: 'array', items: { type: 'string' } },
  checks: { type: 'array', items: { type: 'object', properties: { command: { type: 'string' }, last_line: { type: 'string' }, passed: { type: 'boolean' } }, required: ['command', 'last_line', 'passed'] } },
}, required: ['done', 'commits', 'report', 'checks'] }

const REVIEW_SCHEMA = { type: 'object', properties: {
  verdict: { type: 'string', enum: ['accept', 'fix', 'reject'] },
  summary: { type: 'string' },
  findings: { type: 'array', items: { type: 'object', properties: {
    ticket: { type: 'string' }, severity: { type: 'string', enum: ['must-fix', 'should-fix', 'note'] }, where: { type: 'string' }, what: { type: 'string' }, evidence: { type: 'string' } }, required: ['ticket', 'severity', 'where', 'what'] } },
  log_lines: { type: 'array', items: { type: 'object', properties: { ticket: { type: 'string' }, line: { type: 'string' } }, required: ['ticket', 'line'] } },
}, required: ['verdict', 'summary', 'findings', 'log_lines'] }

function writePrompt(only, who) {
  const mine = only ? [only] : A.tickets
  const others = only ? A.tickets.filter(t => t !== only).map(t => t.id) : []
  return `You are ${who || A.writer}, a doc-keeper of the Pokémon Emerald Monotype project. ${A.one_branch ? 'A tool fix is built on its own branch and accepted by a reviewer that did not build it, and the documents still describe the tool as it was.' : 'Tool fixes are merged on an integration branch and the documents still describe the tools as they were.'} Bring the documents up to date: one commit for each ticket, holding only that ticket's documents, in this order and with these messages: ${mine.map(t => `"${t.id}: documents"`).join(', ')}.${only ? ` ONLY ${only.id} IS YOURS. The documents of ${others.join(' and ')} on this same branch belong to another writer, who works before or after you and never at the same time: write nothing for ${others.length > 1 ? 'them' : 'it'}, and leave every sentence that is about ${others.length > 1 ? 'those tickets' : 'that ticket'} as you find it (a commit of that writer may already be on the branch; it is not yours to change).` : ''}

${COMMON}

WHERE TO LOOK (the passages the builders and reviewers named; search for more: a document that still says the old thing is a fault):
${mine.map(t => `- ${t.id}: ${t.docs}`).join('\n')}
Search every document for each tool's name and for the old wording (git grep under docs/, agents/ and tests/ for the script's name, for the option or the word that changed, and for the old sentence's key words). Name in your report what you searched and found unaffected.

${WRITE_RULES}

A commit message is the one line given above: no Co-Authored-By line, no model's name, no session link.

Your report (under 900 tokens): for each ticket what you changed and where; where you did not follow a builder's proposed sentence and why; what you searched and left as it was; the last line of each check (python3 tests/docs_check.py; python3 agents/orchestrator/reference.py --check; python3 agents/tickets/ticket.py check; git status --short).`
}

function reviewPrompt(w) {
  return `You are the reviewer of the documents of merged tool fixes of the Pokémon Emerald Monotype project. You wrote none of it and built none of the fixes. A doc-keeper brought the documents up to date; do not trust its report: read every changed sentence against the code.

${COMMON}

The writer's commits (a claim): ${JSON.stringify(w.commits)}
The writer's report (a claim, not a fact):
${w.report}
Where it says it did not follow a builder's sentence: ${JSON.stringify(w.differs_from_builder || [])}

What to do, for each ticket:
1. \`git show\` the ticket's document commit. For every changed sentence: is it true of the code at HEAD? Read the function it speaks of; for at least three sentences per ticket, try what the sentence says in a made-up repository or a temporary folder (the tests of agents/orchestrator/tests show how) and say what happened.
2. Is anything left that still says the old thing? Search the documents yourself (git grep under docs/, agents/, tests/): ${A.search}
3. The builders' proposals and the reviewers' findings (${A.proposals_inline ? 'under PROPOSALS above' : 'in ' + A.proposals}): is each one either applied, or left out for a reason that holds?
4. The student's pages (docs/learn/) use no term they do not explain and link to nothing under docs/ops/; the engineer's pages link to nothing under docs/learn/. No page shows, as a step, a command that writes. ${A.machines_check || 'Nothing reads as if a check machine had run.'}
5. Each commit holds only documents (no code), only its own ticket's, and no generated page edited by hand${A.script_texts ? ' (the exceptions are the passages of scripts\' opening texts named in the limits above: for each such file show that its code is the same as before, by comparing the two versions with their opening text taken off, and that the new text is true of the code)' : ''}: run python3 agents/orchestrator/reference.py --check, python3 tests/docs_check.py, python3 agents/tickets/ticket.py check and say their last lines. On the merged state also run each ticket's own tests once, one at a time: ${A.tests}
You change nothing for good and commit nothing; leave the worktree as you found it (git status --short, git rev-parse HEAD).

Verdict: accept (nothing must be fixed), fix (name each must-fix finding exactly, with the file, the line and the evidence) or reject. For each ticket one Log line that starts "Review of the documents of TICKET at COMMIT:" (COMMIT is the worktree's HEAD). Summary and findings together under 1,500 tokens.`
}

function fixPrompt(w, r) {
  const findings = r.findings.filter(f => f.severity !== 'note')
  return `You are ${A.fixer}, a doc-keeper of the Pokémon Emerald Monotype project. Another doc-keeper brought the documents of merged tool fixes up to date and a reviewer found faults. You are neither. Fix exactly these findings, each in a new commit for its ticket with the message "TICKET: documents, review fixes" (no Co-Authored-By line, no model's name, no session link):
${JSON.stringify(findings, null, 1)}

${COMMON}

${WRITE_RULES}

Your report (under 700 tokens): each finding as fixed or not, with the reason; the last line of each check (python3 tests/docs_check.py; python3 agents/orchestrator/reference.py --check; python3 agents/tickets/ticket.py check; git status --short).`
}

function confirmPrompt(r, f) {
  const findings = r.findings.filter(x => x.severity !== 'note')
  return `You are a reviewer of the documents of merged tool fixes of the Pokémon Emerald Monotype project. You wrote none of it. A review found faults and a doc-keeper says it fixed them. Check exactly that.

${COMMON}

The findings that were to be fixed:
${JSON.stringify(findings, null, 1)}
The fixer's commits (a claim): ${JSON.stringify(f.commits)}
The fixer's report (a claim, not a fact):
${f.report}

For each finding: fixed and true of the code, or not (file, line, evidence)? Did a fix bring in a new false sentence, touch code, or edit a generated page by hand? Then read the whole of the documents' diff since ${A.tickets[A.tickets.length - 1].code} once more as a first reader would. Run python3 tests/docs_check.py, python3 agents/orchestrator/reference.py --check, python3 agents/tickets/ticket.py check. You change nothing and commit nothing (git status --short, git rev-parse HEAD).

Verdict accept, fix or reject. For each ticket one Log line that starts "Second look at the documents of TICKET at COMMIT:" (COMMIT is the worktree's HEAD). Under 1,000 tokens.`
}

if (A.only_fix) {
  // A further round after a second look that still found a fault: another writer fixes exactly the findings given, and a reviewer looks.
  const given = { findings: A.only_fix }
  phase('Fix')
  const fx = await agent(fixPrompt(null, given), { label: `fix:documents of ${A.tickets.map(t => t.id).join(', ')} (round ${A.round || 2})`, phase: 'Fix', schema: WRITE_SCHEMA, ...WRITER })
  if (!fx) return { error: 'the fixer returned nothing' }
  phase('Confirm')
  const cf = await agent(confirmPrompt(given, fx), { label: `confirm:documents of ${A.tickets.map(t => t.id).join(', ')} (round ${A.round || 2})`, phase: 'Confirm', agentType: 'code-reviewer', schema: REVIEW_SCHEMA })
  return { fix: fx, confirm: cf }
}
phase('Write')
let w
if (A.writers) {
  // One writer a ticket, one after another on the same branch (a doc-keeper is ended at 60 turns without a report: a big pass is split).
  const parts = []
  for (let i = 0; i < A.tickets.length; i++) {
    const p = await agent(writePrompt(A.tickets[i], A.writers[i]), { label: `write:documents of ${A.tickets[i].id}`, phase: 'Write', schema: WRITE_SCHEMA, ...WRITER })
    if (!p) return { error: `the writer of ${A.tickets[i].id} returned nothing`, parts }
    parts.push({ who: A.writers[i], ticket: A.tickets[i].id, ...p })
  }
  w = { done: parts.every(p => p.done), commits: parts.flatMap(p => p.commits), report: parts.map(p => `${p.who}, ${p.ticket}: ${p.report}`).join('\n\n'),
        differs_from_builder: parts.flatMap(p => p.differs_from_builder || []), searched_unchanged: parts.flatMap(p => p.searched_unchanged || []),
        checks: parts[parts.length - 1].checks, parts }
} else {
  w = await agent(writePrompt(), { label: `write:documents of ${A.tickets.map(t => t.id).join(', ')}`, phase: 'Write', schema: WRITE_SCHEMA, ...WRITER })
}
if (!w) return { error: 'the writer returned nothing' }
phase('Review')
const r = await agent(reviewPrompt(w), { label: `review:documents of ${A.tickets.map(t => t.id).join(', ')}`, phase: 'Review', agentType: 'code-reviewer', schema: REVIEW_SCHEMA })
const out = { write: w, review: r }
if (!r) return out
// The orchestrator may ask for a fix round after an accept (fix_should) and add findings it decided on (extra_findings).
const rr = { ...r, findings: r.findings.concat(A.extra_findings || []) }
if (!(r.verdict === 'fix' || A.fix_should) || !rr.findings.some(f => f.severity !== 'note')) return out
phase('Fix')
out.fix = await agent(fixPrompt(w, rr), { label: `fix:documents of ${A.tickets.map(t => t.id).join(', ')}`, phase: 'Fix', schema: WRITE_SCHEMA, ...WRITER })
if (!out.fix) return out
phase('Confirm')
out.confirm = await agent(confirmPrompt(rr, out.fix), { label: `confirm:documents of ${A.tickets.map(t => t.id).join(', ')}`, phase: 'Confirm', agentType: 'code-reviewer', schema: REVIEW_SCHEMA })
return out
