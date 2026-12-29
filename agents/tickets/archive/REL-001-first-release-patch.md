---
id: REL-001
team: release
owner_team: qa
title: First release patch
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 1
found_by: the orchestrator
evidence: docs/WORKFLOWS.md
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 0
---

## What
No .bps has been released.

## Proposed change
After the first tries: `make release`, smoke-test the release ROM, make the patch, attach it to a GitHub release.

## Log
- Dec 27: the owner's word to start. Release ROM built from clean at 0c49bec5f0 (SHA-1 07cba2f0); smoke test on it 54/54, 1 skipped as expected; patch 21 MB (the script now copies from the base), rebuilt the ROM in the script's check and in Flips. Creating the GitHub release from a cloud session is refused (403): the owner chooses how the patch goes public.

## Drafts that wait for the patch to be public

`README.md`, in place of its "Play it" section:

````markdown
## Play it

The game is playable from the first step to the Hall of Fame and beyond.

1. Download the patch, `Pokemon-Emerald-Monotype-v1.0.bps`, from the
   [latest release](https://github.com/nucherino/pokeemerald-expansion/releases/latest).
2. Apply it to your own copy of Pokémon Emerald (USA, Europe) with [Flips](https://github.com/Alcaro/Flips/releases)
   or an online BPS patcher. The patcher checks that your ROM is the right one (CRC32 `1F1C08FB`).
3. Play the patched ROM in a Game Boy Advance emulator. It is tested in mGBA.

This repository holds no ROM. To build the game yourself instead:

1. Set up the tools as [`docs/expansion/INSTALL.md`](docs/expansion/INSTALL.md) describes.
2. `make -j$(nproc)` builds `app/pokeemerald.gba`.
````

The release's notes on GitHub (title "Pokémon Emerald Monotype 1.0", tag `v1.0` on `master`):

````markdown
The first release. Pick one of the 18 types at the start and play Hoenn with it, from the first step to the Hall of Fame and beyond. What is different from Emerald is in the [README](https://github.com/nucherino/pokeemerald-expansion#readme).

## How to play

1. Download `Pokemon-Emerald-Monotype-v1.0.bps` below.
2. Apply it to your own copy of Pokémon Emerald (USA, Europe) with [Flips](https://github.com/Alcaro/Flips/releases) or an online BPS patcher.
3. Play the patched ROM in a Game Boy Advance emulator, and start a new game. It is tested in mGBA.

## Checksums

- Your Emerald ROM, before patching: CRC32 `1F1C08FB`, SHA-1 `f3ae088181bf583e55daf962a92bb46f4f1d07b7`. The patcher refuses any other.
- The patched ROM: SHA-1 `07cba2f0cf642ec824863182f5291b6e7d0490e2`.

No ROM is offered here. Pokémon is a trademark of Nintendo, Creatures and GAME FREAK; this is a fan project, not for sale, and not endorsed by them.
````

- Dec 27: public. The owner made the release `monotype/1.0.0` with the patch; the downloaded file is the checked one (SHA-1 ce48ad34). README's "Play it" and the showcase's lines are in.
