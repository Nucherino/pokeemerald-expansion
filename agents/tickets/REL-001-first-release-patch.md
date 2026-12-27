---
id: REL-001
team: release
title: First release patch
status: approved
needs_owner: yes
size: normal
seen: 1
found_by: the orchestrator
evidence: docs/WORKFLOWS.md
tokens: 0
---

## What
No .bps has been released.

## Proposed change
After the first tries: `make release`, smoke-test the release ROM, make the patch, attach it to a GitHub release.

## Log
- Dec 27: the owner's word to start. Release ROM built from clean at 0c49bec5f0 (SHA-1 07cba2f0); smoke test on it 54/54, 1 skipped as expected; patch 21 MB (the script now copies from the base), rebuilt the ROM in the script's check and in Flips. Creating the GitHub release from a cloud session is refused (403): the owner chooses how the patch goes public.
