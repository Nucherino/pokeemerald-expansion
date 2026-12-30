# The orchestrator, the audit of Dec 30: from QA of TLS-177 (two notes older than that ticket)

## A check record that is not UTF-8 ends the gate with a traceback and not with a reason
team: tools
owner_team: engineering
priority: low
size: small
seen: 1
needs_owner: no
evidence: QA of TLS-177 at `a02565ae` (its report of Dec 30; the note is in that ticket's Log): in a made-up repository a committed `lint.json` of the bytes 00 ff fe 01 made `pre_push.py --gate`, old script and new, end with exit 1 and a `UnicodeDecodeError` traceback, without a `no push` line
paths: agents/orchestrator/pre_push.py, agents/orchestrator/tests/test_pre_push.py, agents/orchestrator/reference.py, docs/ops/reference/push-gate-checks.md
tests: cd agents/orchestrator/tests && python3 -m unittest test_pre_push test_reference; python3 agents/orchestrator/reference.py --check

### What
The push gate reads each check's committed record. A record whose bytes are not UTF-8 text makes the gate
end with a Python traceback. The push is still refused, so nothing gets through; the reader is left without
the gate's own sentence that names the record to put right.

### Expected outcome
A record that cannot be read as text is one more reason of the gate, said in the gate's own words with the
record's path, and the push is refused as it is today.

### Proposed change
Where the gate reads a committed record, bytes that are not UTF-8 count as a record that cannot be read
(the reason the gate already gives for a record that is not JSON). No record that passes today is refused,
and no refusal of today is loosened. If the change touches a function whose fingerprint `reference.py`
keeps, that script and its page are changed with it.

### Accepted when
- A new test in `test_pre_push.py`, failing without the change: a made-up repository with a committed record
  of bytes that are not UTF-8: `--gate` ends with 1, prints the `no push` line with a reason that names the
  record, and no traceback.
- Every other test of the gate passes unchanged.

## A part's record committed as executable is skipped by collect without a line
team: tools
owner_team: engineering
priority: low
size: small
seen: 1
needs_owner: no
evidence: QA of TLS-177 at `a02565ae` (its report of Dec 30; the note is in that ticket's Log): a made-up branch with `long.part-1-of-3.json` of file mode 100755 beside parts 2 and 3: `gate_parts.py collect`, old script and new, ends with 1 and "the gate would NOT count what is here", and no line names the skipped file
paths: agents/orchestrator/gate_parts.py, agents/orchestrator/tests/test_gate_parts.py
tests: cd agents/orchestrator/tests && python3 -m unittest test_gate_parts

### What
`gate_parts.py collect` copies the records of a check's parts from the check machines' branches. A record
committed with the executable bit is skipped, and no line says so. The tool's own `publish` never writes
such a file, so only a branch made by hand can hold one. Collect still ends with 1 and says the gate would
not count what is here; the reader is not told which file was left out.

### Expected outcome
Every file collect leaves out is named in a line with the reason, this one too.

### Proposed change
Where collect lists a branch's records, a record with another file mode than the one `publish` writes is
named in the lines collect already prints for what it did not copy. What collect copies and its exit codes
do not change.

### Accepted when
- A new test in `test_gate_parts.py`, failing without the change: a made-up branch with one part's record
  of mode 100755: collect ends with 1 as before, and one of its lines names the file and says why it was
  not copied.
- Every other test of the file passes unchanged.
