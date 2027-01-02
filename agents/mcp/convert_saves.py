"""Saved games of an older build for a newer one: python3 agents/mcp/convert_saves.py OLD.elf NEW.elf OUT GAME.sav ...

Raising the trainer limit (MAX_TRAINERS_COUNT) moves every flag after the trainers' and everything the game saves after
the flags, so the newer game misreads an older save. This writes each GAME.sav into the folder OUT as the newer game
would have saved it, and prints what it compared. It never writes over a file.

  OLD.elf NEW.elf --check OLD.sav NEW.sav   compares two saved games value by value, each through its own layout, and
                                            prints what differs; ends with 1 when something does
  --layout GAME.elf                         prints a build's layout as JSON. OLD.elf and NEW.elf may be such files:
                                            keep the old build's before it is built over

Where the layouts come from. A build holds no list of the save's members, so the project's compiler is asked: it
compiles the save's structs and the flags' numbers from the headers beside the .elf (its folder's include/), and the
debug information it writes names every member with its place. These headers must be the ones the .elf was built from:
that is for you to see to, and only partly checked. The .elf confirms the size of each sector's part (sSaveSlotLayout),
the Badges' flag numbers (gBadgeFlags) and eight places (gMonotypeHarnessInfo: SaveBlock1's money, bag, flags, vars and
dexCaught, SaveBlock2's encryptionKey and playTimeHours, PokemonStorage's boxes); where one differs, the build is refused.
Headers changed after the build in another way, such as two members of one size swapped, are not noticed. Needs
arm-none-eabi-gcc and readelf, as `make` does; no emulator, no ROM.

What is carried. Only a raised trainer limit: where another member is gone, new or of another size, or a flag, a
variable or a trainer has another number for another reason, it stops and names it. A number of a flag that is saved as
a value (the people of the current map: objectEventTemplates) is moved with the flag. The Hall of Fame, Trainer Hill and
the recorded battle have sectors of their own, which do not change. Bytes between two members are not compared: no member
holds them and the game reads none.
"""
import functools
import json
import os
import re
import shutil
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

BLOCKS = {"SaveBlock2": ("SECTOR_ID_SAVEBLOCK2", "SECTOR_ID_SAVEBLOCK2"),  # struct: its first and last sector
          "SaveBlock1": ("SECTOR_ID_SAVEBLOCK1_START", "SECTOR_ID_SAVEBLOCK1_END"),
          "PokemonStorage": ("SECTOR_ID_PKMN_STORAGE_START", "SECTOR_ID_PKMN_STORAGE_END")}
SECTOR = ["SECTOR_DATA_SIZE", "SAVE_BLOCK_3_CHUNK_SIZE", "SECTOR_SIZE", "SECTOR_SIGNATURE", "NUM_SECTORS_PER_SLOT", "NUM_SAVE_SLOTS",
          "SECTORS_COUNT", *dict.fromkeys(name for pair in BLOCKS.values() for name in pair)]  # app/include/save.h
FLAGS = ["TRAINER_FLAGS_START", "SYSTEM_FLAGS", "FLAGS_COUNT"]  # app/include/constants/flags.h
HARNESS_INFO = {0: "SaveBlock1.vars", 1: "SaveBlock1.flags", 6: "SaveBlock1.dexCaught", 7: "PokemonStorage.boxes", 9: "SaveBlock1.money",
                10: "SaveBlock1.bag", 16: "SaveBlock2.encryptionKey", 17: "SaveBlock2.playTimeHours"}  # gMonotypeHarnessInfo (app/src/monotype/monotype.c)
FLAG_ARRAY = "SaveBlock1.flags"
FLAG_NUMBER = re.compile(r"SaveBlock1\.objectEventTemplates\[\d+\]\.flagId")  # saved values that are a flag's number
RAM_SCRIPT = "SaveBlock1.ramScript."  # a Mystery Event's script: flag numbers in it would not be found
CLOCK = 16  # bytes mGBA adds after the flash chip: the cartridge's clock
# What decides a struct's layout among the Makefile's flags (CPPFLAGS, CFLAGS).
CFLAGS = "-iquote include -DMODERN=1 -DTESTING=0 -DEMERALD -std=gnu17 -mthumb -mthumb-interwork -mabi=apcs-gnu -mtune=arm7tdmi -march=armv4t".split()


class Refused(Exception):
    """Why a file or a layout is not taken."""


# --- A build's layout. A type is ["value", bytes], ["array", count, type] or ["struct", bytes, [[name, bit, bits, type], ...]].

def tool(name: str, *args, cwd=None) -> str:
    command = f"arm-none-eabi-{name}"
    if os.environ.get("DEVKITARM"):  # as the Makefile looks for it
        command = shutil.which(command, path=Path(os.environ["DEVKITARM"]) / "bin") or command
    try:
        done = subprocess.run([command, *map(str, args)], cwd=cwd, capture_output=True, text=True)
    except FileNotFoundError:
        raise Refused(f"{command} is not installed; it comes with what `make` needs") from None
    if done.returncode:
        raise Refused(f"{command} failed: {done.stderr.strip()[:600]}")
    return done.stdout


def debug_entries(text: str) -> tuple[dict, dict]:
    """readelf --debug-dump=info: each entry's tag and attributes by its offset, and each one's children."""
    entries, children, parents = {}, {}, []
    for line in text.splitlines():
        if head := re.match(r" <(\w+)><(\w+)>: Abbrev Number: \d+ \((\w+)\)", line):
            depth, at = int(head[1], 16), int(head[2], 16)
            entry = entries[at] = {"tag": head[3]}
            children[at] = []
            del parents[depth:]
            if parents:
                children[parents[-1]].append(at)
            parents.append(at)
        elif attribute := re.match(r"\s+<\w+>\s+DW_AT_(\w+)\s*: (.*)", line):
            entry[attribute[1]] = re.sub(r"^\((?:indirect|alt)[^)]*\): ", "", attribute[2]).strip()
    return entries, children


def number(text: str) -> int:
    return int(text.split()[0], 0)


def describe(entries: dict, children: dict, at: int) -> list:
    """The type at this offset of the debug information, as described above."""
    entry = entries[at]
    tag = entry["tag"].removeprefix("DW_TAG_")
    if tag in ("typedef", "const_type", "volatile_type"):
        return describe(entries, children, int(entry["type"].strip("<>"), 16))
    if tag in ("base_type", "enumeration_type", "pointer_type"):
        return ["value", number(entry["byte_size"])]
    if tag == "array_type":
        kind = describe(entries, children, int(entry["type"].strip("<>"), 16))
        for child in reversed(children[at]):
            size = entries[child]
            kind = ["array", number(size["count"]) if "count" in size else number(size["upper_bound"]) + 1, kind]
        return kind
    if tag not in ("structure_type", "union_type"):
        raise Refused(f"a {tag} in the save: convert_saves.py does not know it")
    members = []
    for i, child in enumerate(children[at]):
        member = entries[child]
        if member["tag"] == "DW_TAG_member":
            bit = number(member["data_bit_offset"]) if "data_bit_offset" in member else 8 * number(member.get("data_member_location", "0"))
            members.append([member.get("name", f"({i})"), bit, number(member.get("bit_size", "0")),
                            describe(entries, children, int(member["type"].strip("<>"), 16))])
    return ["struct", number(entry["byte_size"]), members]


def rom_table(elf: bytes, name: str) -> bytes:
    """The bytes of a table the game was built with, by its name in the .elf."""
    at, size, count = struct.unpack_from("<I", elf, 32)[0], *struct.unpack_from("<HH", elf, 46)
    sections = [struct.unpack_from("<10I", elf, at + i * size) for i in range(count)]
    for section in sections:
        if section[1] != 2:  # SHT_SYMTAB
            continue
        names = sections[section[6]][4]
        wanted = name.encode() + b"\0"
        for entry in range(section[4], section[4] + section[5], 16):
            text, address, length, _, _, home = struct.unpack_from("<IIIBBH", elf, entry)
            if length and elf.startswith(wanted, names + text):
                start = sections[home][4] + address - sections[home][3]
                return elf[start:start + length]
    raise Refused(f"no {name} in the .elf: is it this project's?")


def read_layout(path: Path) -> dict:
    """The layout of a build (its .elf, the headers beside it), or one printed by --layout."""
    if path.suffix == ".json":
        return json.loads(path.read_text())
    if not path.is_file() or not (path.parent / "include/global.h").is_file():
        raise Refused(f"{path}: needs the built .elf with its include/ folder beside it (app/pokeemerald.elf after `make`)")
    include = "".join(f'#include "{name}.h"\n' for name in ("global", "load_save", "constants/flags", "constants/vars", "constants/opponents"))
    with tempfile.TemporaryDirectory() as folder:
        source, built = Path(folder) / "layout.c", Path(folder) / "layout.o"
        source.write_text('#include "constants/flags.h"\n#include "constants/vars.h"\n#include "constants/opponents.h"\n')
        macros = tool("gcc", *CFLAGS, "-E", "-dM", source, cwd=path.parent)
        names = sorted(set(re.findall(r"^#define ((?:FLAG|VAR|TRAINER)_\w+) ", macros, re.M)))
        numbers = ",\n".join(f"LAYOUT_{name} = {name}" for name in dict.fromkeys(SECTOR + FLAGS + names))
        source.write_text(include + "".join(f"struct {name} layout{name};\n" for name in (*BLOCKS, "SaveBlock3")) + f"enum {{\n{numbers}\n}} layoutNumbers;\n")
        tool("gcc", *CFLAGS, "-g", "-gdwarf-5", "-c", source, "-o", built, cwd=path.parent)
        entries, children = debug_entries(tool("readelf", "--debug-dump=info", built))
    layout = {"blocks": {}}
    for entry in entries.values():
        if entry["tag"] == "DW_TAG_variable" and entry.get("name", "").startswith("layoutSave") or entry.get("name") == "layoutPokemonStorage":
            layout["blocks"][entry["name"].removeprefix("layout")] = describe(entries, children, int(entry["type"].strip("<>"), 16))
    numbers = {entry["name"].removeprefix("LAYOUT_"): number(entry["const_value"]) for entry in entries.values()
               if entry["tag"] == "DW_TAG_enumerator" and entry["name"].startswith("LAYOUT_")}
    layout["sector"] = {name: numbers[name] for name in SECTOR}
    layout["flags"] = {name: numbers[name] for name in FLAGS}
    layout["names"] = {name: numbers[name] for name in names if name != "TRAINER_FLAGS_END"}

    elf = path.read_bytes()
    parts = [part for _, part in struct.iter_unpack("<HH", rom_table(elf, "sSaveSlotLayout"))]
    badges = [flag for flag, in struct.iter_unpack("<H", rom_table(elf, "gBadgeFlags"))]
    table = struct.iter_unpack("<H", rom_table(elf, "gMonotypeHarnessInfo"))
    places = {member: place for i, (place,) in enumerate(table) if (member := HARNESS_INFO.get(i))}
    built = {"save parts": parts, "Badge flags": badges, "places": places}
    headers = {"save parts": part_sizes(layout), "Badge flags": [layout["names"][f"FLAG_BADGE0{i}_GET"] for i in range(1, 9)],
               "places": {f"{block}.{m[0]}": m[1] // 8 for block, kind in layout["blocks"].items() for m in kind[2] if f"{block}.{m[0]}" in places}}
    if built != headers:
        raise Refused(f"{path} was not built from the headers beside it: build it again, or take the headers it was built from. "
                      + "; ".join(f"{what}: built {built[what]}, headers {headers[what]}" for what in built if built[what] != headers[what]))
    return layout


def part_sizes(layout: dict) -> list[int]:
    """Bytes in use in each sector of a slot, by the sector's id (SAVEBLOCK_CHUNK in app/src/save.c)."""
    s, sizes = layout["sector"], []
    for name, (first, last) in sorted(BLOCKS.items(), key=lambda block: layout["sector"][block[1][0]]):
        size = layout["blocks"][name][1]
        sizes += [max(0, min(size - i * s["SECTOR_DATA_SIZE"], s["SECTOR_DATA_SIZE"])) for i in range(s[last] - s[first] + 1)]
    return sizes


# --- The two layouts together

def moved_flag(old: dict, new: dict, flag: int) -> int:
    """A flag's number in the newer build. Numbers past the saved flags (the special ones) do not move."""
    first, end = old["flags"]["SYSTEM_FLAGS"], old["flags"]["FLAGS_COUNT"]
    return flag + new["flags"]["SYSTEM_FLAGS"] - first if first <= flag < end else flag


def compare_layouts(old: dict, new: dict) -> None:
    """Stops unless the newer build differs by a raised trainer limit alone."""
    if old["sector"] != new["sector"]:
        raise Refused("the two builds split a save over its sectors differently")
    if old["blocks"]["SaveBlock3"] != new["blocks"]["SaveBlock3"]:  # it lies in pieces at the sectors' ends
        raise Refused("SaveBlock3 is not the same in the two builds: only a raised trainer limit is carried")
    a, b = old["flags"], new["flags"]
    if (a["TRAINER_FLAGS_START"] != b["TRAINER_FLAGS_START"] or b["SYSTEM_FLAGS"] < a["SYSTEM_FLAGS"]
            or b["FLAGS_COUNT"] - b["SYSTEM_FLAGS"] != a["FLAGS_COUNT"] - a["SYSTEM_FLAGS"]):
        raise Refused(f"the flags differ by more than a raised trainer limit: {a} and {b}")
    wrong = [f"{name} {value} and {new['names'][name]}" for name, value in old["names"].items()
             if name in new["names"] and new["names"][name] != (moved_flag(old, new, value) if name.startswith("FLAG_") else value)]
    if wrong:
        raise Refused(f"the same name has another number in the newer build: {', '.join(wrong[:8])} ({len(wrong)} in all)")


def carry(before: list, after: list, data: bytes, path: str, flags) -> bytearray:
    """One member's bytes, from the older build's type to the newer one's."""
    if path == FLAG_ARRAY:
        return flags(data, after[1])
    if before == after:
        return bytearray(data)
    if before[0] != "struct" or after[0] != "struct" or [m[0] for m in before[2]] != [m[0] for m in after[2]]:
        raise Refused(f"{path} is not the same in the two builds: only a raised trainer limit is carried")
    result = bytearray(after[1])
    for (name, bit, bits, kind), (_, new_bit, new_bits, new_kind) in zip(before[2], after[2]):
        if bits or new_bits or bit % 8:
            raise Refused(f"{path}.{name} is not the same in the two builds: only a raised trainer limit is carried")
        moved = carry(kind, new_kind, data[bit // 8:bit // 8 + size_of(kind)], f"{path}.{name}", flags)
        result[new_bit // 8:new_bit // 8 + len(moved)] = moved
    return result


def size_of(kind: list) -> int:
    return kind[1] * size_of(kind[2]) if kind[0] == "array" else kind[1]


def values(kind: list, path: str, bit: int = 0, bits: int = 0):
    """Every single value of a type: its name, its first bit and its length in bits."""
    if kind[0] == "value":
        yield path, bit, bits or 8 * kind[1]
    elif kind[0] == "array":
        for i in range(kind[1]):
            yield from values(kind[2], f"{path}[{i}]", bit + 8 * i * size_of(kind[2]))
    else:
        for name, at, width, member in kind[2]:
            yield from values(member, f"{path}.{name}", bit + at, width)


def value_at(data: bytes, bit: int, bits: int) -> int:
    return int.from_bytes(data[bit // 8:(bit + bits + 7) // 8], "little") >> bit % 8 & (1 << bits) - 1


# --- A saved game

def checksum(data: bytes) -> int:
    total = sum(word for word, in struct.iter_unpack("<I", data[:len(data) // 4 * 4])) & 0xFFFFFFFF
    return ((total >> 16) + total) & 0xFFFF


def read_save(save: bytes, layout: dict) -> list:
    """Both slots as the game reads them (app/src/save.c): for each its blocks by name, SaveBlock3's pieces and each
    sector's (id, counter) in the file's order; None for a slot never saved to. Refuses what the game would not load."""
    s, sizes = layout["sector"], part_sizes(layout)
    chip, per_slot = s["SECTORS_COUNT"] * s["SECTOR_SIZE"], s["NUM_SECTORS_PER_SLOT"]
    if len(save) not in (chip, chip + CLOCK):
        raise Refused(f"{len(save)} bytes, not the {chip} of a saved game (or {chip + CLOCK} with mGBA's clock): cut short, or not a saved game")
    slots = []
    for slot in range(s["NUM_SAVE_SLOTS"]):
        parts, pieces, order, signed = {}, {}, [], 0
        for i in range(slot * per_slot, (slot + 1) * per_slot):
            sector = save[i * s["SECTOR_SIZE"]:(i + 1) * s["SECTOR_SIZE"]]
            part, total, signature, counter = struct.unpack_from("<HHII", sector, s["SECTOR_SIZE"] - 12)
            signed += signature == s["SECTOR_SIGNATURE"]
            order.append((part, counter))
            if signature != s["SECTOR_SIGNATURE"]:
                continue
            if part >= per_slot or total != checksum(sector[:sizes[part]]):
                raise Refused(f"sector {i} (slot {slot + 1}, part {part}): wrong checksum")
            if any(sector[sizes[part]:s["SECTOR_DATA_SIZE"]]):
                raise Refused(f"sector {i} (slot {slot + 1}, part {part}): holds more than the {sizes[part]} bytes this build saves there")
            parts[part] = sector[:sizes[part]]
            pieces[part] = sector[s["SECTOR_DATA_SIZE"]:s["SECTOR_DATA_SIZE"] + s["SAVE_BLOCK_3_CHUNK_SIZE"]]
        if not signed:
            slots.append(None)
            continue
        if signed < per_slot:
            raise Refused(f"slot {slot + 1}: {per_slot - signed} of its {per_slot} sectors have a wrong signature")
        if len(parts) < per_slot or len({counter for _, counter in order}) > 1:
            raise Refused(f"slot {slot + 1}: not one whole save (part, save number): {order}")
        blocks = {name: b"".join(parts[part] for part in range(s[first], s[last] + 1)) for name, (first, last) in BLOCKS.items()}
        blocks["SaveBlock3"] = b"".join(pieces[part] for part in range(per_slot))
        slots.append({"blocks": blocks, "order": order})
    if not any(slots):
        raise Refused("no saved game in either slot")
    return slots


def read_old(save: bytes, old: dict, new: dict) -> list:
    """read_save, and a word more where the file is the newer build's already. The older sizes' checksums tell: they leave
    out the last bytes the newer build saves, which in this game are never all zero (waldaPhrase: its text ends in EOS)."""
    try:
        return read_save(save, old)
    except Refused as why:
        try:
            read_save(save, new)
        except Refused:
            raise why from None
        raise Refused(f"already of the newer build's layout ({why} by the older one's)") from None


def convert(save: bytes, old: dict, new: dict) -> bytes:
    """The saved game as the newer build would have written it: same slots, sector order, save numbers and clock."""
    compare_layouts(old, new)
    s, sizes, result = new["sector"], part_sizes(new), bytearray(save)

    def flags(data: bytes, size: int) -> bytearray:
        moved = bytearray(size)
        for flag in range(old["flags"]["FLAGS_COUNT"]):
            if data[flag // 8] >> flag % 8 & 1:
                to = moved_flag(old, new, flag)
                moved[to // 8] |= 1 << to % 8
        return moved

    for place, slot in enumerate(read_old(save, old, new)):
        if slot is None:
            continue
        blocks = {name: carry(old["blocks"][name], new["blocks"][name], slot["blocks"][name], name, flags) for name in BLOCKS}
        for path, bit, bits in values(new["blocks"]["SaveBlock1"], "SaveBlock1"):
            if path.startswith(RAM_SCRIPT) and value_at(blocks["SaveBlock1"], bit, bits):
                raise Refused(f"slot {place + 1} holds a Mystery Event's script ({path}): the flags it names would not be moved")
            if FLAG_NUMBER.fullmatch(path):
                flag = value_at(blocks["SaveBlock1"], bit, bits)
                blocks["SaveBlock1"][bit // 8:(bit + bits) // 8] = moved_flag(old, new, flag).to_bytes(bits // 8, "little")
        data = {s[first] + i: blocks[name][i * s["SECTOR_DATA_SIZE"]:(i + 1) * s["SECTOR_DATA_SIZE"]]
                for name, (first, last) in BLOCKS.items() for i in range(s[last] - s[first] + 1)}
        for i, (part, _) in enumerate(slot["order"], place * s["NUM_SECTORS_PER_SLOT"]):
            at = i * s["SECTOR_SIZE"]  # SaveBlock3's piece, the id, signature and save number stay
            result[at:at + s["SECTOR_DATA_SIZE"]] = data[part].ljust(s["SECTOR_DATA_SIZE"], b"\0")
            struct.pack_into("<H", result, at + s["SECTOR_SIZE"] - 10, checksum(data[part][:sizes[part]]))
    return bytes(result)


def differences(before: bytes, after: bytes, old: dict, new: dict) -> tuple[list[str], str]:
    """What differs between two saved games, each read by its own layout, and what was compared. It walks every value by
    its name and shares no step with `convert`, so it also finds what that one would leave out."""
    compare_layouts(old, new)
    found, compared, s = [], [], old["sector"]
    slots, new_slots = read_old(before, old, new), read_save(after, new)
    places = [{path: (name, bit, bits) for name, kind in layout["blocks"].items() for path, bit, bits in values(kind, name)
               if not path.startswith(FLAG_ARRAY + "[")} for layout in (old, new)]
    found += [f"{path}: only in the {'newer' if path in places[1] else 'older'} build" for path in sorted(places[0].keys() ^ places[1].keys())]
    names = {value: name for name, value in old["names"].items() if name.startswith("FLAG_")}
    flag_bits = [8 * next(m[1] // 8 for m in layout["blocks"]["SaveBlock1"][2] if m[0] == "flags") for layout in (old, new)]
    moved = {moved_flag(old, new, flag): flag for flag in range(old["flags"]["FLAGS_COUNT"])}
    for i, (a, b) in enumerate(zip(slots, new_slots), 1):
        if a is None or b is None:
            if a is not b:
                found.append(f"slot {i}: only one of the two files has a saved game there")
            continue
        if a["order"] != b["order"]:
            found.append(f"slot {i}: the sectors' order or save number: {a['order']} and {b['order']}")
        for path in places[0].keys() & places[1].keys():
            (name, bit, bits), (_, new_bit, new_bits) = places[0][path], places[1][path]
            one, two = value_at(a["blocks"][name], bit, bits), value_at(b["blocks"][name], new_bit, new_bits)
            if (moved_flag(old, new, one) if FLAG_NUMBER.fullmatch(path) else one) != two:
                found.append(f"slot {i}: {path}: {one} and {two}")
        was_set = 0
        for flag in range(new["flags"]["FLAGS_COUNT"]):
            source = moved.get(flag)
            one = value_at(a["blocks"]["SaveBlock1"], flag_bits[0] + source, 1) if source is not None else 0
            two = value_at(b["blocks"]["SaveBlock1"], flag_bits[1] + flag, 1)
            was_set += one
            if one != two:
                found.append(f"slot {i}: flag {source if source is not None else 'new'} -> {flag} {names.get(source, '')}: {one} and {two}")
        compared.append(f"slot {i}: {len(places[0])} values, {len(moved)} flags ({was_set} set)")
    slots_end = s["NUM_SAVE_SLOTS"] * s["NUM_SECTORS_PER_SLOT"] * s["SECTOR_SIZE"]
    if before[slots_end:] != after[slots_end:]:
        found.append("the sectors after the two slots (Hall of Fame, Trainer Hill, recorded battle) or the clock")
    return sorted(found), "; ".join(compared)


def report(name: str, before: bytes, after: bytes, old: dict, new: dict) -> bool:
    found, compared = differences(before, after, old, new)
    print(f"{name}: {compared}: " + (f"{len(found)} differ" if found else "nothing differs but the layout"))
    for line in found[:40]:
        print(f"  {line}")
    if len(found) > 40:
        print(f"  ... and {len(found) - 40} more")
    return not found


def main(args: list[str]) -> int:
    if len(args) == 2 and args[0] == "--layout":
        print(json.dumps(read_layout(Path(args[1]))))
        return 0
    if len(args) < 4 or (args[2] == "--check" and len(args) != 5) or (args[2] != "--check" and args[2].startswith("-")):
        print(__doc__)
        return 2
    load = functools.cache(read_layout)
    old, new = load(Path(args[0])), load(Path(args[1]))
    if args[2] == "--check":
        return 0 if report(args[4], Path(args[3]).read_bytes(), Path(args[4]).read_bytes(), old, new) else 1
    bad = 0
    for path in map(Path, args[3:]):
        target = Path(args[2]) / path.name
        try:
            if target.exists():
                raise Refused(f"{target} is there already; nothing is written over")
            before = path.read_bytes()
            after = convert(before, old, new)
            if not report(str(target), before, after, old, new):
                raise Refused("not written")
            target.parent.mkdir(parents=True, exist_ok=True)
            with open(target, "xb") as file:  # only a new name: a link that leads nowhere is not seen by exists()
                file.write(after)
        except FileExistsError:
            print(f"{path}: refused: {target} is there already; nothing is written over", file=sys.stderr)
            bad = 1
        except (Refused, OSError) as why:
            print(f"{path}: refused: {why}", file=sys.stderr)
            bad = 1
    return bad


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except Refused as reason:
        sys.exit(f"refused: {reason}")
