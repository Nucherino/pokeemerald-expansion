#!/usr/bin/env python3
"""sets_check.py [ROOT]: the two sets of documents (docs/learn and docs/ops). It only reads.

For each set: every page of the set is reached from the set's start page (README.md) by links; every link of a page
leads to a file that exists; no page links into the other set, and no page names a path of the other set in its
text. Prints one line a set and one line a fault; ends with 1 when there is a fault."""
import os
import re
import sys

# without ROOT: the repository this script is in, three folders up from its own
root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
SETS = {"docs/learn": "docs/ops", "docs/ops": "docs/learn"}
faults = 0


def pages(folder):
    out = []
    for where, _, files in os.walk(os.path.join(root, folder)):
        out += [os.path.join(where, f) for f in files if f.endswith(".md")]
    return sorted(out)


def links(page):
    text = re.sub(r"```.*?```", "", open(page, encoding="utf-8").read(), flags=re.S)
    out = []
    for m in LINK.finditer(text):
        target = m.group(1).split("#")[0]
        if target and not re.match(r"[a-z]+:", target):
            out.append(os.path.normpath(os.path.join(os.path.dirname(page), target)))
    return out


for folder, other in SETS.items():
    all_pages = pages(folder)
    start = os.path.join(root, folder, "README.md")
    seen, todo, leaving, missing, crossing = set(), [start], 0, [], []
    while todo:
        page = todo.pop()
        if page in seen or not os.path.isfile(page):
            continue
        seen.add(page)
        for target in links(page):
            rel = os.path.relpath(target, root)
            if not os.path.exists(target):
                missing.append((os.path.relpath(page, root), rel))
            elif rel.startswith(other + "/") or rel == other:
                crossing.append((os.path.relpath(page, root), rel))
            elif rel.startswith(folder + "/") and rel.endswith(".md"):
                todo.append(target)
            else:
                leaving += 1
    not_reached = [os.path.relpath(p, root) for p in all_pages if p not in seen]
    named = []
    for page in all_pages:
        for n, line in enumerate(open(page, encoding="utf-8"), 1):
            if other in line or other.replace("docs/", "../") + "/" in line:
                named.append("%s:%d" % (os.path.relpath(page, root), n))
    print("%s: %d pages, %d reached from its start page, %d links to files outside the set (none into %s), "
          "%d not reached, %d links to missing files, %d links into the other set, %d lines that name the other set"
          % (folder, len(all_pages), len(seen), leaving, other, len(not_reached), len(missing), len(crossing),
             len(named)))
    for p in not_reached:
        print("  NOT REACHED:", p)
    for p, t in missing:
        print("  MISSING: %s links %s" % (p, t))
    for p, t in crossing:
        print("  INTO THE OTHER SET: %s links %s" % (p, t))
    for p in named:
        print("  NAMES THE OTHER SET:", p)
    faults += len(not_reached) + len(missing) + len(crossing) + len(named)
sys.exit(1 if faults else 0)
