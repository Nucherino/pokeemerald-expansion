export const meta = {
  name: 'ticket-line',
  description: 'One ticket from its builder to its documents: built by a coder in a worktree of its own, read by a reviewer that did not build it, put right once by another coder and looked at again; then its documents written by a doc-keeper on the same branch, read by a reviewer that wrote none of them, put right once by another writer and looked at again',
  phases: [
    { title: 'Code', detail: 'build, review, one fix round, a second look' },
    { title: 'Documents', detail: 'write, review, one fix round, a second look' },
  ],
}
const A = args
const WF = '/path/to/scratch/wf'
const t = A.ticket
const MACHINE = A.machine || "Other runs use this machine: other agents in worktrees of their own, two QA agents that run tests in checkouts of their own, writers and reviewers of documents, and at times a run of the push gate's checks with four emulators in another worktree. Do not touch any of them. Run one command at a time, and a whole folder of tests at most once. Never run `make`, never `pre_push.py` without `--list` on the real repository, never anything under tests/play/, never agents/sim/sim.py, never a word of locks.py or scheduler.py that writes to the real repository's files (the real agents/orchestrator/queue.json holds five live jobs, and real lock files may be held by a running check: never write, delete or damage them), and never a writing word of agents/tickets/ticket.py (new, propose, set, yes, move, log, section, board) outside a made-up tickets folder: `check` only reads. Start no agent, no session and no scheduled task, and never the `claude` program. DISK: the machine's disk filled up today from agents' scratch copies. Your scratch folder is /path/to/scratch/<your ticket's id>-k/ (a reviewer: <id>-kr/, a fixer: <id>-kf/); keep it under 50 MB: made-up folders and made-up repositories of a few files (`git init` and the files you need; a clone of such a made-up repository is fine), one script copied to break it, never a copy or a clone of this repository with its working tree, and no `git worktree add`. Delete what you no longer need before you report. Leave no process of yours running (a made-up clone whose ref leads to a pipe left two `git show-ref` processes hanging today)."
const KNOWN = A.known || "Known before these tickets, not caused by them and not to be fixed here: (1) agents/sim/check_sets.py ends with 1 in a checkout that was never built (TLS-153). (2) While another run's four emulators play on this machine, three tests of the orchestrator's folder fail or time out: test_scheduler.py test_a_players_job_is_not_over_while_its_players_run; the simulator job's test of test_scheduler.py, through run_job.py's limit of 120 seconds; test_locks.py test_the_commands_exit_code_and_the_lock_while_it_runs (it also fails when `locks.py status` lists another worktree's running emulator between the two lines it matches) (TLS-127 holds all three). (3) Under the same load two more tests of test_locks.py about a killed run have each failed once and passed when run alone; if one fails for you, run it alone once and report both results. (4) test_locks.py BuildGuard runs `make -n` in app/: in a worktree that was never built this builds tools and generated files (ignored by git); if you run it, say so, and leave `git status --short` empty. (5) tests/tools_check.py skips one test without a file the build writes. A failure outside these is yours to explain."
const docMachine = id => A.doc_machine || `Other runs use this machine: other agents in worktrees of their own (builders, reviewers, a QA agent that runs tests), and at times a run of the push gate's checks with four emulators in another worktree. Do not touch any of them. Run one command at a time. The whole folder of the orchestrator's tests is not yours to run (one test file at a time is fine). NOTHING IS STARTED AND NO RECORD IS WRITTEN: never a writing word of agents/tickets/ticket.py (new, propose, set, yes, move, log, section, board) outside a made-up tickets folder (\`check\` only reads), never \`pre_push.py\` without \`--list\`, \`python3 agents/orchestrator/reference.py\` without \`--check\` is run only where rule 7 below asks for it (a generated page differs because of this ticket's change), never \`make\`, an emulator, anything under tests/play/ or the simulator, and never the \`claude\` program. DISK: the machine's disk filled up today from agents' scratch copies. Scratch files and made-up repositories go under /path/to/scratch/${id}-docs/ (the reviewer: ${id}-docs-r/, the fixer: ${id}-docs-f/); keep the folder under 50 MB: made-up repositories of a few files, never a copy or a clone of this repository with its working tree, no \`git worktree add\`; delete what you no longer need before you report, and leave no process of yours running. Never damage a ref, an object or packed-refs of this repository or of any worktree of it.`
const MACHINES_NOTE = A.machines_note || "Check machines ran parts of a check on Dec 30 for a landing; the orchestrator records their results in a ticket of its own. Write nothing about what a check machine has done. Leave every sentence that says a brief has not been followed on a real machine as it is."
const MACHINES_CHECK = A.machines_check || "Nothing new says what a check machine has done or that one has finished a job."
const out = { id: t.id }

phase('Code')
const wave = await workflow({ scriptPath: `${WF}/ticket-wave.js` }, {
  base: A.base, coders_at_once: 1, machine: MACHINE, known: KNOWN,
  fix_should: A.fix_should !== false, tickets: [t],
})
out.code = wave && wave[0]
const c = out.code
if (!c || c.error) return out
const last = c.confirm || c.review
if (!last || last.verdict !== 'accept') { log(`${t.id}: the code is not accepted (${last ? last.verdict : 'no verdict'}); no documents pass`); return out }
if (t.documents === false) return out

phase('Documents')
const commits = [].concat((c.build && c.build.commits) || [], (c.fix && c.fix.commits) || [], t.earlier_commits || [])
const forDocs = r => ((r && r.findings) || []).filter(f => f.in_paths === false || f.severity === 'note')
const proposals = [
  `The builder's proposed text for the documents:\n${(c.build && c.build.docs_text) || t.first_docs_text || '(none given)'}`,
  c.fix ? `The fixer's proposed text for the documents (where it differs from the builder's, it is the later one):\n${c.fix.docs_text || '(none given)'}` : '',
  `What the builder reported:\n${(c.build && c.build.report) || t.first_report || '(not given)'}`,
  c.fix ? `What the fixer reported:\n${c.fix.report}` : '',
  `The code reviewers' findings that lie outside the ticket's paths (a document, a generated page) and their notes:\n${JSON.stringify(forDocs(c.review).concat(forDocs(c.confirm)), null, 1)}`,
].filter(Boolean).join('\n\n')
const base = t.base || A.base
out.documents = await workflow({ scriptPath: `${WF}/merge-documents.js` }, {
  one_branch: true,
  worktree: `/home/user/wt/${t.id}`, branch: `t/${t.id}`,
  base: `${base} (the code is ${commits.join(' and ') || 'the commits since ' + base}, accepted by its reviewer; leave every file of the code as it is)`,
  writer: t.doc_writer, fixer: t.doc_fixer,
  machine: docMachine(t.id), machines_note: MACHINES_NOTE, machines_check: MACHINES_CHECK,
  proposals_inline: proposals, fix_should: true,
  tests: t.tests || "the commands the ticket's head names under `tests:` (read the ticket's file)",
  search: t.search || "the tool's name, each option, word or output line the change touches, and the key words of each sentence the builder names",
  tickets: [{ id: t.id, code: commits.join(' and ') || 'the commits since ' + base, what: t.what || ((c.fix || c.build || {}).log_line) || 'see the ticket', file: t.file, docs: t.docs || 'the passages named under PROPOSALS; search for more' }],
})
return out
