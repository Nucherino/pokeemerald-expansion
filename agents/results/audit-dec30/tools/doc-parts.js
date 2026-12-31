export const meta = {
  name: 'doc-parts',
  description: 'One documents ticket written in parts by doc-keepers, one after another on one branch (the seat ends an agent at 60 turns); then read by a reviewer that wrote none of it, put right once by another writer and looked at again',
  phases: [
    { title: 'Write', detail: 'one doc-keeper a part, one after another; a commit after each sentence', model: 'sonnet' },
    { title: 'Review', detail: 'a code-reviewer that wrote none of it tries every changed sentence' },
    { title: 'Fix', detail: 'another doc-keeper puts right what must be fixed', model: 'sonnet' },
    { title: 'Confirm', detail: 'the reviewer seat looks at the fixes' },
  ],
}

const SCRATCH = '/path/to/scratch'
const MAIN = '/home/user/pokeemerald-expansion'
const A = args
const T = A.ticket
const WT = A.worktree || `/home/user/wt/${T.id}`
const BR = A.branch || `t/${T.id}`
// the seat documentation-architectural of agents/config/models.yaml: its model and effort are given at the start
const WRITER = { agentType: 'doc-keeper', model: 'sonnet', effort: 'high' }

const WRITE_SCHEMA = {
  type: 'object',
  properties: {
    done: { type: 'boolean', description: 'true only if every sentence of your part is written, already true or left with a reason, and the checks ran' },
    report: { type: 'string', description: 'at most 900 tokens' },
    commits: { type: 'array', items: { type: 'string' } },
    sentences: { type: 'array', items: { type: 'object', properties: {
      n: { type: 'integer' }, state: { type: 'string', enum: ['written', 'already-true', 'left', 'not-reached'] },
      tried: { type: 'string', description: 'the command or lines you ran and what they printed, short' },
      sentence: { type: 'string', description: 'the sentence as it stands in the document now' } }, required: ['n', 'state', 'tried', 'sentence'] } },
    checks: { type: 'array', items: { type: 'object', properties: { command: { type: 'string' }, last_line: { type: 'string' }, passed: { type: 'boolean' } }, required: ['command', 'last_line', 'passed'] } },
    found: { type: 'array', items: { type: 'string' }, description: 'faults of a script (not of the page) that a sentence showed; other documents with an untrue sentence' },
    log_line: { type: 'string', description: 'one line for the ticket Log, at most 300 characters' },
  },
  required: ['done', 'report', 'commits', 'sentences', 'checks', 'found', 'log_line'],
}
const REVIEW_SCHEMA = {
  type: 'object',
  properties: {
    verdict: { type: 'string', enum: ['accept', 'fix', 'reject'] },
    summary: { type: 'string' },
    findings: { type: 'array', items: { type: 'object', properties: {
      severity: { type: 'string', enum: ['must-fix', 'should-fix', 'note'] }, where: { type: 'string' }, what: { type: 'string' }, evidence: { type: 'string' } },
      required: ['severity', 'where', 'what', 'evidence'] } },
    checks: { type: 'array', items: { type: 'object', properties: { command: { type: 'string' }, last_line: { type: 'string' }, passed: { type: 'boolean' } }, required: ['command', 'last_line', 'passed'] } },
    commit: { type: 'string', description: 'the full id of the commit you read (git rev-parse HEAD in the worktree)' },
    log_line: { type: 'string', description: 'one line for the ticket Log, at most 300 characters' },
  },
  required: ['verdict', 'summary', 'findings', 'checks', 'commit', 'log_line'],
}

const TURNS = `YOUR SEAT ENDS YOU AT 60 TURNS, WITHOUT A WARNING AND WITHOUT YOUR REPORT (two writers before you lost all their work that way). A turn is one message of yours, with its tool calls. So:
- Put several commands into ONE Bash call, and make several tool calls in ONE message where they do not depend on each other. Do not read a file in many small pieces: grep for the place, read it once.
- Work one sentence at a time: try it, write it, and COMMIT it at once (one commit a sentence, the message starts with the ticket's id and names the sentence's number). What is committed is kept even if you are ended.
- Count your turns. At turn 40 at the latest stop taking up new sentences: run the checks (one Bash call), and hand in your report. A sentence you did not reach is reported as not-reached; another writer takes it. A short true report in time is worth more than a whole one that never arrives.`

const LIMITS = `LIMITS:
- ${A.machine || ''}
- Work only in your worktree ${WT} (branch ${BR}); start every command there. Never change anything in ${MAIN} (the main checkout) or in another worktree. Change only the files the ticket's \`paths\` name.
- Never \`make\`, never an emulator, nothing under tests/play/, no simulator, nothing under agents/players/ outside a made-up folder behind stand-ins. Start no agent, no session, no scheduled task; never the \`claude\` program.
- Do not run the writing words of agents/tickets/ticket.py (new, propose, set, yes, move, log, section, board); edit no ticket and not the board.
- Never push, never \`git config\`, never \`git worktree add\`, never a copy or a clone of this repository (made-up repositories of a few files only). Scratch files only under ${SCRATCH}/${T.id}-k/, at most 50 MB; leave no process running.
- Commit with plain messages; do not pass --author; a commit message holds no Co-Authored-By line, no model's name and no session link. The repository is public: no names of people, session ids or machine paths in any file, commit message or report.`

function writePrompt(part, earlier) {
  return `You are the documents writer ${part.who} (the doc-keeper seat) for PART ${part.n} of ${A.parts.length} of the ticket ${T.id}: ${T.what}

Your worktree: ${WT} (branch ${BR}, made from commit ${A.base}${earlier.length ? '; it already holds the commits of the writers of the earlier parts: keep them, and commit on top' : ''}). The ticket: ${T.file} in that worktree; read its What, Proposed change and Accepted when, and the lines of its Log that speak of YOUR sentences only.

YOUR SENTENCES: the numbered points ${part.sentences.join(', ')} of the notes file, and no others.${earlier.length ? '\nWhat the writers before you did (for your information; do not redo it):\n' + earlier.map(e => `- part ${e.n}: ${e.log_line}`).join('\n') : ''}

${TURNS}

The orchestrator's notes for this ticket: read the file ${T.notes_file} now, with the Read tool, whole: its sections CHECKS and NOTES are part of this brief, word for word. BASE in that file is the commit ${A.base}.

${LIMITS}

Your report (the structured form): done; a short report; your commits; one entry for EACH of your sentences (its number, its state, what you tried with its output, and the sentence as it stands now); the checks with their last lines; what you found that is a fault of a script or of another document; and one line for the ticket's Log.`
}

function reviewPrompt(writes) {
  return `You are a code-reviewer for the documents ticket ${T.id}: ${T.what}

You wrote none of it. The change: in ${WT}, the commits of branch ${BR} since ${A.base} (git -C ${WT} diff ${A.base} HEAD). The ticket: ${T.file} in that worktree; read its Log too. It was written in ${A.parts.length} parts by ${A.parts.length} writers, one after another.

What the writers reported, sentence by sentence:
${writes.map(w => `PART ${w.n} (${w.who}): ${w.out.report}\n` + w.out.sentences.map(s => `  ${s.n}. [${s.state}] ${s.sentence}\n     tried: ${s.tried}`).join('\n') + (w.out.found.length ? '\n  found: ' + w.out.found.join(' | ') : '')).join('\n')}

The orchestrator's notes: read the file ${T.notes_file} now, with the Read tool, whole: its section REVIEW NOTES is part of this brief, word for word; CHECKS and NOTES are what the writers were told. BASE in that file is the commit ${A.base}.

Your seat allows 150 turns: put several commands into one call. Scratch files only under ${SCRATCH}/${T.id}-r/, at most 50 MB, deleted before you report.
${LIMITS.replace(`Scratch files only under ${SCRATCH}/${T.id}-k/, at most 50 MB; leave no process running.`, 'Leave no process running.')}
You change nothing and commit nothing; leave the worktree as you found it (show git status --short and git rev-parse HEAD).

Verdict accept, fix or reject. A sentence that is untrue, or says more than the script does, is must-fix or should-fix; a sentence reported as not-reached or left without a good reason is should-fix. Give the full id of the commit you read and one line for the ticket's Log that begins "Review of ${T.id} at <the first eight characters of that commit>:".`
}

function fixPrompt(findings) {
  return `You are the documents writer ${A.fixer} (the doc-keeper seat). A reviewer read the documents ticket ${T.id} (${T.what}) and found what is listed below. Put right every must-fix and should-fix finding, and nothing else.

Your worktree: ${WT} (branch ${BR}; it holds the writers' commits since ${A.base}: keep them, commit on top). The ticket: ${T.file} in that worktree.

The findings:
${findings.map((f, i) => `${i + 1}. [${f.severity}] ${f.where}: ${f.what}\n   evidence: ${f.evidence}`).join('\n')}

${TURNS.replace('Work one sentence at a time: try it, write it, and COMMIT it at once (one commit a sentence, the message starts with the ticket\'s id and names the sentence\'s number).', 'Work one finding at a time: try it against the script, write the sentence, and COMMIT it at once (the message starts with the ticket\'s id).')}

The orchestrator's notes for this ticket: read the file ${T.notes_file} now, with the Read tool, whole: CHECKS and NOTES bind you as they bound the writers. BASE in that file is the commit ${A.base}.

${LIMITS}

Your report (the structured form): one entry for each finding in \`sentences\` (n is the finding's number; state written, already-true, left or not-reached; what you tried; the sentence as it stands now), the checks, and one line for the ticket's Log that begins "Fix pass of ${T.id}:".`
}

function confirmPrompt(findings, fix) {
  return `You are a code-reviewer for the documents ticket ${T.id}: a second look. A reviewer found what is listed below; a writer (${A.fixer}) says it put the findings right. You wrote none of it.

The change: in ${WT}, git -C ${WT} diff ${A.base} HEAD (the whole ticket), and the fix alone: the last commits (git -C ${WT} log --oneline ${A.base}..HEAD).

The findings:
${findings.map((f, i) => `${i + 1}. [${f.severity}] ${f.where}: ${f.what}`).join('\n')}

What the fixer reported: ${fix.report}
${fix.sentences.map(s => `  ${s.n}. [${s.state}] ${s.sentence}\n     tried: ${s.tried}`).join('\n')}

The orchestrator's notes: read the file ${T.notes_file} with the Read tool: REVIEW NOTES binds you. BASE is ${A.base}.
${LIMITS.replace(`Scratch files only under ${SCRATCH}/${T.id}-k/, at most 50 MB; leave no process running.`, `Scratch files only under ${SCRATCH}/${T.id}-r2/, at most 50 MB, deleted before you report; leave no process running.`)}
You change nothing and commit nothing. For each finding: is it put right (try the new sentence yourself against the script)? Did the fix break another sentence? Run the checks of the notes file again. Verdict accept, fix or reject, the full id of the commit you read, and one line for the ticket's Log that begins "Second look at ${T.id} at <the first eight characters of that commit>:".`
}

const out = { id: T.id, parts: [] }
phase('Write')
for (const part of A.parts) {
  const earlier = out.parts.filter(p => p.out).map(p => ({ n: p.n, log_line: p.out.log_line }))
  let w = null
  try {
    w = await agent(writePrompt(part, earlier), { label: `write:${T.id} part ${part.n}`, phase: 'Write', schema: WRITE_SCHEMA, ...WRITER })
  } catch (e) {
    out.parts.push({ n: part.n, who: part.who, error: String(e && e.message || e) })
    log(`${T.id} part ${part.n}: the writer ended without a report; back to the orchestrator`)
    return out
  }
  if (!w) { out.parts.push({ n: part.n, who: part.who, error: 'no result' }); return out }
  out.parts.push({ n: part.n, who: part.who, out: w })
}
const writes = out.parts.filter(p => p.out)
phase('Review')
out.review = await agent(reviewPrompt(writes), { label: `review:${T.id}`, phase: 'Review', agentType: 'code-reviewer', schema: REVIEW_SCHEMA })
const toFix = r => (r && r.findings || []).filter(f => f.severity === 'must-fix' || f.severity === 'should-fix')
if (!out.review || !toFix(out.review).length) return out
phase('Fix')
const findings = toFix(out.review)
try {
  out.fix = await agent(fixPrompt(findings), { label: `fix:${T.id}`, phase: 'Fix', schema: WRITE_SCHEMA, ...WRITER })
} catch (e) {
  out.fix_error = String(e && e.message || e)
  return out
}
if (!out.fix) return out
phase('Confirm')
out.confirm = await agent(confirmPrompt(findings, out.fix), { label: `confirm:${T.id}`, phase: 'Confirm', agentType: 'code-reviewer', schema: REVIEW_SCHEMA })
return out
