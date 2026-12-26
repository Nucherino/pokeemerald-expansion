"""Getting about on one map: walking planned steps and field moves, the Mach Bike up a muddy slope, floor switches and
the rooms with a puzzle (Fortree's gates, Sootopolis's ice, Mossdeep's statues), and the tools `walk_to` and `steps`.
`go` (travel.py) builds on these.
Needs common, maps, menus, replies, story and Game."""

import heapq
import re
import struct
import time

from .common import BUTTON, CALL_SECONDS, FLAG_IDS, ITEM_IDS, REPO, STEPS, source
from .maps import CURRENTS, Area, area, ice_path, plan, same_level, shut_by
from .game import Game, game
from .menus import bag_pick, start_menu
from .replies import report
from .story import next_step, shows

gba = None  # mcp_server, set by play_tools.register()


SWITCHES: dict[str, dict] = {}  # switches_of's answers, by map
# What to tell a player a boulder is in the way of: the Badge is all the game's script asks (checkfieldmove's badge).
STRENGTH = ("Strength needs only your Badge (no Pokémon has to know the move): face a boulder, press A (Yes), then walk into "
            "it (`steps`); each push moves it one square, and leaving the map puts them all back.")


def free(g: Game) -> bool:
    return not g.in_battle() and g.screen() == "CB2_Overworld" and not g.locked()


def back_to_the_map(g: Game) -> None:
    for _ in range(6):
        if free(g):
            return
        g.e.command("press B 4 40")
        g.advance(600)  # a goodbye line, a screen fading back


def ready(g: Game) -> bool:
    """Before a tool that starts from the map: let text finish and close any menu left open with B, as a
    player does on the way out. False if the game still wants something (a battle, a question B can't close)."""
    if free(g):
        return True
    why, _ = g.advance()
    if why.startswith(("menu", "screen")):
        back_to_the_map(g)
    return free(g)


def walk(g: Game, steps: str) -> tuple[int, str]:
    """Send steps to harness.lua's `path`. Stops for a battle, a script taking the controls, or a new map."""
    me = g.player()
    coords = g.at["gObjectEvents"] + me["index"] * g.object_size + g.coords_at
    group, number = g.e.read(g.save1() + 4, 2)
    save = g.at["gSaveBlock1Ptr"]
    # No B under water: there it asks to surface, and every walk ended at that question (three runs, Dec 17).
    run = "" if area(g.map_folder()).underwater else "B"
    reply = g.e.command(f"path {coords:x} {run}{steps} {g.at['gMain'] + g.main_state + 1:x}:02:02 !{g.at['sLockFieldControls']:x}:ff:00 "
                        f"!*{save:x}+4:ff:{group:x} !*{save:x}+5:ff:{number:x}").split()
    return int(reply[1]), " ".join(reply[2:4]) if reply[2] == "stop" else reply[2]


def search(g: Game, spot: tuple[int, int], limit: int = 1500) -> bool | None:
    """A room whose way changes as you walk it (Fortree's turning gates, ice that cracks): find the way by
    walking it. A search over real steps, nearest to `spot` first, with a snapshot at each new
    place-and-room-state. Stops where a step starts something (a trainer's eyes): the
    game is left there. False, back at the start, if `limit` places (or four calls' time) don't reach it.
    None, back at the start, when this call's time is up (a search passed two minutes inside one leg, TLS-060):
    it is kept in g.unfinished, and the same search from the same state goes on where it stopped.
    shortcut: the room's state is its tiles, the 16 temporary variables (the gates' positions) and where its
    people and things stand (Mossdeep's sliding blocks); add what another puzzle keeps elsewhere."""
    folder, states = g.map_folder(), g.e.folder / "states"
    def key():
        me = g.player()
        g.refresh()
        people = len(area(folder).json.get("object_events", []))  # (not the Pokémon that follows you)
        # shortcut: only the people and things on screen count (all of them makes Mossdeep Gym 180,000 states),
        # so a switch that moves things off screen can be missed: see mossdeep()
        return (me["x"], me["y"], area(folder).blocks, g.e.read(g.save1() + g.vars_at, 32),
                tuple(sorted((o["local"], o["x"], o["y"]) for o in g.objects() if o["here"] and 0 < o["local"] <= people)))

    def walls(x: int, y: int) -> str:
        """The steps from here that can only bump into a wall: not worth a try (half the time of a search, TLS-038)."""
        a = area(folder)  # its tiles as they are now (key() has just read them)
        if a.width * a.height > 2500 or "ARROW" in a.tile(x, y)[2]:  # (not read live; pushing a wall from an arrow mat is its way out)
            return ""
        return "".join(letter for letter, (dx, dy, _) in STEPS.items() if a.inside(x + dx, y + dy)
                       and a.tile(x + dx, y + dy)[0] and not re.search("DOOR|WARP|JUMP", a.tile(x + dx, y + dy)[2]))

    start, began = key(), time.monotonic()
    # (all that a snapshot would take back: nothing of it may have changed since, a healed or used-up thing least of all)
    held = lambda: (g.money(), str(g.bag()), [(m["id"], m["hp"], m["status"], m["moves"]) for m in g.party()])
    kept, g.unfinished = g.unfinished, None
    if kept and (kept["folder"], kept["spot"], kept["start"], kept["held"]) == (folder, spot, start, held()):
        seen, queue, spent = kept["seen"], kept["queue"], kept["spent"]
    else:
        for file in states.glob("search-*.ss"):
            file.unlink()
        seen, queue, spent = {start}, [(0, 0, walls(*start[:2]))], 0
    g.e.command(f"savestate {states / 'search-0.ss'}")
    found = False
    end = began + 4 * CALL_SECONDS - spent  # (1,500 places took longer than the client waits for a call at all)
    while queue and len(seen) < limit and not found and time.monotonic() < end:
        if time.monotonic() > max(g.deadline, began + 10):  # (ten seconds at least, so that every call gets on)
            g.e.command(f"loadstate {states / 'search-0.ss'}")
            g.unfinished = {"folder": folder, "spot": spot, "start": start, "held": held(), "seen": seen, "queue": queue,
                            "spent": spent + time.monotonic() - began}
            return None
        _, node, shut = heapq.heappop(queue)
        for step in "UDLR":
            if step in shut:
                continue
            g.e.command(f"loadstate {states / f'search-{node}.ss'}")
            walk(g, step)
            last = None
            for _ in range(80):  # let a spin tile, a slide or a warp pad finish: the same free tile twice running
                g.e.command("wait 8")
                now = g.player() if free(g) else None
                if now and (now["x"], now["y"]) == last:
                    break
                last = (now["x"], now["y"]) if now else None
            if g.in_battle():  # a wild Pokémon (a cave): chance, not the way; this step is tried again from another place
                continue
            if not free(g) or g.map_folder() != folder:
                found = g.map_folder() == folder  # someone saw you: that is the way on
                if found:
                    break
                continue
            here = key()
            if here in seen:
                continue
            seen.add(here)
            if abs(here[0] - spot[0]) + abs(here[1] - spot[1]) <= 1:
                found = True
                break
            g.e.command(f"savestate {states / f'search-{len(seen) - 1}.ss'}")
            heapq.heappush(queue, (abs(here[0] - spot[0]) + abs(here[1] - spot[1]), len(seen) - 1, walls(*here[:2])))
    if not found:
        g.e.command(f"loadstate {states / 'search-0.ss'}")
    for file in states.glob("search-*.ss"):
        file.unlink()
    return found


def switches_of(a: Area) -> dict:
    """{floor switch: the tiles its script shuts and opens (x, y, shut)} for this map's switches whose script says so
    (setmetatile x, y, tile, TRUE/FALSE, also through a call). A Gym's switches are specials: not here."""
    if a.folder not in SWITCHES:
        script = source(f"data/maps/{a.folder}/scripts.inc") if (REPO / f"data/maps/{a.folder}/scripts.inc").exists() else ""

        def tiles(name: str, depth: int = 0) -> list:
            body = re.search(rf"^{name}::?\n(.*?)\n\t(?:end|return)\b", script, re.S | re.M)
            out = []
            for line in body[1].splitlines() if body and depth < 3 else []:
                m = re.match(r"\tsetmetatile (\d+), (\d+), \w+, (TRUE|FALSE)", line)
                if m:
                    out.append((int(m[1]), int(m[2]), m[3] == "TRUE"))
                m = re.match(r"\tcall (\w+)$", line)
                if m:
                    out += tiles(m[1], depth + 1)
            return out

        found = {(c["x"], c["y"]): tiles(c["script"]) for c in a.json.get("coord_events", []) if c.get("script")}
        SWITCHES[a.folder] = {spot: changes for spot, changes in found.items() if changes}
    return SWITCHES[a.folder]


def switched(a: Area, blocks: bytes, changes: list) -> bytes:
    new = bytearray(blocks)
    for x, y, shut in changes:
        at = 2 * (y * a.width + x)
        new[at + 1] = new[at + 1] & ~0x0C | (0x04 if shut else 0)  # the block's collision bits
    return bytes(new)


def live_switches(a: Area, blocks: bytes | None = None) -> set:
    """Switches not to walk over: those that would change the doors now and that another switch undoes (New
    Mauville's blue and green buttons). Walking over one on the way to the next shut the way again (Dec 18).
    A trigger nothing undoes (Jagged Pass's hideout door) is the story's and is walked over as before."""
    all_of = switches_of(a)
    blocks = blocks or a.blocks
    undone = {spot for spot, changes in all_of.items()
              if any((x, y, not shut) in other for other in all_of.values() for x, y, shut in changes)}
    return {spot for spot in undone if switched(a, blocks, all_of[spot]) != blocks}


def switch_order(g: Game, a: Area, me: dict, arrived):
    """The floor switch to step on next so that, switch after switch, the way opens: New Mauville's blue and green
    buttons undo each other, and stepping on whichever is near leads into a dead end. The order is searched on
    what each switch's script shuts and opens. None if the map has no such switches or no order opens the way."""
    switches = switches_of(a)
    live, start = a.blocks, (me["x"], me["y"])
    seen, queue = {(live, start)}, [(live, start, None)]
    try:
        while queue and switches:
            blocks, at, first = queue.pop(0)
            a.blocks = blocks
            a.reached.clear()
            shun = live_switches(a, blocks) - {at}
            if first and plan(a.folder, (at[0], at[1], me["elevation"], False), shun, g.can(), arrived) is not None:
                return first
            came = {(n[0], n[1]) for n in a.reach(at, me["elevation"], False, shun, can=g.can())}
            for spot, changes in switches.items():
                new = switched(a, blocks, changes)
                near = spot in came or any((spot[0] + dx, spot[1] + dy) in came for dx, dy, _ in STEPS.values())
                if near and new != blocks and (new, spot) not in seen:
                    seen.add((new, spot))
                    queue.append((new, spot, first or spot))
        return None
    finally:
        a.blocks = live
        a.reached.clear()


def folder_now(g: Game) -> str:
    try:
        return g.map_folder()
    except (KeyError, StopIteration):
        return ""


def pressed_ice(pressed: set) -> bool:
    """At most six tries at the ice in one trip (three floors, and a fall or two)."""
    tries = sum(1 for key in pressed if key[0] == "ice")
    pressed.add(("ice", tries))
    return tries < 6


def sootopolis(g: Game) -> bool:
    """Juan's Gym: walk the next ice floor, every tile once, which opens the stairs above it. Each floor is entered
    and left at x = 8. True if a floor was walked (or the room had to be reset), False if there is nothing to do here.
    (Four runs, Dec 18, crossed the ice the short way, fell, and tried to climb the basement's slides.)"""
    g.refresh()
    a = area("SootopolisCity_Gym_1F")
    for bottom, top in ((19, 17), (14, 12), (9, 6)):
        if a.tile(8, top - 1)[2] != "MB_SLIDE_SOUTH":
            continue  # its stairs are open
        tiles = {(x, y): a.tile(x, y)[2] for y in range(top, bottom + 1) for x in range(a.width)}
        ice = {spot for spot, kind in tiles.items() if kind == "MB_THIN_ICE"}
        steps = ice_path(ice, (8, bottom), (8, top))
        if "MB_CRACKED_ICE" in tiles.values() or not steps or walk_xy(g, 8, bottom + 1) != ("done", True):
            # ice already stepped on can't be walked whole: the door and back makes the room new
            if walk_xy(g, 8, 24) != ("done", True):
                return False
            walk(g, "DD")
            g.advance()
            walk(g, "U")
            g.advance()
            return g.map_folder() == "SootopolisCity_Gym_1F"
        for letter in "U" + steps:  # one step a command: a step sent twice breaks the ice
            if walk(g, letter)[0] != 1:
                break
        g.advance()  # the stairs open (a pause, a sound)
        return True
    return False


def mossdeep(g: Game) -> str | bool | None:
    """Mossdeep Gym's last lock: the green switch at (15, 34) turns the statues in the small room at (11-13, 32-35),
    which is entered from the pad at (11, 3) and left by the pad at (13, 32) into the Leaders' room.
    Returns a report if something stopped the walk (a trainer), "" once in the Leaders' room, None if it can't, False
    when this call's time is up in one of its searches (call again: it goes on there).
    shortcut: a route written by hand for this one room, because the search can't see statues off screen."""
    # Cut in the second search: the switch of the first is done, and going back to it would turn the statues again.
    second = bool(g.unfinished) and g.unfinished["spot"] == (11, 3)
    for attempt in range(3):
        for spot in ((11, 3),) if second and not attempt else ((15, 34), (11, 3)):
            me = g.player()
            if 11 <= me["x"] <= 13 and me["y"] >= 32:
                break
            if (me["x"], me["y"]) != spot:
                found = search(g, spot)
                if found is None:
                    return False
                if not found:
                    return None
            why, said = g.advance()
            if why != "free":
                return report(g, why, said)
            for _ in range(5 if spot == (15, 34) else 1):  # onto the switch until the way past the statues is clear
                walk_xy(g, *spot)
                g.advance()
                if spot != (15, 34) or not {(o["x"], o["y"]) for o in g.objects() if o["here"]} & {(12, 34), (13, 34), (13, 33)}:
                    break
                walk(g, "R")
        walk(g, "RURUU")
        g.advance()
        if g.player()["x"] > 14 and g.player()["y"] < 12:
            return ""
    return None


def ride(g: Game, on: bool) -> bool:
    """Get on or off the Mach Bike with its entry in the bag. True if you are as asked."""
    riding = lambda: bool(g.u8(g.at["gPlayerAvatar"]) & 2)  # PLAYER_AVATAR_FLAG_MACH_BIKE
    if riding() != on:
        if start_menu(g, 2) and bag_pick(g, ITEM_IDS["MACH_BIKE"]):
            g.e.command("press A 4 20")
            g.advance(600)
        back_to_the_map(g)
    g.mounted = riding()  # got on by the tools: `follow` gets off before it walks
    return riding() == on


def climb(g: Game) -> bool:
    """A muddy slope ("mU" in a planned path, maps.Area.climb), from the second tile below it: on the Mach Bike
    straight up, then off it again. False if you are not above the slope after it."""
    me, folder = g.player(), g.map_folder()
    top = me["y"] - 2
    while area(folder).tile(me["x"], top)[2] == "MB_MUDDY_SLOPE":
        top -= 1
    if not ride(g, True):
        return False
    walk(g, "U" * (me["y"] - top))
    g.e.command("wait 90")  # the bike rolls on for up to three tiles
    if free(g):
        ride(g, False)
    return g.map_folder() != folder or g.player()["y"] <= top


def need_bike(g: Game) -> str:
    """For a reply, where only a muddy slope leads on and the Mach Bike isn't in the bag."""
    acro = any(i == ITEM_IDS["ACRO_BIKE"] for i, _ in g.bag()["Key Items"])
    return ("the road goes up a muddy slope, and only the MACH BIKE climbs one. Get it at Rydel's bike shop in Mauville "
            "(go(to=\"MauvilleCity_BikeShop\"), go(to=\"Rydel\"), `interact`): " +
            ("answer Yes and he swaps your Acro Bike for it" if acro else "say you came from far away and take the MACH BIKE (or, if he offers to swap, answer Yes)") +
            ". Then call `go` again: it rides up by itself.")


def boulders(g: Game, a: Area) -> dict:
    """{number in the map's file: tile} of the Strength boulders on this map now. From the map's list of things in the
    save (24 bytes each, 64 of them, just before the flags; read again when the map is entered), so that those off
    screen count too, and where those on screen stand, which may have been pushed."""
    base, rocks = g.save1() + g.flags_at - 64 * 24, {}
    for i, event in enumerate(a.json["object_events"][:64]):
        if ("PUSHABLE_BOULDER" in event["graphics_id"] and g.u8(base + i * 24) == i + 1
                and not (event["flag"] in FLAG_IDS and g.flag(FLAG_IDS[event["flag"]]))):
            x, y = struct.unpack("<hh", g.e.read(base + i * 24 + 4, 4))
            if x < 300:  # (not one `go` has taken off the map)
                rocks[i + 1] = (x, y)
    for o in g.objects():
        if o["here"] and o["local"] in rocks:
            rocks[o["local"]] = (o["x"], o["y"])
    return rocks


def plain_push(g: Game, a: Area, me: dict, there) -> tuple | None:
    """The one push that opens the way, as (where to stand, the way to push, the boulder's tile): one boulder, one
    square, free behind it. there(came): do the places walked to from there, the boulder moved, hold what was asked for?"""
    rocks = set(boulders(g, a).values())
    taken = in_the_way(g, a, me) | rocks
    came = a.reach((me["x"], me["y"]), me["elevation"], me["surfing"], taken, can=g.can())
    doors = {(w["x"], w["y"]) for w in a.json.get("warp_events", [])}
    pushes = []
    for x, y in rocks:
        for letter, (dx, dy, _) in STEPS.items():
            stand = next((n for n in came if n[:2] == (x - dx, y - dy) and not n[3]), None)
            # (a wall, water, a ledge, a rock, another boulder or someone behind it: it won't move)
            moved = stand and a.step(x, y, stand[2], False, letter, taken, frozenset())
            if not moved or moved[0][:2] != (x + dx, y + dy) or (x + dx, y + dy) in doors:
                continue
            if there(a.reach(stand[:2], stand[2], False, taken - {(x, y)} | {(x + dx, y + dy)}, can=g.can())):
                pushes.append((came[stand][2], stand, letter, (x, y)))
    return min(pushes)[1:] if pushes else None


def push(g: Game, stand: tuple, letter: str, boulder: tuple) -> bool:
    """Walk to `stand`, use Strength on the boulder beside it and push it one square. True once it has moved and you
    stand free; False if the walk or the push didn't come off (a wild Pokémon, a trainer)."""
    walk_xy(g, *stand[:2])
    me = g.player()
    if (me["x"], me["y"]) != stand[:2] or not free(g):
        return False
    to = (boulder[0] + STEPS[letter][0], boulder[1] + STEPS[letter][1])
    moved = lambda: any(o["here"] and (o["x"], o["y"]) == to for o in g.objects())
    g.e.command(f"press {BUTTON[letter]} 2 10")  # face it (with Strength already on, this may push it at once)
    g.e.command("wait 60")
    if not moved() and free(g):
        g.e.command("press A 4 12")  # "Want to use STRENGTH?", or that boulders can be moved already
        why, _ = g.advance()
        if "YesNo" in why:
            g.e.command("press A 4 12")
            g.advance()
        if not free(g):
            return False
        g.e.command(f"press {BUTTON[letter]} 8 60")
    return moved() and free(g)


def needed(a: Area, start: tuple, taken: set, can: frozenset, rocks: set, there) -> list:
    """The boulders that shut the way, for a reply: each one there(came) fails with when it alone stays."""
    return [rock for rock in sorted(rocks) if not there(a.reach(start[:2], start[2], start[3], taken - rocks | {rock}, can=can))]


def pushed_note(boulder: tuple, letter: str) -> str:
    return f"Pushed the boulder at {boulder} one square {STEPS[letter][2].lower()} (Strength)."


def through_boulders(g: Game, x: int, y: int) -> tuple[str, bool]:
    """walk_to stopped short: where boulders are why, push the one that opens the way and walk on, or say that it is
    a puzzle and where they stand. Returns (what to say, whether it got there); ("", False) if boulders aren't why."""
    a, me = area(g.map_folder()), g.player()
    rocks = set(boulders(g, a).values())
    there = lambda came: a.beside(came, (x, y)) is not None
    came = a.reach((me["x"], me["y"]), me["elevation"], me["surfing"], in_the_way(g, a, me) - rocks, can=g.can())
    if not rocks or not there(came):
        return "", False
    found = plain_push(g, a, me, there)
    if found:
        if not push(g, *found):
            return f"The walk to push the boulder at {found[2]} was cut short: call again.\n", False
        return pushed_note(found[2], found[1]) + "\n", walk_xy(g, x, y)[1]
    at = needed(a, (me["x"], me["y"], me["elevation"], me["surfing"]), in_the_way(g, a, me), g.can(), rocks, there) or sorted(rocks)
    return (f"Boulders are in the way to ({x}, {y}), at {', '.join(map(str, at))}, and no single push opens it: a puzzle. "
            f"{STRENGTH} `go` to a place past them takes them off the map instead.\n"), False


def carried_on(g: Game) -> None:
    """Wait while a water current still carries you. It takes you over a map's edge too: the walk ends there and a trip
    planned from where you were seen on the way went round the world (Route 133 and 134, TLS-054)."""
    last = None
    for _ in range(120):
        me, folder = g.player(), g.map_folder()
        a, at = area(folder), (folder, me["x"], me["y"])
        if at == last or not a.inside(*at[1:]) or a.tile(*at[1:])[2] not in CURRENTS:
            return
        last = at
        g.e.command("wait 8")


def follow(g: Game, steps: str) -> tuple[int, str]:
    """Walk a planned path. A lower-case step needs a field move: face that way, press A, say Yes
    (Surf and Waterfall then carry you; a cut tree or smashed rock leaves the step to take). "mU" is a muddy
    slope: the walk ends above it, wherever the bike rolled to, and the caller plans the rest again."""
    done = 0
    if getattr(g, "mounted", False) and not steps.startswith("mU") and free(g):  # a battle stopped a climb
        ride(g, False)
    for part in re.findall("mU|a[UDLR]|[UDLR]+|[udlrb]", steps):
        if part == "mU":
            return (done + 1, "done") if climb(g) else (done, "stop")
        elif part[0] == "a":  # a ride: face the attendant, ask, say Yes, sit through it
            folder = (g.map_folder(), g.player()["x"], g.player()["y"])
            g.e.command(f"press {BUTTON[part[1]]} 2 10")
            g.e.command("press A 4 12")
            if g.advance()[0].startswith("menu"):
                g.e.command("press A 4 12")
            for _ in range(8):
                if g.advance()[0] == "free":
                    break
            if (g.map_folder(), g.player()["x"], g.player()["y"]) == folder:
                return done, "blocked"
            done += 1
        elif part == "b":  # Dive: A on deep water, B to come back up, then Yes (B on the surface does nothing: Dec 17)
            g.e.command(f"press {'B' if area(g.map_folder()).underwater else 'A'} 4 12")
            why, _ = g.advance()
            if why.startswith("menu"):
                g.e.command("press A 4 12")
                g.advance()
            done += 1
        elif part.islower():
            before = g.player()
            g.e.command(f"press {BUTTON[part.upper()]} 2 10")
            g.e.command("press A 4 12")
            why, _ = g.advance()
            if why.startswith("menu"):
                g.e.command("press A 4 12")
                why, _ = g.advance()
            if why != "free":
                return done, "stop"
            now = g.player()
            if (now["x"], now["y"]) == (before["x"], before["y"]) and walk(g, part.upper())[1] != "done":
                return done, "blocked"
            done += 1
        else:
            while part:  # a step onto a water current is sent alone and left to carry you: `path` counts tiles, not steps
                me, a, cut = g.player(), area(g.map_folder()), 0
                x, y = me["x"], me["y"]
                for cut, letter in enumerate(part, 1):
                    x, y = x + STEPS[letter][0], y + STEPS[letter][1]
                    if a.inside(x, y) and a.tile(x, y)[2] in CURRENTS:
                        break
                carried = a.inside(x, y) and a.tile(x, y)[2] in CURRENTS
                folder = g.map_folder()
                n, why = walk(g, part[:cut])
                if carried and why in ("done", "blocked") and n >= cut - 1:
                    last = None
                    for _ in range(80):
                        g.e.command("wait 8")
                        now = g.player()
                        if (now["x"], now["y"]) == last:
                            break
                        last = (now["x"], now["y"])
                    n, why = cut, "done"
                    if g.map_folder() != folder:  # it carried you off the map: the rest of the path was for the old one
                        return done + n, "stop"
                done += n
                if why != "done":
                    return done, why
                part = part[cut:]
    return done, "done"


def in_the_way(g: Game, a: Area, me: dict, wild: bool = True) -> set:
    """Tiles people and things stand on now. Not your own Pokémon, a wild one, or a tree or rock the Badges let you clear."""
    can = g.can()
    # wild=False: without the wild Pokémon. One in a corridor one tile wide would shut the cave; walking into it is a battle.
    return {(o["x"], o["y"]) for o in g.objects() if o["index"] != me["index"] and o["local"] < 0xFE and (wild or not o["wild"])
            and a.clearable.get((o["x"], o["y"])) not in can} | (live_switches(a) - {(me["x"], me["y"])})


def blocked_by(g: Game, views: dict, arrived, spot: tuple | None) -> str:
    """Who or what shuts the way, and what to do about it, for a reply. "" if the tool can't tell.
    views: {map: (where you stood there, {tile: who stood on it, as numbered in the map's file})}, the latest last."""
    here, (start, people) = next(reversed(views.items()))
    road = shut_by(here, start, set(people), g.can(), arrived)
    if road:
        folder, _, tiles, who, then = road
        # (the last gate alone misled: "come back after Team Aqua's hideout" when the step was Mt. Pyre)
        return f"{who} at {min(tiles)} on {folder}. {then} The quest log's next step: {next_step(g)}"
    for folder, (start, people) in reversed(views.items()):
        a, taken = area(folder), set(people)
        clear = plan(folder, start, set(), g.can(), arrived)
        if clear is None or clear == plan(folder, start, taken, g.can(), arrived):
            continue  # nobody on this map turns the way aside
        came = a.reach(start[:2], start[2], start[3], set(), can=g.can())
        if clear:
            goal = next((e[0] for e in a.ways_out(came, g.can()) if (e[0][0], e[0][1], e[1], e[2]) == clear), None)
        else:
            goal = spot and (a.beside(came, spot) or (None,))[0]
        path = [spot] if spot and not clear else []
        while goal:
            path.append(goal[:2])
            goal = came[goal][0]
        on_it = [tile for tile in reversed(path) if tile in taken and tile != start[:2]]
        if not on_it:
            continue
        x, y = next((t for t in on_it if plan(folder, start, taken - {t}, g.can(), arrived) == clear), on_it[0])
        event = a.json["object_events"][people[x, y] - 1]
        kind = re.sub(r"(_[MF0-9])+$", "", event["graphics_id"].removeprefix("OBJ_EVENT_GFX_"))
        trainer = a.trainers.get(event["script"], "")
        needs = {"CUTTABLE_TREE": "Cut (1st Badge)", "BREAKABLE_ROCK": "Rock Smash (3rd Badge)", "PUSHABLE_BOULDER": "Strength (4th Badge)"}
        if kind == "PUSHABLE_BOULDER" and kind in g.can():
            then = STRENGTH
        elif kind in needs:
            then = f"It needs {needs[kind]}."
        elif trainer and not g.beaten(trainer):
            then = f'Beat them: go(to="{trainer}").'
        else:
            then = f'go(to="{folder} {x},{y}") and `interact`. The quest log\'s next step: {next_step(g)}'
        if "_VAR_" in event["graphics_id"]:  # a picture chosen at run time: Lilycove's rival read "VAR at (27, 7)"
            kind = shows(g, folder, people[x, y] - 1)[0]
        return f"{(trainer or kind).replace('_', ' ')} at ({x}, {y}) on {folder}. {then}"
    return ""


def step_on(g: Game, folder: str, x: int, y: int) -> None:
    """A warp you step onto (Lavaridge Gym's holes, Aqua Hideout's pads) fires only when the step ends with the
    button still held, and a walk lets go as it lands (three runs, Dec 17, stood on Lavaridge's for hours).
    Step off, then back on holding the button."""
    for letter, (dx, dy, _) in STEPS.items():
        walk(g, {"U": "D", "D": "U", "L": "R", "R": "L"}[letter])
        me = g.player()
        if g.map_folder() != folder:
            return
        if (me["x"], me["y"]) == (x - dx, y - dy):
            g.e.command(f"press {BUTTON[letter]} 24 30")
            return


# Warps that fire only when you push on while standing on them, and which way (metatile_behavior.c's Is*ArrowWarp). Two
# have names of their own: without them `go` and `heal` stood on Shoal Cave's way out, "going round in a loop" (TLS-028).
ARROWS = {"MB_NORTH_ARROW_WARP": "U", "MB_STAIRS_OUTSIDE_ABANDONED_SHIP": "U", "MB_SOUTH_ARROW_WARP": "D",
          "MB_WATER_SOUTH_ARROW_WARP": "D", "MB_SHOAL_CAVE_ENTRANCE": "D", "MB_EAST_ARROW_WARP": "R", "MB_WEST_ARROW_WARP": "L"}


def walk_xy(g: Game, x: int, y: int, level: int = 0) -> tuple[str, bool]:
    """Walk to a tile of this map, or beside it if it can't be stood on, or as near as the map allows.
    level: the level of what stands there, if something does: you can be under it, on the same tile, and not there.
    Returns how the walk ended (done, or what stopped it) and whether it got there."""
    a, avoid, why, exact = area(g.map_folder()), set(), "done", True
    for _ in range(12):
        me = g.player()
        if (me["x"], me["y"]) == (x, y) and same_level(me["elevation"], level):
            # An exit mat (the way out of most buildings) only works when you push against the wall behind it.
            if a.tile(x, y)[2] in ARROWS:
                walk(g, ARROWS[a.tile(x, y)[2]])
            break
        steps, face, exact = a.route((me["x"], me["y"]), me["elevation"], (x, y), me["surfing"],
                                     in_the_way(g, a, me) - (live_switches(a) & {(x, y)}), avoid, g.can(), level)  # (a switch asked for by name is stepped on)
        if not exact and any(o["wild"] for o in g.objects()):  # a wild Pokémon shuts the only way: into it
            through = a.route((me["x"], me["y"]), me["elevation"], (x, y), me["surfing"],
                              in_the_way(g, a, me, wild=False) - (live_switches(a) & {(x, y)}), avoid, g.can(), level)
            if through[2]:
                steps, face, exact = through
        if not steps:
            if face:
                g.e.command(f"press {BUTTON[face]} 2 10")
            break
        done, why = follow(g, steps)
        if why == "blocked":
            at = g.player()
            avoid.add((at["x"], at["y"], steps[done].upper()))  # the game refused this step: plan around it
        elif why != "done":
            break
    return why, exact


def walk_to(name: str, x: int, y: int) -> str:
    """Walk (running, if you have the shoes) to a tile on this map, by the shortest way the map allows.
    Prefer `go`, which takes a name and crosses maps; this is for an exact tile (an item ball, a patch of grass).
    If the tile is a person, a sign or a counter, you stop next to it, facing it: then call `interact`.
    Where one push of one Strength boulder opens the way, it pushes it; a harder one it names.
    The walk stops early when something happens (a wild Pokémon, a trainer who sees you, a cutscene);
    the reply says what, and what the game now waits for."""
    g = game(name)
    if not ready(g):
        return report(g, *g.advance())
    a, me, can = area(g.map_folder()), g.player(), g.can()
    bike = ("MACH_BIKE" not in can and not a.route((me["x"], me["y"]), me["elevation"], (x, y), me["surfing"], in_the_way(g, a, me), set(), can)[2]
            and a.route((me["x"], me["y"]), me["elevation"], (x, y), me["surfing"], in_the_way(g, a, me), set(), can | {"MACH_BIKE"})[2])
    _, exact = walk_xy(g, x, y)
    note = ""
    if not exact and "PUSHABLE_BOULDER" in g.can() and free(g):
        note, exact = through_boulders(g, x, y)
    if not exact and not note:
        note = (f"({x}, {y}) can't be reached: {need_bike(g)} You went as near as the map allows.\n" if bike else
                f"({x}, {y}) can't be reached from where you were (water, a ledge, a tree, another level): you went as near as the map allows.\n")
    return note + report(g, *g.advance())


def steps(name: str, path: str) -> str:
    """Walk exact steps, one letter per tile: U D L R (e.g. "UUR"). For what `go` and walk_to can't plan:
    a puzzle, a push against something, a step toward a wild Pokémon.
    Stops early like walk_to, and says how many steps were taken."""
    g = game(name)
    path = path.upper().replace(" ", "")
    if not path or re.search("[^UDLR]", path) or len(path) > 200:
        raise gba.ToolError("path is 1 to 200 letters out of U D L R.")
    if g.in_battle() or g.locked() or g.screen() != "CB2_Overworld":
        return report(g, *g.advance())
    done, why = walk(g, path)
    note = "" if why == "done" else f"Took {done} of {len(path)} steps ({'something blocks the next one' if why == 'blocked' else 'something happened'}).\n"
    return note + report(g, *g.advance())
