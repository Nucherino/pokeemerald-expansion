#!/usr/bin/env python3
"""diff_check.py TIP ID [ID ...]: for each ticket, the files under its paths that differ between the commit of its
reviewer's newest verdict and TIP. An empty list: the verdict counts for TIP."""
import glob, re, subprocess, sys
tip, *ids = sys.argv[1:]
for tid in ids:
    s = open(glob.glob(f'agents/tickets/open/{tid}-*.md')[0]).read()
    paths = [p.strip() for p in re.search(r'^paths: (.*)$', s, re.M).group(1).split(',')]
    verdicts = re.findall(r'^- \d{4}-\d\d-\d\d, (code-reviewer|qa-release): verdict (\S+) for commit ([0-9a-f]{40})', s, re.M)
    rev = [v for v in verdicts if v[0] == 'code-reviewer']
    if not rev:
        print(tid, 'NO REVIEWER VERDICT'); continue
    who, verdict, commit = rev[-1]
    changed = subprocess.run(['git', 'diff', '--name-only', commit, tip, '--', *paths], capture_output=True, text=True).stdout.split()
    print(tid, verdict, commit[:8], '->', tip[:8], 'CHANGED: ' + ', '.join(changed) if changed else 'same under its paths', f'({len(paths)} paths)')
