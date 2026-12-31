#!/usr/bin/env python3
"""merge_ticket2.py WORKTREE BASE TIP "MESSAGE" COMMIT [COMMIT ...]
One ticket onto the audit branch as ONE commit. A file that only the named commits of the integration branch touch
is taken as it is at TIP against BASE. A file that another commit of the branch touches too (a document two tickets
share) gets only the named commits' own changes, oldest first. Prints which files were shared."""
import subprocess, sys
MAIN = '/home/user/pokeemerald-expansion'
TRAILER = "\n\nCo-Authored-By: Claude <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/SESSION\n"
def run(*a, cwd=MAIN, data=None, ok=True):
    r = subprocess.run(a, cwd=cwd, input=data, capture_output=True)
    if ok and r.returncode:
        sys.exit(f"FAILED: {' '.join(a)[:200]}\n{r.stdout.decode()[-1500:]}\n{r.stderr.decode()[-1500:]}")
    return r.stdout
wt, base, tip, message, *commits = sys.argv[1:]
touched = lambda c: {f for f in run('git', 'show', '--name-only', '--format=', c, cwd=wt).decode().split('\n') if f}
order = run('git', 'rev-list', '--reverse', f'{base}..{tip}', cwd=wt).decode().split()
named = [c for c in order if any(c.startswith(n) for n in commits)]
assert len(named) == len(commits), (named, commits)
files = sorted(set().union(*[touched(c) for c in named]))
others = [c for c in order if c not in named]
shared = sorted({f for c in others for f in touched(c) & set(files)})
own = [f for f in files if f not in shared]
if run('git', 'diff', '--cached', '--name-only').strip():
    sys.exit("REFUSED: something is staged already")
if run('git', 'status', '--porcelain', '--untracked-files=no').strip():
    sys.exit("REFUSED: the checkout has changes")
run('git', 'apply', '--3way', '--index', '-', data=run('git', 'diff', '--binary', base, tip, '--', *own, cwd=wt))
for c in named:
    mine = sorted(touched(c) & set(shared))
    if mine:
        run('git', 'apply', '--3way', '--index', '-', data=run('git', 'diff', '--binary', f'{c}^', c, '--', *mine, cwd=wt))
if b'<<<<<<<' in run('git', 'diff', '--cached'):
    sys.exit("REFUSED: a conflict was left in the staged change (git reset --hard to undo)")
run('git', 'commit', '-q', '-m', message + TRAILER)
sha = run('git', 'rev-parse', 'HEAD').decode().strip()
blob = lambda rev, f, cwd: run('git', 'rev-parse', f'{rev}:{f}', cwd=cwd, ok=False)
bad = [f for f in own if blob(sha, f, MAIN) != blob(tip, f, wt)]
print(sha, len(files), 'files;', 'DIFFERENT FROM THE TIP: ' + ', '.join(bad) if bad else f'{len(own)} as at the tip')
for f in shared:
    print('  shared with another ticket of the branch:', f, '(as at the tip)' if blob(sha, f, MAIN) == blob(tip, f, wt) else '(not yet as at the tip)')
