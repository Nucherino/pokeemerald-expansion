"""The tools that only tell: `state`, `look`, `todo` and `type_chart`.
Needs common, maps, walking, story and Game."""

import struct

from .common import ASK_HINTS, BADGE_PLACE, FLAG_IDS, ITEM_NAMES, MAP_IDS, MOVE_NAMES, clock, item_text
from .maps import LEAGUE_HALL, SHUT, area, journey, same_level, storm
from .game import game
from .story import gym_tip, next_step, prop, shows, story, waits
from .walking import in_the_way

gba = None  # mcp_server, set by play_tools.register()


BADGES = {place: name.title() for name, place in BADGE_PLACE.items()}  # {place: "Stone"...}


def state(name: str) -> str:
    """Where you are, Badges, money, the next story step, trainers left on this map, your party (moves as
    name/type/power/PP) and your bag. In a battle, the battle too."""
    g = game(name)
    if not g.loaded():  # no number of a saved game: a player that read them here took its game for lost (TLS-259)
        g.bag_shown = None  # the next reading lists the bag whole: this reply shows none
        return (f"No game is loaded yet (screen: {g.screen()}): the title screen, its menu or a new game's introduction. A save is "
                "not lost by this: at the title, START, then CONTINUE, goes on from it (`keys`; with look=True it shows the screen).") + g.poll()
    lines = []
    # by name: a number alone read as one missing
    held = [BADGES.get(place, f"Badge {place + 1}") for place, flag in enumerate(g.badge_flags) if g.flag(flag)]
    badges = f"Badges {len(held)}" + (f" ({', '.join(held)})" if held else "")
    try:
        me = g.player()
        lines.append(f"{g.map_folder()} ({me['x']}, {me['y']})" + (", surfing" if me["surfing"] else "") + f". {badges}, ¥{g.money()}, play time {clock(g.playtime())}.")
        a = area(g.map_folder())
        left = [a.trainers[o["script"]] for o in a.json["object_events"] if o["script"] in a.trainers and not g.beaten(a.trainers[o["script"]])]
        if left:
            came = a.reach((me["x"], me["y"]), me["elevation"], me["surfing"], in_the_way(g, a, me), can=g.can())
            spots = {a.trainers[o["script"]]: (o["x"], o["y"]) for o in a.json["object_events"] if o["script"] in a.trainers}
            far = [t for t in left if a.beside(came, spots[t]) is None]  # (Dec 23: a player spent its calls on four behind trees to Cut)
            near = [t for t in left if t not in far]
            lines.append("Trainers not beaten here: " + "; ".join(filter(None, [", ".join(dict.fromkeys(near)),
                         "no way to them from this spot now: " + ", ".join(dict.fromkeys(far)) if far else ""])) + ".")
    except (gba.ToolError, KeyError, FileNotFoundError, StopIteration):
        lines.append(f"Screen: {g.screen()}. {badges}, ¥{g.money()}.")
    if "sStorySteps" in g.at:  # the "Next Step" entry of START > QUESTS
        lines.append(f"Next: {next_step(g)}" + ("" if ASK_HINTS else story(g) + gym_tip(g)))
    if g.map_folder() == LEAGUE_HALL:
        lines.append("This hall has a nurse and a shop counter (`buy`: Potions, Revives). Past the door there is neither until the Champion is beaten.")
    if g.in_battle():
        lines.append("Battle:\n" + g.battle_text(short=True))
    def brief(move: int, pp: int) -> str:
        word, = struct.unpack_from("<I", g.e.rom, g.at["gMovesInfo"] - gba.ROM_START + move * g.move_size + 8)
        return f"{MOVE_NAMES.get(move, move)}/{gba.TYPE_NAMES.get(word >> 16 & 31, '?')[:3]}/{(word >> 23) or '-'}/{pp}"
    for i, m in g.team():
        lines.append(f"{i}. an Egg" if m["egg"] else f"{i}. {m['name']} L{m['level']} {m['hp']}/{m['max_hp']}{g.status_text(m['status'])} [{'/'.join(g.e.types_of(m['species']))}]"
                     + (f" @{ITEM_NAMES.get(m['item'], m['item'])}" if m["item"] else "") + ": " + " ".join(brief(x, pp) for x, pp in m["moves"]))
    bag = [f"{pocket}: " + ", ".join(item_text(i) + (f" x{n}" if n > 1 else "") for i, n in items) for pocket, items in g.bag().items() if items]
    if not g.bag()["Poké Balls"]:  # two runs took an empty pocket for Balls that "vanished after a heal" (Dec 17, 18)
        bag.append(f"Poké Balls: none ({g.balls_from()})")
    # The bag is a third of this reply late in the game, and every reply is read again at each later turn: list it when it changed.
    lines += bag if bag != getattr(g, "bag_shown", None) else ["Bag: as in your last `state`."]
    g.bag_shown = bag
    return "\n".join(lines) + g.poll()


def look(name: str, radius: int = 8) -> str:
    """The map around you as text: a grid of tiles, then the people, doors, signs and exits with their
    coordinates. Use the coordinates with walk_to. Costs far less than a screenshot.
    Grid: @ you, . floor, # wall, " tall grass, ~ water, v ^ < > ledges and water currents (one way), D door or stairs,
    X shut by the story, a letter for each person or thing (both listed below the grid). radius: tiles shown each
    way (default 8, max 20); the doors, signs and exits listed below the grid cover the whole map whatever the radius."""
    g = game(name)
    try:
        me, a = g.player(), area(g.map_folder())
    except (KeyError, FileNotFoundError, StopIteration):
        raise gba.ToolError("The map can't be read just now (a ride, a cutscene, a special room). `advance`, or `screenshot`.")
    radius = max(4, min(radius, 20))
    live = [o for o in g.objects() if o["index"] != me["index"]]
    entries = a.json["object_events"]
    letters, legend = {}, []
    for n, o in enumerate(live):
        letter = "abcdefghijklmnopqrstuwxyz"[n % 25]
        letters[(o["x"], o["y"])] = letter
        entry = entries[o["local"] - 1] if 1 <= o["local"] <= len(entries) and o["here"] else None
        if entry is None:
            what = ("your Pokémon, following you (you can walk through it)" if o["local"] >= 0xFE else
                    "your mentor, here about the Gym fight you lost" if o["local"] == 200 else  # LOCALID_MONOTYPE_LOSS_MENTOR
                    f"a wild {gba.SPECIES_NAMES.get(o['wild'], '?')} [{'/'.join(g.e.types_of(o['wild']))}]: go(to=\"{gba.SPECIES_NAMES.get(o['wild'], '?')}\") walks into it to battle it"
                    if o["wild"] else "someone on the next map")
            if o["wild"] and not same_level(me["elevation"], o["elevation"]):
                what = what.replace(": go(", ", on another level than you (a bridge or a raised path: you pass each other here): go(")
        else:
            what = entry["graphics_id"].removeprefix("OBJ_EVENT_GFX_").replace("_", " ").lower()
            what = prop(entry) or what
            if "_VAR_" in entry["graphics_id"]:  # a picture chosen at run time: players did not know a "var 5" (Dec 24)
                what = ", ".join(filter(None, shows(g, a.folder, o["local"] - 1, o)))
            if entry["script"] == "EventScript_ExchangeAide":
                what = "the PROFESSOR's aide, who trades Pokémon: go(to=\"aide\")"
            if entry["script"].endswith("CableCarStation_EventScript_Attendant"):  # three players took her for someone in the way
                what = "the cable car's attendant, not someone to get past: `go` takes the ride itself when the way needs it"
            trainer = a.trainers.get(entry["script"])
            if trainer:
                beaten = g.beaten(trainer)
                what += f": trainer {trainer}" + (" (beaten)" if beaten else " (NOT beaten" + (", will challenge you on sight)" if entry["trainer_type"] != "TRAINER_TYPE_NONE" else ")"))
        legend.append(f"  {letter} ({o['x']}, {o['y']}) {what}")
    # What a player came for is listed however far off it stands. The game has not spawned it yet, and `go` leaves you at
    # the Cave of Origin's mouth, ten tiles above its legendary: no one was listed there (47 games took it for empty, TLS-064).
    for n, entry in enumerate(entries):
        x, y, flag = entry["x"], entry["y"], entry["flag"]
        if not waits(a.folder, entry) or any(o["here"] and o["local"] == n + 1 for o in live):
            continue
        if abs(x - me["x"]) <= 6 and abs(y - me["y"]) <= 4:
            continue  # in view and not there: gone
        # (a map's own temporary flags, as a guardian's, are written as sums in flags.h)
        number = int(flag.rsplit("_", 1)[1], 16) if flag.startswith("FLAG_TEMP_") else FLAG_IDS.get(flag)
        if number and g.flag(number):
            continue
        species, known = shows(g, a.folder, n)
        hint = f' (farther than you see: go(to="{species}") walks up to it)' if "go(to=" not in known and species != "a Pokémon" else ""
        letter = "-"
        if abs(x - me["x"]) <= radius and abs(y - me["y"]) <= radius:
            letter = "abcdefghijklmnopqrstuwxyz"[len(legend) % 25]
            letters[(x, y)] = letter
        legend.append(f"  {letter} ({x}, {y}) {species}, {known}{hint}")
    warps = {(w["x"], w["y"]): w for w in a.json.get("warp_events", [])}
    signs = {(b["x"], b["y"]): b for b in a.json.get("bg_events", []) if b["type"] == "sign"}
    # What the story shuts a road with is no person on the map: Lilycove's WAILMER are tiles, and read as open sea (TLS-062).
    shut = {spot: who for folder, _, tiles, who, _ in SHUT if folder == a.folder for spot in tiles if spot in a.shut}
    rows, seen = [], {}
    near = lambda x, y: abs(x - me["x"]) <= radius and abs(y - me["y"]) <= radius  # the rest of the map: `go` knows it
    for y in range(me["y"] - radius, me["y"] + radius + 1):
        row = ""
        for x in range(me["x"] - radius, me["x"] + radius + 1):
            if (x, y) == (me["x"], me["y"]):
                row += "@"
            elif (x, y) in letters:
                row += letters[(x, y)]
            elif not a.inside(x, y):
                row += " "
            elif (x, y) in shut:
                row += "X"
                seen.setdefault(shut[x, y], (x, y))
            elif (x, y) in warps:
                row += "D"
            else:
                collision, _, behaviour = a.tile(x, y)
                ledge = {"MB_JUMP_SOUTH": "v", "MB_JUMP_NORTH": "^", "MB_JUMP_WEST": "<", "MB_JUMP_EAST": ">", "MB_SOUTHWARD_CURRENT": "v",
                         "MB_NORTHWARD_CURRENT": "^", "MB_WESTWARD_CURRENT": "<", "MB_EASTWARD_CURRENT": ">"}.get(behaviour)
                row += ledge or ("~" if a.water(x, y) else "#" if collision else "s" if (x, y) in signs else
                                 '"' if behaviour in ("MB_TALL_GRASS", "MB_LONG_GRASS") else ".")
        rows.append(row)
    # Off the map is blank: drop blank rows and columns at the edges (they cost tokens and say nothing).
    top = next(i for i, r in enumerate(rows) if r.strip())
    rows = [r.rstrip() for r in rows[top:len(rows) - next(i for i, r in enumerate(reversed(rows)) if r.strip())]]
    left = min(len(r) - len(r.lstrip(" ")) for r in rows if r.strip())
    rows = [r[left:] for r in rows]
    out = [f"{a.folder}, {a.width}x{a.height} tiles. You are at ({me['x']}, {me['y']}); the grid's top-left is ({me['x'] - radius + left}, {me['y'] - radius + top}). x grows right, y grows down."]
    out += rows
    if legend:
        out += ["People and things:"] + legend
    if seen:
        out.append("Shut by the story (X): " + ", ".join(f"({x}, {y}) {who}" for who, (x, y) in seen.items()))
    if any(near(*spot) for spot in warps):
        out += ["Doors: " + ", ".join(f"({x}, {y}) {MAP_IDS.get(w['dest_map'], w['dest_map'])}" for (x, y), w in sorted(warps.items()) if near(x, y)
                                       # (a Terra Cave mouth is only there while the storm is on it: Steel walked up to two closed ones, Dec 18)
                                       and (w["dest_map"] != "MAP_TERRA_CAVE_ENTRANCE" or storm(g) == (a.folder, x, y, False)))]
    if any(near(*spot) for spot in signs):
        out += ["Signs: " + ", ".join([f"({x}, {y})" for x, y in sorted(signs) if near(x, y)][:4])]
    for c in a.json.get("connections") or []:
        out.append(f"Exit {c['direction']}: {MAP_IDS.get(c['map'], c['map'])}")
    return "\n".join(out) + g.poll()


def todo(name: str, everywhere: bool = False) -> str:
    """Trainers you have not beaten yet. By default those on this map, with where they stand; with
    everywhere=True, a count for every map that still has some. A full run beats them all."""
    g = game(name)
    if not everywhere:
        a = area(g.map_folder())
        left = [f"  ({o['x']}, {o['y']}) {a.trainers[o['script']]}" for o in a.json["object_events"]
                if o["script"] in a.trainers and not g.beaten(a.trainers[o["script"]])]
        return (f"Not beaten on {a.folder}:\n" + "\n".join(left) if left else f"Every trainer on {a.folder} is beaten.") + g.poll()
    lines = []
    for folder in journey():
        a = area(folder)
        trainers = {a.trainers[o["script"]] for o in a.json["object_events"] if o["script"] in a.trainers}
        left = [t for t in trainers if not g.beaten(t)]
        if left:
            lines.append(f"  {folder}: {len(left)} of {len(trainers)}")
    return ("Maps with trainers not beaten:\n" + "\n".join(lines) if lines else "Every trainer is beaten.") + g.poll()


def type_chart(name: str, attack: str, defender: str) -> str:
    """How a move type does against a Pokémon's types, from the game's own table.
    attack: a type, e.g. "FIRE". defender: one or two types, e.g. "WATER" or "GRASS/STEEL"."""
    g = game(name)
    ids = {n: i for i, n in gba.TYPE_NAMES.items()}
    try:
        a, d = ids[attack.strip().upper()], [ids[t.strip().upper()] for t in defender.split("/")]
    except KeyError as error:
        raise gba.ToolError(f"No type {error}.")
    table, result = g.at["gTypeEffectivenessTable"] - gba.ROM_START, 1.0
    for t in d:
        result *= struct.unpack_from("<I", g.e.rom, table + 4 * (a * g.type_count + t))[0] / 4096  # uq4_12_t: 4096 is x1
    return f"{attack.upper()} against {defender.upper()}: x{result:g}"
