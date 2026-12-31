"""Helpers for the orchestrator's ticket records: every call goes through the repository's ticket tool."""
import json, re, subprocess, sys
REPO = '/home/user/pokeemerald-expansion'
RESULTS = '/path/to/scratch/wave3f_results.json'
WF = '/path/to/this/session/subagents/workflows/'

def t(*a, ok=True):
    r = subprocess.run(['python3', 'agents/tickets/ticket.py', *a], capture_output=True, text=True, cwd=REPO)
    if r.returncode:
        print('REFUSED:', ' '.join(a)[:100], '->', r.returncode, (r.stdout + r.stderr).strip()[:400])
        if ok:
            sys.exit(1)
    return r.returncode

PREFIX = re.compile(r'^\d{4}-\d{2}-\d{2}, [^:]{1,40}: ')

def own(ticket, line, by):
    """An agent's own line; True when leading day-and-name words had to be left off for the tool to take it."""
    if t('log', ticket, line, '--by', by, ok=False) == 0:
        return False
    m = PREFIX.match(line)
    if not m:
        print('cannot record', ticket, by); sys.exit(1)
    t('log', ticket, line[m.end():], '--by', by)
    return True

def results(run=None, suffix=''):
    res = json.load(open(RESULTS))
    if run:
        rows = [json.loads(l) for l in open(WF + run + '/journal.jsonl')]
        lab = {r['agentId']: r.get('label') for r in rows if r.get('type') == 'started'}
        done = set()
        for r in rows:
            if r.get('type') == 'result':
                res[lab[r['agentId']] + suffix] = r['result']; done.add(r['agentId'])
        json.dump(res, open(RESULTS, 'w'), indent=1)
        print(run, [(l, 'done' if a in done else 'running') for a, l in lab.items()])
    return res

def show(v, n=3000):
    if v is None:
        print('NONE'); return
    if isinstance(v, str):
        print(v[:n]); return
    if 'verdict' in v:
        print('verdict', v['verdict'], '| scope_ok', v.get('scope_ok')); print('SUMMARY:', v['summary'][:n]); print('LOG:', v['log_line'])
        for f in v.get('findings', []):
            print('  -', f['severity'], '|', f['where'][:140], '|', f['what'][:800], '| EVID:', f['evidence'][:300])
    else:
        print('done', v.get('done'), v.get('commits'), v.get('files_changed'), 'outside', v.get('outside_paths'))
        print('LOG:', v.get('log_line')); print('REPORT:', (v.get('report') or '')[:n]); print('DOCS:', (v.get('docs_text') or '')[:n])
        for c in v.get('checks', []):
            print('   CHECK', c.get('passed'), '|', c.get('command', '')[:100], '|', c.get('last_line', '')[:160])
