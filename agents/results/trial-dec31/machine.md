# Machine report: the trial of Dec 31

## (a) Times (UTC)
- Starting line run once: 14:23 (agents/players/fleet.sh play JOB=trial-dec31; it started three sessions at 14:23).
- Last game ended: 14:39 (fairy-average-0-trial31 done; the other two done at 14:35 and 14:37 per batch.log).

## (b) interview.log lines with the word 'skipped'
None. interview.log has 3 lines in total.

## (c) backup-failed.log
none

## (d) batch.log, last 40 lines
```
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
14:23 steel-average-0-trial31: session 1 starts at 0:00 of play, 0 badges
14:23 fighting-average-0-trial31: session 1 starts at 0:00 of play, 0 badges
14:23 fairy-average-0-trial31: session 1 starts at 0:00 of play, 0 badges
14:26 steel-average-0-trial31: session 2 starts at 0:22 of play, 0 badges
14:27 fighting-average-0-trial31: session 2 starts at 0:30 of play, 0 badges
14:27 fairy-average-0-trial31: session 2 starts at 0:28 of play, 0 badges
14:29 fairy-average-0-trial31: session 3 starts at 0:42 of play, 0 badges
14:29 steel-average-0-trial31: session 3 starts at 0:46 of play, 1 badges
14:30 fighting-average-0-trial31: session 3 starts at 0:44 of play, 1 badges
14:33 fighting-average-0-trial31: session 4 starts at 1:03 of play, 1 badges
14:34 fairy-average-0-trial31: session 4 starts at 1:15 of play, 0 badges
14:35 fighting-average-0-trial31: done
14:35 steel-average-0-trial31: session 4 starts at 1:33 of play, 1 badges
14:35 fairy-average-0-trial31: session 5 starts at 1:21 of play, 0 badges
14:37 steel-average-0-trial31: done
14:39 fairy-average-0-trial31: done
run                   state    badges  hours battles losses caught  calls   ktok      $ bugs hints
fairy-average-0-trial31done          2   1.92      82      2      4    233    666   0.07    2     0
fighting-average-0-trial31done          2   1.21      52      2      2    158    502   0.05    5     1
steel-average-0-trial31done          2   1.69      93      1      2    195    566   0.06    2     1
```

## (d) keep.log, last 10 lines
```
fatal: ambiguous argument 'origin/master': unknown revision or path not in the working tree.
Use '--' to separate paths from revisions, like this:
'git <command> [<revision>...] -- [<file>...]'
remote: 
```

## (e) playthrough.py --report
```
run                   state    badges  hours battles losses caught  calls   ktok      $ bugs hints
fairy-average-0-trial31done          2   1.92      82      2      4    233    666   0.07    2     0
fighting-average-0-trial31done          2   1.21      52      2      2    158    502   0.05    5     1
steel-average-0-trial31done          2   1.69      93      1      2    195    566   0.06    2     1
```

## (f) Errors seen by the machine's own commands
Command: tail -n 10 agents/results/keep.log (and tail -n 30 agents/results/keep.log)
```
fatal: ambiguous argument 'origin/master': unknown revision or path not in the working tree.
Use '--' to separate paths from revisions, like this:
'git <command> [<revision>...] -- [<file>...]'
```

The keeper's own log shows this line from the author lookup of origin/master (the checkout has no local origin/master ref); the keeper still committed its reports (commit 9628aea4). git config user.name was already set, so the identity step was not needed.

Note: the run's 'NOT saved' check from backup.py save: none (fairy, fighting and steel all printed 'saved').
