# Rounds

One line per round: what it cost and what it found, so the next round is planned with numbers.

| Date | Team | Question | Agents | Tokens | Tickets filed | Real | Built | Commit |
|---|---|---|---|---|---|---|---|---|
| Dec 24 | tools, docs | Can a reader find things? Split the players' tools by job; the hack's code in its own folder, tables apart from rules | 2 coders | 650k | 1 | 1 | 3 (TLS-003, DOC-001, TLS-004) | `b03afb754d` |
| Dec 25 | all (night round) | Build the owner's list; then: what do 18 fresh games, one a type, report? Fix the bugs and tool faults, draw the rest for the owner | 18 players (Haiku, high effort) on 5 machines; about 45 subagents (coders, 4 leads, inspectors) | players 99M of the small model (about $10); subagents about 10M | 37 | 33 | 34 on `master` (12 of the owner's list, 22 from the games); 6 animations and 9 looks drawn for the owner | `28d098a9d2` |
| Dec 25 | picks from the night report (ui, animation, sprites, text, balance) | Build the owner's picks; make Juan and the League harder to the owner's targets | 6 coders and senior coders, 1 inspector, 1 balance lead (stopped when it overran) | subagents about 2.5M, without the lead (not reported) | 4 (`BAL-008`, `BUG-008`, `ANI-008`, `TLS-023`) | 4 | 19 on `master` (party screen, six animations, type rim, richer colours, credits skip, texts, `BAL-008`, `BUG-008`); the checks moved to GitHub | `8ef051c17b` |
| Dec 25 | animation, tools (two tickets, no round) | Fix `ANI-008` and `TLS-023` on the owner's word | 2 coders | 282k | 1 (`TLS-024`) | 1 | 2 on `master` | this commit's parent and this one |
| Dec 25–26 | all (54 games, tag `all54`) | What do three games a type, one a starter, on the harder League report? New tickets for every team | 54 players (Haiku, high effort) on 18 machines, one a type | running | | | | |
