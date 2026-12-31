#!/usr/bin/env python3
"""lane_blobs.py WORKTREE LIST: compares every file of LIST (lines: BLOB LANE TIP PATH, the blob that the lane's
second look accepted) with the file at HEAD of WORKTREE. Prints the files that differ and a count. It only reads."""
import subprocess
import sys

wt, listing = sys.argv[1], sys.argv[2]
same, changed = 0, []
for line in open(listing):
    blob, lane, tip, path = line.split()
    now = subprocess.run(["git", "-C", wt, "rev-parse", "HEAD:" + path], capture_output=True, text=True).stdout.strip()
    if now == blob:
        same += 1
    else:
        changed.append((lane, tip, path))
for lane, tip, path in changed:
    print("changed since lane %s's second look (%s): %s   [git diff t/doc18-%s HEAD -- %s]" % (lane, tip, path, lane, path))
print("%d files as their lane's second look accepted them, %d changed since" % (same, len(changed)))
