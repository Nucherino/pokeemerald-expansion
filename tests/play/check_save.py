"""Is a save file whole? python3 tests/play/check_save.py GAME.sav ...
Reads the save as the game does (app/src/save.c: GetSaveValidStatus, TryLoadSaveSector): each of the two save slots
needs its 14 sectors with a right signature and checksum, or the title screen says "The save file is corrupted".
check_harness.py and story_check.py call `damage` too."""
import struct
import sys
from pathlib import Path

SECTOR, DATA, SLOT = 0x1000, 3968, 14  # SECTOR_SIZE, SECTOR_DATA_SIZE, NUM_SECTORS_PER_SLOT (app/include/save.h)
SIGNATURE = 0x8012025
HALL_OF_FAME = (28, 29)


def damage(save: bytes) -> list[str]:
    """What is wrong with a save file, a line per fault. A slot nothing was ever saved to is no fault."""
    if len(save) < 32 * SECTOR:
        return [f"{len(save)} bytes, less than the 128 KB of the flash chip"]
    faults, slots = [], ({}, {})
    for number in range(HALL_OF_FAME[1] + 1):
        sector = save[number * SECTOR:(number + 1) * SECTOR]
        part, checksum, signature, counter = struct.unpack_from("<HHII", sector, SECTOR - 12)
        if sector == b"\xff" * SECTOR:
            continue
        # The game sums only the bytes in use; the rest of a sector's data is zero, so the whole sums to the same.
        total = sum(struct.unpack_from(f"<{DATA // 4}I", sector)) & 0xFFFFFFFF
        total = ((total >> 16) + total) & 0xFFFF
        if number in HALL_OF_FAME:
            if signature != SIGNATURE or part != total:  # these two keep their checksum in the id's place
                faults.append(f"sector {number} (Hall of Fame): wrong checksum or signature")
        elif signature != SIGNATURE or checksum != total:
            faults.append(f"sector {number} (slot {number // SLOT + 1}, part {part}, save {counter}): wrong checksum or signature")
        else:
            slots[number // SLOT][part] = counter
    for number, parts in enumerate(slots, 1):
        if parts and (set(parts) != set(range(SLOT)) or len(set(parts.values())) > 1):
            faults.append(f"slot {number}: not one whole save (part: save number) {parts}")
    if not any(slots):
        faults.append("no save in either slot")
    return faults


if __name__ == "__main__":
    bad = 0
    for path in sys.argv[1:]:
        faults = damage(Path(path).read_bytes())
        bad += bool(faults)
        print(f"{path}: {'; '.join(faults) or 'ok'}")
    sys.exit(1 if bad or not sys.argv[1:] else 0)
