"""Self-check of agents/mcp/convert_saves.py: uv run tests/play/check_convert_saves.py [OLD_BUILD OLD.sav]
A made-up game whose save is a few bytes long: what the converter carries, what it refuses, and that --check finds a
value in the wrong place. It needs no ROM and no emulator. With an older build (its .elf with the include/ folder
beside it, or the file --layout printed) and a saved game of it, that one is converted for this checkout's build
too, and some of its values are read at the places the game's own headers give. Run it after changing convert_saves.py."""
# /// script
# dependencies = []
# ///
import contextlib
import io
import json
import os
import random
import struct
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "agents/mcp"))
import convert_saves as tool
from check_save import damage

U8, U16, U32 = ["value", 1], ["value", 2], ["value", 4]
SECTOR = {"SECTOR_DATA_SIZE": 64, "SAVE_BLOCK_3_CHUNK_SIZE": 4, "SECTOR_SIZE": 80, "SECTOR_SIGNATURE": 0x8012025, "NUM_SECTORS_PER_SLOT": 4,
          "NUM_SAVE_SLOTS": 2, "SECTORS_COUNT": 10, "SECTOR_ID_SAVEBLOCK2": 0, "SECTOR_ID_SAVEBLOCK1_START": 1, "SECTOR_ID_SAVEBLOCK1_END": 2,
          "SECTOR_ID_PKMN_STORAGE_START": 3, "SECTOR_ID_PKMN_STORAGE_END": 3}
PERSON = ["struct", 4, [["flagId", 0, 0, U16], ["x", 16, 0, U16]]]
CARD = ["struct", 4, [["shiny", 0, 1, U32], ["level", 1, 7, U32], ["kind", 8, 24, U32]]]


def layout(system: int, flag_bytes: int, variables: int, card: int, size: int) -> dict:
    """A made-up build, its places written out by hand: trainers' flags from 8 to `system`, then eight system flags."""
    block1 = [["pos", 0, 0, ["array", 2, U16]], ["objectEventTemplates", 32, 0, ["array", 2, PERSON]], ["flags", 96, 0, ["array", flag_bytes, U8]],
              ["vars", 8 * variables, 0, ["array", 4, U16]], ["card", 8 * card, 0, CARD], ["ramScript", 8 * (card + 4), 0, ["struct", 4, [["magic", 0, 0, U32]]]],
              ["items", 8 * (card + 8), 0, ["array", 10, U32]]]
    return {"sector": SECTOR, "flags": {"TRAINER_FLAGS_START": 8, "SYSTEM_FLAGS": system, "FLAGS_COUNT": system + 8},
            "names": {"FLAG_HIDE": 3, "TRAINER_ANN": 2, "FLAG_BADGE": system + 1, "FLAG_SPECIAL": 0x4000, "VAR_STORY": 0x4001},
            "blocks": {"SaveBlock1": ["struct", size, block1], "SaveBlock2": ["struct", 8, [["name", 0, 0, ["array", 8, U8]]]],
                       "SaveBlock3": ["struct", 4, [["seed", 0, 0, U32]]], "PokemonStorage": ["struct", 12, [["box", 0, 0, ["array", 3, U32]]]]}}


OLD = layout(system=16, flag_bytes=3, variables=16, card=24, size=72)  # both cross from one sector's 64 bytes to the next
NEW = layout(system=40, flag_bytes=6, variables=18, card=28, size=76)


def sectors(slot_blocks: list[bytes], counter: int, turn: int) -> bytes:
    """One slot, its four parts beginning at sector `turn`, written here without the converter's help."""
    result = [b""] * 4
    for part, data in enumerate(slot_blocks):
        total = sum(struct.unpack(f"<{len(data) // 4}I", data)) % 2 ** 32
        footer = struct.pack("<HHII", part, ((total >> 16) + total) % 2 ** 16, 0x8012025, counter)
        result[(part + turn) % 4] = data.ljust(64, b"\0") + bytes([part, 0, 0, 7]) + footer
    return b"".join(result)


def block1(new: bool, flags: set[int], person: int, seed: int, script: int = 0) -> bytes:
    dice = random.Random(seed)
    bits = sum(1 << flag for flag in flags).to_bytes(6 if new else 3, "little")
    return (struct.pack("<2H", 11, 12) + struct.pack("<4H", person, 5, 3, 6) + bits + (b"" if new else b"\0")
            + struct.pack("<4H", 901, 902, 903, 904) + (b"\0\0" if new else b"") + struct.pack("<2I", 1 | 42 << 1 | 77 << 8, script)
            + struct.pack("<10I", *(dice.getrandbits(32) for _ in range(10))))


def saved(new: bool, script: int = 0) -> bytes:
    """A saved game: trainers 0 and 7 beaten, the first, second and last system flags on, a person behind system flag 1."""
    shift = 24 if new else 0
    slots = b""
    for seed, counter, turn in ((1, 8, 0), (2, 7, 3)):
        block = block1(new, {3, 8, 15, 16 + shift, 17 + shift, 23 + shift}, 17 + shift, seed, script)
        slots += sectors([b"RED\xff\0\0\0\0", block[:64], block[64:], struct.pack("<3I", 1, 2, seed)], counter, turn)
    return slots + bytes(range(160)) + b"the clock's 16 b"


def refusal(action, *args) -> str:
    try:
        action(*args)
    except tool.Refused as why:
        return str(why)
    raise AssertionError(f"{action.__name__} refused nothing")


def run(*args) -> tuple[int, str]:
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
        code = tool.main([str(arg) for arg in args])
    return code, out.getvalue()


def check_made_up() -> None:
    old, new = saved(False), saved(True)
    converted = tool.convert(old, OLD, NEW)
    assert converted == new, "not the bytes the newer game would have written"
    assert tool.convert(old, OLD, OLD) == old
    empty = b"\xff" * 320 + old[320:]  # a slot nothing was saved to stays as it is
    assert tool.convert(empty, OLD, NEW) == b"\xff" * 320 + new[320:]
    found, compared = tool.differences(old, new, OLD, NEW)
    assert not found and "24 flags (6 set)" in compared, (found, compared)

    # Every value and every flag of the newer file is looked at: a bit turned anywhere in them is found and named.
    def resigned(change) -> bytes:
        file = bytearray(new)
        change(file)
        for i in range(8):
            size = tool.part_sizes(NEW)[struct.unpack_from("<H", file, i * 80 + 68)[0]]
            struct.pack_into("<H", file, i * 80 + 70, tool.checksum(bytes(file[i * 80:i * 80 + size])))
        return bytes(file)

    for byte in range(76):
        for bit in range(8):
            at = 80 * (1 + byte // 64) + byte % 64  # slot 1 begins with part 0
            found, _ = tool.differences(old, resigned(lambda file: file.__setitem__(at, file[at] ^ 1 << bit)), OLD, NEW)
            assert len(found) == (0 if byte in (26, 27) else 1), (byte, bit, found)  # 26 and 27 belong to no member
    found, _ = tool.differences(old, resigned(lambda file: file.__setitem__(80 + 12 + 5, 0)), OLD, NEW)
    assert len(found) == 3 and "flag 17 -> 41 FLAG_BADGE: 1 and 0" in found[1], found
    for at, word in ((0, "SaveBlock2.name[0]"), (240, "PokemonStorage.box[0]"), (64, "SaveBlock3.seed"), (76, "order"), (700, "Hall of Fame")):
        slot = resigned(lambda file: [file.__setitem__(at + 80 * i, file[at + 80 * i] ^ 1) for i in range(4 if at == 76 else 1)])
        found, _ = tool.differences(old, slot, OLD, NEW)
        assert len(found) == 1 and word in found[0], (word, found)

    # What is refused.
    assert "already of the newer build's layout" in refusal(tool.convert, new, OLD, NEW)
    assert "cut short" in refusal(tool.convert, old[:500], OLD, NEW)
    broken = bytearray(old); broken[85] ^= 1
    assert "sector 1 (slot 1, part 1): wrong checksum" in refusal(tool.convert, bytes(broken), OLD, NEW)
    unsigned = bytearray(old); unsigned[80 + 72] ^= 1
    assert "wrong signature" in refusal(tool.convert, bytes(unsigned), OLD, NEW)
    mixed = bytearray(old); mixed[80 + 76] ^= 1
    assert "not one whole save" in refusal(tool.convert, bytes(mixed), OLD, NEW)
    assert "no saved game" in refusal(tool.convert, b"\xff" * 800, OLD, NEW)
    assert "Mystery Event" in refusal(tool.convert, saved(False, script=51), OLD, NEW)
    assert "trainer limit" in refusal(tool.convert, new, NEW, OLD)  # lowered
    for change, word in ((lambda b: b["names"].update(VAR_STORY=0x4002), "VAR_STORY"), (lambda b: b["names"].update(FLAG_BADGE=42), "FLAG_BADGE"),
                         (lambda b: b["names"].update(TRAINER_ANN=3), "TRAINER_ANN"), (lambda b: b["sector"].update(SECTORS_COUNT=12), "sectors"),
                         (lambda b: b["flags"].update(FLAGS_COUNT=56), "flags differ"), (lambda b: b["blocks"]["SaveBlock1"][2].pop(), "SaveBlock1"),
                         (lambda b: b["blocks"]["SaveBlock1"][2][3].__setitem__(3, ["array", 3, U16]), "SaveBlock1.vars"),
                         (lambda b: b["blocks"]["SaveBlock3"].__setitem__(1, 8), "SaveBlock3")):
        other = json.loads(json.dumps(NEW))
        change(other)
        assert word in refusal(tool.convert, old, OLD, other), word

    # As a command: writes into its folder only, over nothing, and nothing for a refused file.
    with tempfile.TemporaryDirectory() as name:
        folder = Path(name)
        (folder / "old.json").write_text(json.dumps(OLD)); (folder / "new.json").write_text(json.dumps(NEW))
        (folder / "game.sav").write_bytes(old); (folder / "broken.sav").write_bytes(broken)
        builds = folder / "old.json", folder / "new.json"
        code, out = run(*builds, folder / "out", folder / "game.sav", folder / "broken.sav")
        assert code == 1 and "nothing differs but the layout" in out and "broken.sav: refused" in out, out
        assert [p.name for p in (folder / "out").iterdir()] == ["game.sav"] and (folder / "out/game.sav").read_bytes() == new
        code, out = run(*builds, folder, folder / "game.sav")
        assert code == 1 and "nothing is written over" in out and (folder / "game.sav").read_bytes() == old, out
        (folder / "links").mkdir()
        (folder / "links/game.sav").symlink_to(folder / "elsewhere.sav")  # a link that leads nowhere is a name in use too
        code, out = run(*builds, folder / "links", folder / "game.sav")
        assert code == 1 and "nothing is written over" in out and not (folder / "elsewhere.sav").exists(), out
        assert run(*builds, "--check", folder / "game.sav", folder / "out/game.sav")[0] == 0
        (folder / "wrong.sav").write_bytes(resigned(lambda file: file.__setitem__(80 + 20, 0)))
        code, out = run(*builds, "--check", folder / "game.sav", folder / "wrong.sav")
        assert code == 1 and "SaveBlock1.vars[1]: 902 and 768" in out, out


def check_real(old_build: Path, old_save: Path) -> None:
    """One saved game of the older build, for the build of this checkout."""
    old, new = tool.read_layout(old_build), tool.read_layout(REPO / "app/pokeemerald.elf")
    before = old_save.read_bytes()
    after = tool.convert(before, old, new)
    found, compared = tool.differences(before, after, old, new)
    assert not found and not damage(after), (found[:5], damage(after))
    for a, b in zip(tool.read_save(before, old), tool.read_save(after, new)):
        if a is None:
            continue
        for member in ("vars", "gameStats", "berryTrees", "dexCaught", "waldaPhrase"):  # all behind the flags, whole
            one, two = ({m[0]: (m[1] // 8, tool.size_of(m[3])) for m in layout["blocks"]["SaveBlock1"][2]}[member] for layout in (old, new))
            assert a["blocks"]["SaveBlock1"][one[0]:sum(one)] == b["blocks"]["SaveBlock1"][two[0]:sum(two)], member
    if old["flags"] != new["flags"]:
        assert "already of the newer" in refusal(tool.convert, after, old, new)
    print(f"ok: {old_save.name}, {compared}")


if __name__ == "__main__":
    check_made_up()
    print("ok: a made-up game: carried byte for byte, every bit compared, sixteen kinds of files and builds refused")
    build = REPO / "app/pokeemerald.elf"
    if len(sys.argv) == 3 and build.exists():
        check_real(Path(sys.argv[1]), Path(sys.argv[2]))
    else:
        print("not run: a real saved game (it needs this checkout built, and an older build with a saved game of it: see the head)")
