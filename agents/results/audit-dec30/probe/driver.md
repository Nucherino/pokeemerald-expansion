Seat probe, driver's notes

Commit probed: 6973efd90ee7ed777b99b5819a29ed92975cc02e (tree clean before the plan step)
Day and time (UTC): Wed Dec 30 06:49:35 UTC 2026

Step 2, the driver's own search (one call, before any seat was started)
Came back with a definition:
  CronCreate, CronDelete, CronList, ScheduleWakeup,
  mcp__claude-code-remote__create_session, mcp__claude-code-remote__create_trigger,
  mcp__claude-code-remote__send_message, NotebookEdit, WebSearch
  (RemoteTrigger came back with nothing)
Already callable without a search:
  ScheduleWakeup, mcp__claude-code-remote__create_session,
  mcp__claude-code-remote__create_trigger, mcp__claude-code-remote__send_message

Seats started: 25 of 25, in the plan's order, five at a time.
collect (exit 0): 25 of 25 planned seats pass, 0 faults
check (exit 0): 25 of 25 planned seats pass, 0 faults
Fault lines: none.
Step 6 notes: none needed, since there were no faults.
Starts refused or agents ended with an error: none.
Each seat was started once and nothing else was started.

Tools of other servers (not gba, not claude-code-remote) that can be loaded later and whose
names suggest they could start a session, an agent, a schedule or a trigger: 0

Cost (agent_cost.py, total lines; columns: msgs, input, cache write, cache read, output, weighted)
all      68  139  519,851  3,496,720  78,387  1,391,563
sonnet   46   95  331,551  2,958,708  49,415    957,481
opus      2    4   34,697     31,516   2,088     56,967
haiku     2    4   34,575     31,201   3,308     62,883
fable    18   36  119,028    475,295  23,576    314,232
The script's own notes: the session was still running, so the numbers are not final; and
111,854 tokens written to the one-hour cache make the weighted sum low by 83,890.
