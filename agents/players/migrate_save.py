"""Migrate a save file after a bag pocket grows: insert empty bag slots into SaveBlock1.

Usage: python3 agents/players/migrate_save.py SAVE --old-sb1-size SIZE --at OFFSET --slots N [--key-offset 172]

OFFSET is the byte offset in SaveBlock1 where the new slots go (the end of the old pocket),
N the number of 4-byte slots added. Empty slots hold item 0 and quantity 0 XOR the bag
encryption key (SaveBlock2's encryptionKey at --key-offset), like the game's own empty slots.
Both save slots are migrated; sector checksums are recomputed.

P3 (TM pocket 64 -> 108): --old-sb1-size 15568 --at 1936 --slots 44 (bag at 1376, TMsHMs at +304).
"""
import argparse
import struct

DATA, SECTOR, SB1_SECTORS = 3968, 0x1000, range(1, 5)
FOOTER = DATA + 116  # id u16, checksum u16, signature u32, counter u32
SIGNATURE = 0x08012025


def checksum(data):
    total = sum(struct.unpack(f"<{len(data) // 4}I", data[: len(data) // 4 * 4])) & 0xFFFFFFFF
    return ((total >> 16) + total) & 0xFFFF


def migrate_slot(save, slot, at, slots, key_offset, old_size):
    base = slot * 14 * SECTOR
    sectors = {}
    for i in range(14):
        off = base + i * SECTOR
        sid, _, sig, _ = struct.unpack_from("<HHII", save, off + FOOTER)
        if sig == SIGNATURE:
            sectors[sid] = off
    if set(range(14)) - set(sectors):
        return False
    key = struct.unpack_from("<I", save, sectors[0] + key_offset)[0]
    sb1 = b"".join(bytes(save[sectors[s]:sectors[s] + DATA]) for s in SB1_SECTORS)[:old_size]
    sb1 = sb1[:at] + struct.pack("<HH", 0, key & 0xFFFF) * slots + sb1[at:]
    assert len(sb1) <= DATA * len(SB1_SECTORS), "SaveBlock1 no longer fits its sectors"
    for n, s in enumerate(SB1_SECTORS):
        chunk = sb1[n * DATA:(n + 1) * DATA]  # the last sector's checksum covers only the struct's bytes
        off = sectors[s]
        save[off:off + DATA] = chunk.ljust(DATA, b"\0")
        struct.pack_into("<H", save, off + FOOTER + 2, checksum(chunk))
    return True


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("save")
    p.add_argument("--at", type=int, required=True)
    p.add_argument("--slots", type=int, required=True)
    p.add_argument("--key-offset", type=int, default=172)
    p.add_argument("--old-sb1-size", type=int, required=True, help="sizeof(struct SaveBlock1) before the change")
    a = p.parse_args()
    save = bytearray(open(a.save, "rb").read())
    done = 0
    for slot in (0, 1):
        done += migrate_slot(save, slot, a.at, a.slots, a.key_offset, a.old_sb1_size)
    assert done, "no valid save slot found"
    open(a.save, "wb").write(save)
    print(f"migrated {done} save slot(s)")


if __name__ == "__main__":
    main()
