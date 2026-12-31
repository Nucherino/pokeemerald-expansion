export const meta = {
  name: 'doc-lanes2',
  description: 'One documents ticket written in lanes side by side, each lane in a worktree of its own with doc-keepers one after another (the seat ends an agent at 60 turns); each lane is then read by reviewers that wrote none of it, each on a share of its parts, put right once by other writers and looked at again',
  phases: [
    { title: 'Write', detail: 'lanes side by side; inside a lane one doc-keeper a part, one after another; a commit after each point', model: 'sonnet' },
    { title: 'Review', detail: 'code-reviewers on shares of the parts of a lane; none of them wrote any of it' },
    { title: 'Fix', detail: 'other doc-keepers put right what must be fixed, one after another', model: 'sonnet' },
    { title: 'Confirm', detail: 'the reviewer seat looks at the fixes and gives the lane its verdict' },
  ],
}

const SCRATCH = '/path/to/scratch'
const MAIN = '/home/user/pokeemerald-expansion'
const A = args
const T = A.ticket
// the seat documentation-architectural of agents/config/models.yaml: its model and effort are given at the start
const WRITER = { agentType: 'doc-keeper', model: 'sonnet', effort: 'high' }

const WRITE_SCHEMA = {
  type: 'object',
  properties: {
    done: { type: 'boolean', description: 'true only if every point of your part is written, already true or left with a reason, and the checks ran' },
    report: { type: 'string', description: 'at most 900 tokens: which commands you ran again for the page pass and which you checked by reading; what differed' },
    commits: { type: 'array', items: { type: 'string' } },
    sentences: { type: 'array', items: { type: 'object', properties: {
      n: { type: 'integer' }, state: { type: 'string', enum: ['written', 'already-true', 'left', 'not-reached'] },
      tried: { type: 'string', description: 'the command or lines you ran and what they printed, short' },
      sentence: { type: 'string', description: 'the sentence as it stands in the document now (for a page pass: what you changed, in a few words)' } }, required: ['n', 'state', 'tried', 'sentence'] } },
    checks: { type: 'array', items: { type: 'object', properties: { command: { type: 'string' }, last_line: { type: 'string' }, passed: { type: 'boolean' } }, required: ['command', 'last_line', 'passed'] } },
    found: { type: 'array', items: { type: 'string' }, description: 'faults of a script (not of the page) that a sentence showed; documents that are not yours with an untrue sentence (file, sentence, what is true)' },
    log_line: { type: 'string', description: 'one line for the ticket Log, at most 300 characters' },
  },
  required: ['done', 'report', 'commits', 'sentences', 'checks', 'found', 'log_line'],
}
const REVIEW_SCHEMA = {
  type: 'object',
  properties: {
    verdict: { type: 'string', enum: ['accept', 'fix', 'reject'] },
    summary: { type: 'string', description: 'at most 900 tokens: for each of the ten gates what you did and what you found; which shown outputs you sampled' },
    findings: { type: 'array', items: { type: 'object', properties: {
      severity: { type: 'string', enum: ['must-fix', 'should-fix', 'note'] }, where: { type: 'string', description: 'the file and the sentence' }, what: { type: 'string' }, evidence: { type: 'string' } },
      required: ['severity', 'where', 'what', 'evidence'] } },
    checks: { type: 'array', items: { type: 'object', properties: { command: { type: 'string' }, last_line: { type: 'string' }, passed: { type: 'boolean' } }, required: ['command', 'last_line', 'passed'] } },
    commit: { type: 'string', description: 'the full id of the commit you read (git rev-parse HEAD in the worktree)' },
    log_line: { type: 'string', description: 'one line for the ticket Log, at most 300 characters' },
  },
  required: ['verdict', 'summary', 'findings', 'checks', 'commit', 'log_line'],
}

const TURNS = `YOUR SEAT ENDS YOU AT 60 TURNS, WITHOUT A WARNING AND WITHOUT YOUR REPORT (writers before you lost all their work that way). A turn is one message of yours, with its tool calls. So:
- Put several commands into ONE Bash call, and make several tool calls in ONE message where they do not depend on each other (several Edit calls of one page in one message). Do not read a file in many small pieces: read a page once, whole.
- Work one page at a time, and one point at a time: try it, write it, and COMMIT it at once (one commit a point, the message starts with the ticket's id and names the point's number). What is committed is kept even if you are ended.
- Count your turns. At turn 40 at the latest stop taking up new points: run the checks (one Bash call), and hand in your report. A point you did not reach is reported as not-reached; another writer takes it. A short true report in time is worth more than a whole one that never arrives.`

function limits(L, who, kind) {
  const scratch = kind === 'reader'
    ? `Scratch files only under ${SCRATCH}/${T.id}/${who}/ (make it; your own), at most 50 MB, removed before you report after \`test -d\`; leave no process running.`
    : `Scratch files only under ${SCRATCH}/${T.id}/${who}/ (make it; your own), at most 50 MB, removed at the end after \`test -d\`; leave no process running.`
  return `LIMITS:
- ${A.machine || ''}
- Work only in the worktree ${L.worktree} (branch ${L.branch}); start every command there. Never change anything in ${MAIN} (the main checkout) or in another worktree. Other lanes work at the same time in worktrees of their own: their files are not yours, and you never enter their worktrees.
- What may be run and what is never run is in the notes file's section WHAT MAY BE RUN: it holds for you word for word. Never \`make\`, never an emulator, nothing under tests/play/, no simulator, nothing under agents/players/. Start no agent, no session, no scheduled task; never the \`claude\` program.
- Do not run the writing words of agents/tickets/ticket.py (new, propose, set, yes, unyes, move, log, section, board); edit no ticket and not the board.
- Never push, never \`git config\`, never \`git worktree add\`, never \`git stash\`, never a copy or a clone of this repository. ${scratch}
- Commit with plain messages; do not pass --author; a commit message holds no Co-Authored-By line, no model's name and no session link. The repository is public: no names of people, session ids or machine paths (nothing that begins /home/, /root/ or /tmp/) in any file, commit message or report sentence that is meant for a document.`
}

function writePrompt(L, part, earlier, again) {
  return `You are the documents writer ${part.who} (the doc-keeper seat) for PART ${part.n} of the ticket ${T.id}: ${T.what}

Your worktree: ${L.worktree} (branch ${L.branch}, made from commit ${A.base}${earlier.length ? '; it already holds the commits of the writers of the earlier parts of this lane: keep them, and commit on top' : ''}). This is LANE ${L.name}: ${L.what}

YOUR PAGES: ${part.pages.join(', ')}. You change these and no other file.
YOUR POINTS: the numbered points ${part.points.join(', ')} of the notes file, and no others. ${again ? `A writer before you (${again.first}) had this part and ${again.had_report ? 'reported these points as not reached' : 'was ended by its seat without a report'}: first look at what it committed (git log --oneline ${A.base}..HEAD -- ${part.pages.join(' ')}), do not redo a point that has its commit, and take up the rest.` : ''}${earlier.length ? '\nWhat the writers before you in this lane did (for your information; do not redo it):\n' + earlier.map(e => `- part ${e.n}: ${e.log_line}`).join('\n') : ''}

${TURNS}

The orchestrator's notes for this ticket: read the file ${A.notes_file} now, with the Read tool, whole. Its sections WHAT THIS PASS IS FOR, THE LANES AND WHAT IS YOURS, HOW A POINT IS DONE, WHAT MAY BE RUN, CHECKS, your part's numbered points, WHAT IS TRUE ON THIS MACHINE and A RULE FOR EVERY COMMAND YOU RUN are part of this brief, word for word. BASE in that file is the commit ${A.base}. You need not read the ticket's long Log: your points are in the notes file.

${limits(L, part.who, 'writer')}

Your report (the structured form): done; a short report; your commits; one entry for EACH of your points (its number, its state, what you tried with its output, and the sentence as it stands now; for a page-pass point: which commands you ran again, which you checked by reading, and what you changed); the checks with their last lines; what you found that is a fault of a script or of a document that is not yours; and one line for the ticket's Log.`
}

function reviewPrompt(L, half, writes) {
  const mine = writes.filter(w => half.parts.includes(String(w.n).replace('+', '')))
  return `You are a code-reviewer for the documents ticket ${T.id}: ${T.what}

You wrote none of it. LANE ${L.name}: ${L.what} The change: in ${L.worktree}, the commits of branch ${L.branch} since ${A.base} (git -C ${L.worktree} diff ${A.base} HEAD). Other reviewers read the other parts of this lane at the same time; they change nothing either.

YOUR PAGES (all of them, changed or not): ${half.pages.join(', ')}. YOUR POINTS: the numbered points of the notes file that belong to the parts ${half.parts.join(', ')}.

What the writers of those parts reported, point by point:
${mine.map(w => `PART ${w.n} (${w.who}): ${w.out.report}\n` + w.out.sentences.map(s => `  ${s.n}. [${s.state}] ${s.sentence}\n     tried: ${s.tried}`).join('\n') + (w.out.found.length ? '\n  found: ' + w.out.found.join(' | ') : '')).join('\n')}

The orchestrator's notes: read the file ${A.notes_file} now, with the Read tool, whole: its section REVIEW NOTES is part of this brief, word for word; HOW A POINT IS DONE, WHAT MAY BE RUN and the numbered points are what the writers were told, and WHAT MAY BE RUN and A RULE FOR EVERY COMMAND YOU RUN hold for you too. BASE in that file is the commit ${A.base}.

Your seat allows 150 turns: put several commands into one call (one Bash call a page for its reading commands).
${limits(L, half.name, 'reader')}
You change nothing and commit nothing; leave the worktree as you found it (show git status --short and git rev-parse HEAD).

Verdict accept, fix or reject. A sentence that is untrue, or says more than the script does, is must-fix or should-fix; a shown output that is not what the command prints (apart from numbers that grow, which the page must call an example) is should-fix; a point reported as not-reached or left without a good reason is should-fix; a link or pointer from one set into the other is must-fix. Say for each finding the file and the sentence, and what is true, so that a writer can put it right without asking. Give the full id of the commit you read and one line for the ticket's Log that begins "Review of ${T.id}, lane ${L.name} (${half.label}), at <the first eight characters of that commit>:".`
}

function fixPrompt(L, who, findings, first) {
  return `You are the documents writer ${who} (the doc-keeper seat). Reviewers read LANE ${L.name} of the documents ticket ${T.id} (${L.what}) and found what is listed below. Put right every finding of YOUR list, and nothing else.

Your worktree: ${L.worktree} (branch ${L.branch}; it holds the writers' commits since ${A.base}${first ? '' : ' and those of a fixer before you'}: keep them, commit on top). You change only pages of this lane.

YOUR FINDINGS:
${findings.map(f => `${f.i}. [${f.severity}] ${f.where}: ${f.what}\n   evidence: ${f.evidence}`).join('\n')}

${TURNS.replace('Work one page at a time, and one point at a time: try it, write it, and COMMIT it at once (one commit a point, the message starts with the ticket\'s id and names the point\'s number).', 'Work one finding at a time: try it against the script, write the sentence, and COMMIT it at once (the message starts with the ticket\'s id and names the finding\'s number).')}

The orchestrator's notes for this ticket: read the file ${A.notes_file} now, with the Read tool, whole: HOW A POINT IS DONE, WHAT MAY BE RUN, CHECKS, WHAT IS TRUE ON THIS MACHINE and A RULE FOR EVERY COMMAND YOU RUN bind you as they bound the writers. BASE in that file is the commit ${A.base}.

${limits(L, who, 'writer')}

Your report (the structured form): one entry for each finding in \`sentences\` (n is the finding's number; state written, already-true, left or not-reached; what you tried; the sentence as it stands now), the checks, and one line for the ticket's Log that begins "Fix pass of ${T.id}, lane ${L.name}:".`
}

function confirmPrompt(L, findings, fixes) {
  return `You are a code-reviewer for the documents ticket ${T.id}: the second look at LANE ${L.name} (${L.what}). Reviewers found what is listed below; ${fixes.length > 1 ? 'writers say they' : 'a writer says it'} put the findings right. You wrote none of it.

The change: in ${L.worktree}, git -C ${L.worktree} diff ${A.base} HEAD (the whole lane), and the fixes alone: the last commits (git -C ${L.worktree} log --oneline ${A.base}..HEAD).

The findings:
${findings.map(f => `${f.i}. [${f.severity}] ${f.where}: ${f.what}`).join('\n')}

What the fixers reported:
${fixes.map(x => `${x.who}: ${x.out.report}\n` + x.out.sentences.map(s => `  ${s.n}. [${s.state}] ${s.sentence}\n     tried: ${s.tried}`).join('\n')).join('\n')}

The orchestrator's notes: read the file ${A.notes_file} with the Read tool, whole: REVIEW NOTES, WHAT MAY BE RUN and A RULE FOR EVERY COMMAND YOU RUN bind you. BASE is ${A.base}.
${limits(L, 'confirm-' + L.name, 'reader')}
You change nothing and commit nothing. For each finding: is it put right (try the new sentence yourself against the script)? Did a fix break another sentence, a link or a picture (draw every picture page a fix touched)? Then for the WHOLE lane at this commit: the checks of the notes file's section CHECKS for this lane, each with its last line. Your verdict is the lane's: accept, fix or reject, the full id of the commit you read, and one line for the ticket's Log that begins "Second look at ${T.id}, lane ${L.name}, at <the first eight characters of that commit>:".`
}

async function lane(L) {
  const res = { name: L.name, parts: [] }
  const spares = [...(L.spares || [])]
  for (const part of L.parts) {
    const earlier = res.parts.filter(p => p.out).map(p => ({ n: p.n, log_line: p.out.log_line }))
    let w = null, err = null
    try {
      w = await agent(writePrompt(L, part, earlier, null), { label: `write:${part.n} ${part.who}`, phase: 'Write', schema: WRITE_SCHEMA, ...WRITER })
    } catch (e) { err = String(e && e.message || e) }
    res.parts.push(w ? { n: part.n, who: part.who, out: w } : { n: part.n, who: part.who, error: err || 'no result' })
    const left = w ? w.sentences.filter(s => s.state === 'not-reached').map(s => s.n) : part.points
    if (left.length && spares.length) {
      const who = spares.shift()
      log(`${T.id} part ${part.n}: ${w ? 'points not reached: ' + left.join(', ') : 'the writer ended without a report'}; ${who} takes them`)
      let w2 = null, err2 = null
      try {
        w2 = await agent(writePrompt(L, { ...part, who, points: left }, earlier, { first: part.who, had_report: !!w }), { label: `write:${part.n}+ ${who}`, phase: 'Write', schema: WRITE_SCHEMA, ...WRITER })
      } catch (e) { err2 = String(e && e.message || e) }
      res.parts.push(w2 ? { n: part.n + '+', who, out: w2 } : { n: part.n + '+', who, error: err2 || 'no result' })
    } else if (left.length) {
      log(`${T.id} part ${part.n}: points left (${left.join(', ')}) and no spare writer: back to the orchestrator`)
    }
  }
  const writes = res.parts.filter(p => p.out)
  const reviews = await parallel(L.halves.map(h => () => agent(reviewPrompt(L, h, writes), { label: `review:${h.name}`, phase: 'Review', agentType: 'code-reviewer', schema: REVIEW_SCHEMA })))
  res.reviews = L.halves.map((h, i) => ({ name: h.name, label: h.label, out: reviews[i] || null }))
  let i = 0
  const findings = reviews.filter(Boolean).flatMap(r => r.findings.filter(f => f.severity === 'must-fix' || f.severity === 'should-fix')).map(f => ({ ...f, i: ++i }))
  res.findings = findings
  if (!findings.length) return res
  const fixers = [...(L.fixers || [])]
  const size = Math.ceil(findings.length / Math.max(1, Math.min(fixers.length, Math.ceil(findings.length / 10))))
  res.fixes = []
  for (let k = 0; k < findings.length; k += size) {
    const who = fixers.shift()
    if (!who) { log(`${T.id} lane ${L.name}: findings left and no fixer's name: back to the orchestrator`); break }
    const mine = findings.slice(k, k + size)
    let x = null, err = null
    try {
      x = await agent(fixPrompt(L, who, mine, k === 0), { label: `fix:${L.name} ${who}`, phase: 'Fix', schema: WRITE_SCHEMA, ...WRITER })
    } catch (e) { err = String(e && e.message || e) }
    res.fixes.push(x ? { who, findings: mine.map(f => f.i), out: x } : { who, findings: mine.map(f => f.i), error: err || 'no result' })
  }
  const done = res.fixes.filter(x => x.out)
  if (!done.length) return res
  res.confirm = await agent(confirmPrompt(L, findings, done), { label: `confirm:${L.name}`, phase: 'Confirm', agentType: 'code-reviewer', schema: REVIEW_SCHEMA })
  return res
}

const lanes = await parallel(A.lanes.map(L => () => lane(L).catch(e => ({ name: L.name, error: String(e && e.message || e) }))))
return { id: T.id, lanes }
