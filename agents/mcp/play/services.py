"""What towns offer: the tools `buy` (shops), `heal` (Pokémon Centers and the League's hall), `save` and `fly`.
Needs common, maps, menus, walking, replies, travel (go) and Game."""

import json
import re
import struct
import time
from functools import lru_cache

from .common import FIELD_BADGE, FLAG_IDS, ITEM_IDS, ITEM_NAMES, REPO, item_text, source, squash
from .maps import LEAGUE, LEAGUE_HALL, OUTDOORS, Area, area, centers, is_center, journey, nearest
from .game import game
from .replies import report
from .menus import party_pick, start_menu
from .walking import back_to_the_map, free, in_the_way, ready, walk_xy

gba = None  # mcp_server, set by play_tools.register()


TM_CLERK = {name.replace("_", "") for name in re.findall(r"ITEM_(\w+)", source("data/scripts/tm_shop.inc"))}  # what the Marts' second clerk can have
# The towns you can fly to: Littleroot to Ever Grande, MAPSEC 0 to 15. Each has its FLAG_VISITED_ flag, named after it.
# FLY in the party menu's list: MENU_FIELD_MOVES + FIELD_MOVE_FLY.
# From the JSON, not the header made from it: the server must start in a fresh clone, before the first build.
TOWNS = [m["id"].removeprefix("MAPSEC_") for m in json.loads(source("src/data/region_map/region_map_sections.json"))["map_sections"][:16]]
FLY_ACTION = (re.findall(r"MENU_\w+", re.search(r"enum\s*\{\s*(MENU_SUMMARY,.*?)\};", source("src/party_menu.c"), re.S)[1]).index("MENU_FIELD_MOVES")
              + re.findall(r"^\s+(FIELD_MOVE_\w+)", source("include/constants/field_move.h"), re.M).index("FIELD_MOVE_FLY"))
# Where actions[8] begins in struct PartyMenuInternal: two pointers and a word of bits, then the bytes before it
# (arrays and single ones: the hack has added both).
_BEFORE_ACTIONS = re.search(r"struct PartyMenuInternal\s*\{(.*?)u8 actions\[", source("src/party_menu.c"), re.S)[1]
ACTIONS_AT = (12 + sum(map(int, re.findall(r"\b(?:u8|bool8) \w+\[(\d+)\];", _BEFORE_ACTIONS)))
              + len(re.findall(r"\b(?:u8|bool8) \w+;", _BEFORE_ACTIONS)))


def plain(name: str) -> str:
    """An item's name as two spellings of it are compared: "Poké Ball" and "POKE_BALL" are "POKEBALL"."""
    return re.sub("[^A-Z0-9]", "", name.upper().replace("É", "E"))


def shop_clerks(a: Area) -> dict[int, list[str]]:
    """{number in the map's file: what they sell, as the script names it} of everyone on this map who keeps a shop: the
    Marts' clerks and the League's, and those a script has sell things without looking like one (Lilycove's Department
    Store, Lavaridge's herb shop, Slateport's energy stall: `buy` said there was no clerk)."""
    path = f"data/maps/{a.folder}/scripts.inc"
    script = (source(path) if (REPO / path).exists() else "") + source("data/scripts/tm_shop.inc")
    blocks = dict(re.findall(r"^(\w+)::?.*\n((?:(?!\w+::?).*\n)*)", script, re.M))
    clerks = {}
    for n, o in enumerate(a.json.get("object_events", []), 1):
        sells = re.search(r"^\tpokemart (\w+)", blocks.get(o["script"], ""), re.M)
        # (not Oldale's clerk in the street, who only hands out a Potion)
        if sells or "MART_EMPLOYEE" in o["graphics_id"] and "MartEmployee" not in o["script"]:
            clerks[n] = re.findall(r"ITEM_(\w+)", blocks.get(sells[1], "")) if sells else []
    return clerks


@lru_cache(maxsize=None)
def shops() -> dict[str, set[str]]:
    """{map: the plain names of all that is ever sold on it} for every map with a shop: each list its script can show
    (a Mart's grows with the story), and the TM clerk's."""
    found = {}
    for folder in journey():
        clerks = shop_clerks(area(folder))
        if clerks:
            path = f"data/maps/{folder}/scripts.inc"
            script = source(path) if (REPO / path).exists() else ""
            lists = re.findall(r"^\tpokemart (\w+)", script, re.M)
            listed = [i for label in lists for block in re.findall(rf"^{label}::?.*\n((?:\t\.2byte.*\n)+)", script, re.M)
                      for i in re.findall(r"ITEM_(\w+)", block)]
            stock = {plain(i) for i in listed + [i for theirs in clerks.values() for i in theirs]}
            if stock:  # (the Cycling Road's gates have a "mart employee" who sells nothing)
                found[folder] = stock
    return found


def shop_for(g, item: str, names: set[str]) -> str:
    """For `buy` away from a counter: the map of this town's shop that sells `item`, a Mart before others. Where the town
    has none, a ToolError that names the nearest."""
    folder = g.map_folder()
    if folder != LEAGUE_HALL and (folder in LEAGUE or re.fullmatch(r"EverGrandeCity_Hall\d", folder)):
        raise gba.ToolError("There is no shop past the League's door.")
    anything = names & {"", "?"}
    machines = bool(names & {"TM", "TMS"})
    selling = {f for f, stock in shops().items()
               if (anything or names & stock or machines and any(i.startswith("TM") for i in stock))
               and (f != LEAGUE_HALL or hall_open(g))}
    town = folder.split("_")[0]
    mine = sorted((f for f in selling if f.split("_")[0] == town), key=lambda f: (not f.endswith("_Mart"), f != folder, f))
    if mine:
        return mine[0]
    what = f"No shop in {town_name(folder)} sells {item}." if any(f.split("_")[0] == town for f in shops()) else f"{town_name(folder)} has no shop."
    me = g.player()
    start, arrived = (me["x"], me["y"], me["elevation"], me["surfing"]), lambda b, came: b.folder in selling
    # (else as the crow goes: from Dewford only Mr. Briney's boat leads to a Mart, and no plan knows the boat)
    there = (nearest(folder, start, set(), g.can(), set(flyable(g)), arrived)[0] or
             nearest(folder, start, set(), g.can() | {"CUTTABLE_TREE", "BREAKABLE_ROCK", "SURF", "DIVE", "WATERFALL"}, set(), arrived)[0])
    raise gba.ToolError(f'{what} The nearest: go(to="{there}"), then `buy`.' if there else f"{what} No shop sells it.")


def buy(name: str, item: str, quantity: int = 1):
    """Buy from a shop: a Poké Mart, the Pokémon League's hall, Lilycove's Department Store, Lavaridge's herb shop,
    Slateport's stalls. Walks to the town's shop if you are not in it, asks to BUY, picks the item and the number,
    pays, and leaves the counter. item "?" lists what this shop sells and the prices.
    item: a name as the list shows it ("POTION", "POKE_BALL", "TM05"). Money is in `state`."""
    g = game(name)
    if not ready(g):
        return report(g, *g.advance())
    want = plain(re.sub(r"^(TM_?\d+)\b.*", r"\1", item.strip().upper()))  # ("TM05 Mud Shot": the number)
    machine, note = bool(re.fullmatch(r"TM\d+", want)), ""
    if machine:  # sold once: "Bought 0 TM12 for ¥0" read as a clerk that does not work
        held = next((i for items in g.bag().values() for i, _ in items if plain(ITEM_NAMES.get(i, "")) == want), None)
        if held is not None:
            return f"Nothing bought: you already have {item_text(held)}, and a TM is never used up (`use_item`)." + g.poll()
        if quantity > 1:
            quantity, note = 1, " One is all there is to buy: a TM is never used up."
    # Who has it on their list (a Department Store's floor has two counters; a script names a TM by its move)
    names = {want} | {"TM" + plain(item_text(i).partition(" ")[2]) for n, i in ITEM_IDS.items() if plain(n) == want and re.match(r"TM\d", n)}
    a = area(g.map_folder())
    entries = a.json.get("object_events", [])
    shown = {o["local"]: o for o in g.objects() if o["here"]}
    # In a building, the whole room: the League's clerk is off screen from its door. Outdoors, a stall in view, or the one that sells it.
    clerks = {n: stock for n, stock in shop_clerks(a).items()
              if n in shown or (a.json.get("map_type") == "MAP_TYPE_INDOOR" or names & set(map(plain, stock)))
              and not (entries[n - 1]["flag"] in FLAG_IDS and g.flag(FLAG_IDS[entries[n - 1]["flag"]]))}
    # The second clerk in most Marts sells TMs and evolution stones; `buy` only ever spoke to the first (Dec 22).
    tms = [n for n in clerks if "TMClerk" in entries[n - 1]["script"]]
    special = want in ("TM", "TMS") or want in TM_CLERK
    sellers = [n for n, stock in clerks.items() if names & set(map(plain, stock))]
    clerk = (sellers or (tms if special and tms else [n for n in clerks if n not in tms] or list(clerks)) or [None])[0]
    if clerk is None:
        from .travel import go  # (as in `heal`)
        shop = shop_for(g, item.strip(), names)
        if shop == g.map_folder():
            raise gba.ToolError(f"No clerk is at the counter on {shop} now.")
        reply = go(name, shop)
        if not free(g) or g.map_folder() != shop:  # a fight, a question or the clock on the way
            return reply.replace("Call `go` again.", "Call `buy` again.")
        done = buy(name, item, quantity)
        return [f"(Walked to {shop}.)\n" + done[0], *done[1:]] if isinstance(done, list) else f"(Walked to {shop}.)\n{done}"
    at = shown.get(clerk) or entries[clerk - 1]
    walk_xy(g, at["x"], at["y"])
    g.e.command("press A 4 12")
    why, said = g.advance()
    if "Shop" not in why:
        return report(g, why, said)
    g.e.command("press A 4 20")  # BUY
    if not g.wait_for("Task_BuyMenu"):
        return ["The shop's list didn't open. Work it with `keys`." + g.poll(), g.e.screenshot(2)]
    mart = g.at["sMartInfo"]
    count = struct.unpack("<H", g.e.read(mart + 12, 2))[0]
    stock = struct.unpack(f"<{count}H", g.e.read(g.u32(mart + 8), 2 * count))
    info, size = g.at["gItemsInfo"] - gba.ROM_START, g.item_size
    prices = {i: struct.unpack_from("<I", g.e.rom, info + i * size)[0] for i in stock}
    row = next((n for n, i in enumerate(stock) if want and ITEM_NAMES.get(i, "").replace("_", "") == want), None)
    g.e.command("wait 40")  # the list fades in, and takes no buttons until it has
    g.snap(f"shop:{g.map_folder()}:{clerk}", f"The shop in {g.map_folder()}", show=not any(k.startswith("shop:") for k in g.seen))
    learners = {i: g.tm_learners(i) for i in stock}  # the screen shows their icons; two players paid for a TM for nobody

    def ware(i: int) -> str:
        who = learners[i]
        if who is None:
            return f"{item_text(i)} ¥{prices[i]}"
        everyone = len(who) == sum(not m["egg"] for m in g.party()) > 1
        return f"{item_text(i)} ¥{prices[i]} ({'all' if everyone else ', '.join(dict.fromkeys(who)) or 'nobody'})"

    result = ""
    if row is None or quantity < 1 or prices[stock[row]] * quantity > g.money():
        why_not = "not sold here." if row is None or quantity < 1 else f"it costs ¥{prices[stock[row]] * quantity} and you have ¥{g.money()}."
        result = "" if item.strip().upper() in ("?", "TM", "TMS", "TM?") else f"Can't buy {quantity} {item}: {why_not}\n"
        result += "This clerk sells: " + ", ".join(map(ware, stock)) + f". You have ¥{g.money()}."
        if any(who is not None for who in learners.values()):
            result += " In brackets: who in your party can learn the TM."
        if tms and clerk not in tms:
            result += " A second clerk here sells TMs, evolution stones and other special items: item=\"TM\" lists those."
        for other in [s for n, s in clerks.items() if n != clerk and n not in tms and s]:
            result += f" Another clerk here sells: {', '.join(other[:12])}{'…' if len(other) > 12 else ''} (ask by name)."
    else:
        before = sum(n for items in g.bag().values() for i, n in items if i == stock[row])
        # The cursor's own row says when it is there: the shop's page drops presses while it draws and just after it opens
        # (Dec 24: counted presses bought Ultra Balls for Hyper Potions in 8 runs).
        for _ in range(3 * len(stock) + 10):
            if (at_row := g.list_row()) == row:
                break
            g.e.command(f"press {'DOWN' if at_row < row else 'UP'} 4 10")
        else:
            back_to_the_map(g)
            return f"The cursor didn't get to {item} in the shop's list; nothing was bought. Try again, or work the list with `keys`.\n" + report(g, *g.advance())
        for _ in range(4):
            g.e.command("press A 4 12")
            if not g.wait_for("Task_BuyMenu$|Task_BuyMenu ", 6):  # (a press that was lost leaves the list open)
                break
        if g.wait_for("Task_BuyHowManyDialogueHandleInput"):
            for button, times in (("RIGHT", (quantity - 1) // 10), ("UP", (quantity - 1) % 10)):
                for _ in range(times):
                    g.e.command(f"press {button} 3 7")
            g.e.command("press A 4 12")
        for _ in range(8):  # "That will be ¥…": Yes. "Here you are": A. Perhaps a free Premier Ball: A.
            if g.wait_for("Task_BuyMenu$|Task_BuyMenu ", 40):
                break
            g.e.command("press A 4 12")
        got = sum(n for items in g.bag().values() for i, n in items if i == stock[row]) - before
        result = (f"Bought {got} {ITEM_NAMES.get(stock[row])} for ¥{got * prices[stock[row]]}. You have ¥{g.money()} left.{note}" if got else
                  f"Nothing bought: the shop would not sell {item_text(stock[row])} (yours already, in the bag or the PC, or no room for it). You have ¥{g.money()}.")
        if got and learners[stock[row]] == []:
            result += f" Nobody in your party can learn {item_text(stock[row])}."
    back_to_the_map(g)
    why, more = g.advance()
    return result + "\n" + report(g, why, [])


def town_name(folder: str) -> str:
    """"FallarborTown_PokemonCenter_1F" as "Fallarbor Town"."""
    return re.sub(r"(?<=[a-z])(?=[A-Z])", " ", folder.split("_")[0])


def center_name(folder: str) -> str:
    """A nurse's map for a reply: "the Pokémon Center in Fallarbor Town"."""
    return "the Pokémon League's hall" if folder == LEAGUE_HALL else f"the Pokémon Center in {town_name(folder)}"


def hall_open(g) -> bool:
    """Can the Pokémon League's hall be walked into freely? Until your rival is beaten they stand before its door and
    fight whoever comes (FLAG_HIDE_EVER_GRANDE_CITY_RIVAL)."""
    return g.map_folder() in LEAGUE or g.flag(FLAG_IDS["FLAG_HIDE_EVER_GRANDE_CITY_RIVAL"])


def flyable(g) -> dict[str, str]:
    """{Pokémon Center: its town} that `fly` can take you to now (the 3rd Badge, a town visited)."""
    towns = {squash(town) + "pokemoncenter1f": town for i, town in enumerate(TOWNS)
             if g.badge(FIELD_BADGE["FLY"]) and g.flag(FLAG_IDS["FLAG_VISITED_" + town])}
    return {f: towns[squash(f)] for f in journey() if squash(f) in towns}


def nearest_centers(g, only: set | None = None) -> list[tuple[str, str]]:
    """Where to heal from here, the best first, as (map, the town to `fly` to, or "" to walk): maps.centers, with the
    Badges, the people in the way, the towns visited and the rival before the League's door of the game as it is.
    only: rank these alone."""
    me, folder = g.player(), g.map_folder()
    towns = flyable(g)
    ranked = centers(folder, (me["x"], me["y"], me["elevation"], me["surfing"]), in_the_way(g, area(folder), me, wild=False), g.can(), set(towns),
                     hall_open(g), only)
    return [(center, towns[center] if flies else "") for center, flies in ranked]


def shut_at(reply) -> tuple | None:
    """(who or what, the map) that a reply of `go` says shuts the way, or None."""
    found = re.search(r"(?:No way to|blocks the way to) [^:\n]*: (.*?) on (\w+)\.", str(reply))
    return found and found.groups()


def heal(name: str) -> str:
    """Go to a Pokémon Center, have the nurse heal your party, and save the game. The Center is the one with the
    shortest way there and back to where you are, on foot or by `fly`; the reply names its town. The Pokémon
    League's hall counts as one: it has a nurse."""
    from .travel import go  # here, not at the top: `go` heals on the way, so the two modules call each other
    g = game(name)
    if re.fullmatch(r"EverGrandeCity_(\w+Room|Hall\d)", g.map_folder()):
        # Nothing is pressed for a refusal: the ending after the last win played on inside it (TLS-049).
        if g.in_battle() or g.locked() or g.screen() != "CB2_Overworld":
            return "No heal here now: a scene or a battle is running. " + report(g, "busy", [])
        # Flying and Water (Dec 18) looked for a way out between two of the Elite Four and filed the shut doors as a bug.
        return ("Inside the League the doors behind you stay shut until you win or lose: there is no Pokémon Center between rooms. "
                "Heal from the bag with `use_item` (Potions, Revives, Full Heals), then walk on with `go`. With nothing left to heal with, "
                "walk on all the same: a loss puts you back at Ever Grande's Pokémon Center, healed, and the League starts over.\n" + report(g, "free", []))
    flew = ""  # for the reply: a player who flew is no longer where the trip was
    for place in ("Pokemon Center", "nurse"):
        if not is_center(g.map_folder()) or place == "nurse":
            was, g.healing = getattr(g, "healing", False), True
            try:
                reply = chosen = go(name, place)
            finally:
                g.healing = was
            if "(Flew to " in str(reply):
                flew = " You flew there."
            # The one chosen can be behind people the story has not moved yet (Fortree's, past the lookouts on Route
            # 119: a run with three fainted Pokémon was ended as stuck there): try the ones visited, each time the one
            # with the shortest way there and back among those left.
            visited = [m for m in reversed(g.status.get("maps", [])) if m.endswith("PokemonCenter_1F")]
            if place != "Pokemon Center" or not free(g) or is_center(g.map_folder()):
                visited = []
            while visited and free(g) and not is_center(g.map_folder()) and time.monotonic() <= g.deadline:
                ranked = nearest_centers(g, set(visited))
                known = ranked[0][0] if ranked else visited[0]  # (none found: the newest visited)
                visited.remove(known)
                g.healing = True
                try:
                    reply = go(name, known)
                finally:
                    g.healing = was
                if "(Flew to " in str(reply):
                    flew = " You flew there."
                if shut_at(reply) and shut_at(reply) == shut_at(chosen):
                    break  # the same one shuts this way too: the others are behind them as well
            if not free(g) or not is_center(g.map_folder()):
                if shut_at(reply):  # why the chosen Center is out of reach, not the last one tried (TLS-036)
                    reply = chosen.split("\nYou can move.")[0] + "\n" + report(g, *g.advance())
                return reply.replace("Call `go` again.", "Call `heal` again.")  # (the walk there was cut for time)
    g.e.command("press A 4 12")
    why, said = g.advance()
    if "YesNo" in why:
        g.e.command("press A 4 12")
        why, more = g.advance()
        said += more
    healed = any("restored" in t for t in said)
    if healed and why == "free":
        save(name)
        where = ("by the nurse in the Pokémon League's hall and saved" if g.map_folder() == LEAGUE_HALL
                 else f"at the Pokémon Center and saved, in {town_name(g.map_folder())}")
        return f"Healed {where}.{flew} " + report(g, "free", [])
    return report(g, why, said)


def save(name: str) -> str:
    """Save the game with START > SAVE, answering Yes. Do it at every Pokémon Center."""
    g = game(name)
    if not ready(g):
        return report(g, *g.advance())
    if not start_menu(g, 5):
        return report(g, *g.advance())
    said = []
    for _ in range(12):
        why, more = g.advance()
        said += more
        if not why.startswith("menu"):
            break
        g.e.command("press A 4 30")  # Yes: save; Yes: over the old save. (The menu closes itself when the save is written.)
    return report(g, why, said)


def fly(name: str, to: str):
    """Fly to a town or city you have been to: START > POKéMON > FLY > the town, in one call. Needs the 3rd
    Badge (in this hack no Pokémon has to know FLY) and works outdoors only. to: a town's name ("Slateport",
    "EVER GRANDE CITY"). A wrong name lists the places you can fly to."""
    g = game(name)
    if not ready(g):
        return report(g, *g.advance())
    want = squash(to)
    can = [i for i, town in enumerate(TOWNS) if g.flag(FLAG_IDS["FLAG_VISITED_" + town])]
    town = next((i for i in can if want and squash(TOWNS[i]).startswith(want)), None)
    if not g.badge(FIELD_BADGE["FLY"]):
        raise gba.ToolError("Flying needs the 3rd Badge (DYNAMO, from WATTSON in Mauville City).")
    if town is None:
        raise gba.ToolError(f"You can't fly to {to}. You can fly to: " + ", ".join(TOWNS[i].replace("_", " ") for i in can) + ".")
    if area(g.map_folder()).json.get("map_type") not in OUTDOORS:
        raise gba.ToolError("You can only fly from outdoors. `go` outside first.")
    if not start_menu(g, 1):
        return ["The party screen didn't open. Work it with `keys`; B goes back." + g.poll(), g.e.screenshot(2)]
    for slot in range(1, len(g.party()) + 1):  # an Egg's little menu has no FLY: try the next Pokémon
        party_pick(g, slot)
        inner = g.u32(g.at["sPartyMenuInternal"])
        actions = list(g.e.read(inner + ACTIONS_AT, g.u8(inner + ACTIONS_AT + 8)))  # actions[8], numActions
        if FLY_ACTION in actions:
            break
        g.e.command("press B 4 20")
    else:
        back_to_the_map(g)
        raise gba.ToolError("No Pokémon's menu offered FLY.")
    for _ in range(len(actions)):
        if struct.unpack("b", g.e.read(g.at["sMenu"] + 2, 1))[0] == actions.index(FLY_ACTION):  # sMenu.cursorPos
            break
        g.e.command("press DOWN 3 8")
    g.e.command("press A 4 20")
    opened = g.wait_for("CB2_FlyMap", 600)
    if opened:
        g.snap("screen:fly-map", "The town map to fly", show=True, settle=30)
    if not opened:
        return ["The town map didn't open. Work it with `keys`; B goes back." + g.poll(), g.e.screenshot(2)]
    g.e.command("wait 30")
    x, y, width, height = g.e.rom[g.at["gRegionMapEntries"] - gba.ROM_START + 8 * town:][:4]  # RegionMapLocation
    for _ in range(80):
        region = g.u32(g.at["sRegionMap"])
        section, = struct.unpack("<H", g.e.read(region, 2))
        if section == town:
            break
        cx, cy = struct.unpack("<HH", g.e.read(region + 0x54, 4))  # cursorPosX, cursorPosY: 1 and 2 past the map's x, y
        dx, dy = x + 1 - cx, y + 2 - cy
        g.e.command(f"press {'RIGHT' if dx > 0 else 'LEFT' if dx < 0 else 'DOWN' if dy > 0 else 'UP'} 2 14")
    else:
        back_to_the_map(g)
        raise gba.ToolError(f"The cursor didn't reach {to} on the town map.")
    g.e.command("press A 4 20")
    why, said = g.advance()
    said = [t for t in said if not t.startswith("Do what with")]  # the party screen's own line, gone with the screen (TLS-048)
    return (f"You flew to {TOWNS[town].replace('_', ' ')}.\n" if g.map_folder().upper().startswith(TOWNS[town].replace("_", "")) else "") + report(g, why, said)
