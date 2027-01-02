"""The tools `go` and `sweep`: trips across maps to a place or a person, clearing the trainers and item balls on the way
and healing when the party is worn out.
Needs common, maps, rooms, walking, battles, replies, story, team (lead), talking (interact), services (heal) and Game."""

import difflib
import os
import re
import struct
import time

from .common import BOSS, BUTTON, FIELD_BADGE, FLAG_IDS, MENTOR, STEPS, TRAINER_IDS, squash
from .maps import GYM_DOORS, LEAGUE, LEAGUE_HALL, OUTDOORS, STEP_ON_WARPS, WALLS, area, flies_first, is_center, journey, plan, same_level, storm, walked
from . import rooms
from .game import Game, game
from .story import (mentor_center, next_step, prop, rematch, rival_name, rival_now, rival_spot, shows, trial, way)
from .replies import mega_slot, report
from .walking import (back_to_the_map, blocked_by, boulders, carried_on, folder_now, follow, free, in_the_way, need_bike, needed, plain_push,
    pressed_ice, push, pushed_note, ready, search, sootopolis, step_on, switch_order, walk, walk_xy)
from .battles import settle, tell
from .services import center_name, fly, flyable, hall_open, heal, nearest_centers
from .team import lead
from .talking import interact

gba = None  # mcp_server, set by play_tools.register()
TIME_UP = "This call's time is up: call it again."

ASK_STORM = ('Ask for one: go(to="Route119_WeatherInstitute_2F"), go(to="WeatherScientist") and `interact`: '
             "he names where it is, and it stays there until its legendary is met (with both of them met there are no more).")
CAVE = re.compile(r"(?:Underwater_)?(Terra|Marine)Cave")  # a storm's cave: Terra on land, Marine at sea


def present(g: Game, folder: str, o: dict) -> bool:
    """Whether this entry of a map's file stands there now: not hidden by its flag; in a storm's cave, only during its storm."""
    cave = CAVE.match(folder)
    if cave and not (storm(g) and storm(g)[3] == (cave[1] == "Marine")):
        return False
    return not (o["flag"] in FLAG_IDS and g.flag(FLAG_IDS[o["flag"]]))


def need_storm(g: Game, folders: set) -> None:
    """A trip into a storm's cave from outside, while no storm opens it: say so (30 games "in a loop" from Route 118)."""
    caves = [CAVE.match(f) for f in folders]
    if not all(caves) or CAVE.match(g.map_folder()):
        return
    name, up = f"{caves[0][1]} Cave", storm(g)
    if not up:
        raise gba.ToolError(f"No storm is up now, so {name} is shut. {ASK_STORM}")
    if not any(up[3] == (cave[1] == "Marine") for cave in caves):
        raise gba.ToolError(f"{name} is shut: the storm up now is {'at sea' if up[3] else 'on land'} ({up[0]}), which opens "
                            f"{'Marine' if up[3] else 'Terra'} Cave. go(to=\"storm\") walks to it.")


def villain(g: Game, who: str) -> tuple:
    """ARCHIE or MAXIE where the story has them now. By name alone `go` took the first map's, the storm cave's (40 games)."""
    sea = who == "ARCHIE"
    for folder, now in (("MtChimney", g.flag(0xCF) and not g.flag(0x8B)),  # met at Meteor Falls; not beaten on the mountain
                        ("MtPyre_Summit", g.badges() >= 6 and not g.flag(0xD4)),
                        ("MagmaHideout_4F", not sea and g.flag(0xD4) and not g.flag(0x6F)),
                        ("SlateportCity_Harbor", sea and g.flag(0x6F) and not g.flag(0x61)),
                        # (VAR_MOSSDEEP_CITY_STATE and HM Dive, not FLAG_DEFEATED_MAGMA_SPACE_CENTER: the rival's call soon
                        # after clears that flag again, and Archie was "not out now" in his own cave, TLS-053)
                        ("MossdeepCity_SpaceCenter_2F", not sea and g.badges() == 7
                         and struct.unpack("<H", g.e.read(g.save1() + g.vars_at + 2 * 0x5D, 2))[0] < 3),
                        ("SeafloorCavern_Room9", sea and g.badges() == 7 and g.flag(0x7B) and not g.flag(0x81)),
                        ("SootopolisCity", True), ("MarineCave_End" if sea else "TerraCave_End", True)):
        if not now:
            continue
        a = area(folder)
        n, o = next((n, o) for n, o in enumerate(a.json["object_events"]) if o["graphics_id"].endswith("_" + who))
        label = a.trainers.get(o["script"], who)
        if folder == "SeafloorCavern_Room9":  # nobody stands there until you walk into the scene's tile
            return "tile", folder, (17, 42), f"{who}'s scene at the end of the Seafloor Cavern"
        if folder == "SlateportCity_Harbor":  # he comes out as the scene starts
            return "maps", {folder}, who
        if present(g, folder, o) and not (CAVE.match(folder) and g.beaten(label)):
            return "person", folder, n, label
    raise gba.ToolError(f"{who.title()} is not out now. The quest log's next step: {next_step(g)}")


def met(g: Game, label: str, number: int) -> str:
    """Beside someone at the end of a trip, unless the story has them elsewhere (Wattson before New Mauville is done,
    Capt. Stern before the museum: some twenty calls for help, Dec 23)."""
    him = next((o for o in g.objects() if o["here"] and o["local"] == number + 1), None)
    if him:
        me = g.player()
        if abs(him["x"] - me["x"]) + abs(him["y"] - me["y"]) > 2:  # (two: across a counter)
            return f"{label} keeps walking about, near you. `interact` catches up with them.\n"
        again = rematch(g, label)
        boss = label in TRAINER_IDS and BOSS.match(label) and (again or not g.beaten(label))
        slot = mega_slot(g) if boss else ""
        return f"You are beside {label}, facing them.{again or ' `interact` to talk.'}\n" + (f"{slot}\n" if slot else "")
    return f"This is where {label} stands, but nobody is here now: the story has them elsewhere, or not here yet.\n"


def ambush(g: Game, number: int) -> None:
    """A trainer not beaten who walks a beat (the Magma Hideout's grunts) has moved on by the time you are where they
    were (TLS-033): wait on a tile of their way until they see you, or talk to them as they come beside you."""
    him = lambda: next((o for o in g.objects() if o["here"] and o["local"] == number + 1), None)
    if not him():
        return
    walk_xy(g, him()["x"], him()["y"])
    for _ in range(150):  # eight frames each: their round several times over
        if g.locked() or g.in_battle() or not him():
            return
        me, o = g.player(), him()
        beside = next((l for l, (dx, dy, _) in STEPS.items() if (me["x"] + dx, me["y"] + dy) == (o["x"], o["y"])), None)
        if beside:
            g.e.command(f"press {BUTTON[beside]} 2 6")  # a tap turns without a step
            g.e.command("press A 4 12")
        g.e.command("wait 8")


def explores() -> bool:
    """PLAY_TRAVEL=explorer (TLS-055): this player walks, and so meets the trainers on the way, as the players of the
    first round of 54 did. It flies only where the walk would meet none (TLS-070, the owner's word). The flyer skips
    about 40 trainers a game and reaches the last Gyms two levels lower."""
    return os.environ.get("PLAY_TRAVEL") == "explorer"


def left_behind(g: Game, way: list) -> list[str]:
    """The trainers a flight would leave behind that walking `way` (maps.walked) meets: not beaten, there now and to be
    walked up to from where the way enters their map. Not those up to the first map under the open sky (the flight
    starts there, and `go` clears a map before it leaves it) nor on the map gone to: both are met either way."""
    sky = next((n for n, (folder, _) in enumerate(way) if area(folder).json.get("map_type") in OUTDOORS), len(way))
    left, walked_anyway = [], {folder for folder, _ in way[:sky + 1] + way[-1:]}
    for folder, place in way[sky + 1:]:
        a = area(folder)
        if folder in walked_anyway:
            continue
        came = a.reach(place[:2], place[2], place[3], can=g.can())
        left += [a.trainers[o["script"]] for o in a.json["object_events"]
                 if o["script"] in a.trainers and not BOSS.match(a.trainers[o["script"]]) and not g.beaten(a.trainers[o["script"]])
                 and present(g, folder, o) and a.beside(came, (o["x"], o["y"])) is not None]
    return left


def far_town(g: Game, wanted: set) -> str:
    """The town to fly to first, on the way to one of the maps `wanted`, where that is much shorter than walking; else ""."""
    me, folder = g.player(), g.map_folder()
    towns = flyable(g)
    if not towns or folder in LEAGUE:
        return ""
    start, arrived = (me["x"], me["y"], me["elevation"], me["surfing"]), lambda b, came: b.folder in wanted
    taken = in_the_way(g, area(folder), me, wild=False)
    town = towns.get(flies_first(folder, start, taken, g.can(), set(towns), arrived), "")
    if town and explores() and left_behind(g, walked(folder, start, taken, g.can(), arrived)):
        return ""
    return town


def find(g: Game, to: str):
    """What `go` was asked for: ("person", map, number in the map's file, label) or ("maps", {maps}, label); for a
    Pokémon Center ("maps", {map}, label, the town to `fly` to or "")."""
    want, here = re.sub("^captain", "capt", squash(to)), area(g.map_folder())  # (the game writes "CAPT. STERN")
    want = {"elitefour": "sidney", "theelitefour": "sidney"}.get(want, want)
    tile = re.fullmatch(r"\s*(?:(.*?[A-Za-z].*?)[\s,:]+)?\(?(\d+)\s*,\s*(\d+)\)?\s*", to)
    if tile:  # "12,7" on this map; "FortreeCity 25,8" from anywhere (a hint's tile was read on a shop's floor, TLS-047)
        spot, label = (int(tile[2]), int(tile[3])), f"({tile[2]}, {tile[3]})"
        if not tile[1]:
            if not here.inside(*spot):
                raise gba.ToolError(f"{label} is off this map ({here.folder} is {here.width}x{here.height}). "
                                    f'Name the tile\'s map too: go(to="MapName {tile[2]},{tile[3]}").')
            return "tile", here.folder, spot, label
        folder = next((f for f in journey() if squash(f) == squash(tile[1])), None)
        if not folder:
            raise gba.ToolError(f"No map is called {tile[1]!r}. Write it as `look` does: go(to=\"Route104 {tile[2]},{tile[3]}\").")
        return "tile", folder, spot, f"{label} on {folder}"
    if want in ("wild", "wildpokemon") or want in {squash(n) for n in gba.SPECIES_NAMES.values()}:
        # ...or one that stands on this map (a guardian, a legendary), when no wild one of the name is in view
        if not any(o["wild"] and squash(gba.SPECIES_NAMES.get(o["wild"], "")) == want for o in g.objects()):
            for n, o in enumerate(here.json.get("object_events", [])):
                if ("_VAR_" in o["graphics_id"] and o["script"] != "NULL" and not (o["flag"] in FLAG_IDS and g.flag(FLAG_IDS[o["flag"]]))
                        and squash(shows(g, here.folder, n)[0]) == want):
                    return "person", here.folder, n, shows(g, here.folder, n)[0]
        return "wild", want, to
    if want in ("wallace", "wallacechampion", "champion", "thechampion") and g.badges() >= len(g.badge_flags):
        # the Champion, not the Wallace of the Cave of Origin's scene (six runs were walked there, Dec 19)
        return "maps", {"EverGrandeCity_ChampionsRoom"}, "the Champion's room"  # (the scene starts as you walk in)
    if want == "steven":
        # From the next map over, the name matched his house and two caves: `go` walked to the wrong end of Route 120 (Dec 23)
        for folder in ("GraniteCave_StevensRoom", "Route120", "MossdeepCity_SpaceCenter_2F", "MossdeepCity_StevensHouse"):
            for n, o in enumerate(area(folder).json.get("object_events", [])):
                if o["graphics_id"].endswith("_STEVEN") and not (o["flag"] in FLAG_IDS and g.flag(FLAG_IDS[o["flag"]])):
                    return "person", folder, n, "STEVEN"
    if want in ("storm", "stormcave", "darkpatch", "cavemouth"):
        up = storm(g)
        if not up:
            raise gba.ToolError(f"No storm is up now. {ASK_STORM}")
        route, x, y, sea = up
        return "tile", route, (x, y if sea else y + 1), "the storm's dark patch" if sea else "the storm's cave mouth"
    if want in ("totemden", "thetotemden", "totem"):  # as the quest log and the Leaders name it (TLS-058)
        return "tile", "TotemDen", (9, 6), "the TOTEM DEN"  # before the totem's ring; in through the gap in Route 118's trees
    if want in ("guardian", "trialguardian"):
        site = trial(g)
        if not site:
            raise gba.ToolError("No trial is open now: they open after Badges 3, 5 and 7, one at a time.")
        return "person", site[0], site[2], f"the guardian {site[1].title()}"
    folders = journey()
    me, shown = g.player(), {o["local"] for o in g.objects() if o["here"]}
    if want in ("mart", "shop", "pokemart", "pokmart") and here.folder == LEAGUE_HALL:  # its shop is a counter in the hall, not a building:
        for n, o in enumerate(here.json.get("object_events", [])):  # "Mart" flew seven players to Mossdeep or left them without one (Dec 23)
            if "MART_EMPLOYEE" in o["graphics_id"]:
                return "person", here.folder, n, "the League's shop clerk"
    for exact in (True, False):  # someone on this map: a trainer by name, or a kind of person (nurse, mart employee)
        if not exact and want in ("mart", "gym", "center", "pokemoncenter"):
            break  # the building, not Oldale's "mart employee" in the street (Dragon could not buy a Ball, Dec 18)
        for n, o in enumerate(here.json.get("object_events", [])):
            if abs(o["x"] - me["x"]) <= 6 and abs(o["y"] - me["y"]) <= 4 and n + 1 not in shown:
                continue  # in view by the map file but not there: the story has hidden them (Prof. Birch on Route 103)
            if o["flag"] in FLAG_IDS and g.flag(FLAG_IDS[o["flag"]]):
                continue  # hidden out of view too: Sootopolis's Wallace, so go(WALLACE) walked to the empty spot by the cave (Dec 20)
            trainer, kind = here.trainers.get(o["script"], ""), o["graphics_id"].removeprefix("OBJ_EVENT_GFX_")
            picture = prop(o) or (shows(g, here.folder, n)[0] if "_VAR_" in o["graphics_id"] else "")
            kind = picture or kind  # "rival", "may", "mentor": not "var 0"
            role = o["script"].rpartition("EventScript_")[2]  # who the script says they are: Dock, Briney, Nurse
            if want == "mentor" and MENTOR.search(o["script"]):
                return "person", here.folder, n, "your mentor"
            if want in ("aide", "exchangeaide", "professorsaide", "theprofessorsaide") and o["script"] == "EventScript_ExchangeAide":
                return "person", here.folder, n, "the PROFESSOR's aide"
            if want and (want in (squash(trainer), squash(role)) if exact else want in squash(trainer) or want in squash(kind)):
                return "person", here.folder, n, trainer or picture or (role if squash(role) == want else kind.replace("_", " ").lower())
    met_rival = re.fullmatch(r"(may|brendan|rival)(route103|rustboro|route104|route110|route119|lilycove|evergrande)?(treecko|torchic|mudkip)?", want)
    if met_rival and (met_rival[2] or met_rival[1] in ("rival", rival_name(g).lower())):  # not their house (TLS-034)
        key = met_rival[2] and re.sub(r"(?<=route)|(?<=ever)", "_", met_rival[2]).upper() or rival_now(g)
        if key == "RUSTBORO" and g.flag(FLAG_IDS["FLAG_HIDE_RUSTBORO_CITY_RIVAL"]) and not g.flag(FLAG_IDS["FLAG_HIDE_ROUTE_104_RIVAL"]):
            key = "ROUTE_104"
        if not key:
            raise gba.ToolError(f"{rival_name(g)} waits nowhere now (their house: go(to=\"{rival_name(g).title()}sHouse\")). "
                                f"The quest log's next step: {next_step(g)}")
        return (*rival_spot(key), f"your rival {rival_name(g)}")
    wally = {"wallymauville": ("MauvilleCity", "Wally"), "wallyvr1": ("VictoryRoad_1F", "EntranceWally"), "wallyvr2": ("VictoryRoad_1F", "ExitWally")}
    if want in wally:  # the trainers' names, as the replies and the battles give them
        folder, role = wally[want]
        return "person", folder, next(n for n, o in enumerate(area(folder).json["object_events"]) if o["script"].endswith("_" + role)), "WALLY"
    if want == "mentor":  # not on this map
        center = mentor_center(g)
        if not center:
            raise gba.ToolError("Your mentor waits nowhere now. START > QUESTS says when they will.")
        number = next(n for n, o in enumerate(area(center).json["object_events"]) if MENTOR.search(o["script"]))
        return "person", center, number, "your mentor"
    if want == "nurse":  # none on this map: the nearest Center, not the first map with a nurse in its script (Mossdeep to Dewford, Dec 23)
        return find(g, "Pokemon Center")
    if want in ("center", "pokemoncenter", "pokmoncenter"):  # one of them, chosen here: by the way there and back
        ranked = nearest_centers(g)
        if ranked:  # (none: all of them below, so that the reply says what shuts the way)
            folder, town = ranked[0]
            return "maps", {folder}, center_name(folder), town
    if want in ("archie", "maxie"):
        return villain(g, want.upper())
    town = here.folder.removeprefix("Underwater_").split("_")[0]
    mine = {f for f in folders if f.startswith(f"{town}_Gym")}  # this town's, shut or not: with Sootopolis's door shut
    if want == "gym" and mine:                                 # the nearest open one was another town's
        return "maps", mine, to
    tokens = re.findall(r"[a-z]+|\d+", to.lower())
    hits = [f for f in folders if squash(f) == want]
    if not hits:
        hits = [f for f in folders if tokens and all(t in f.lower() for t in tokens)]
        bare = [t for t in tokens if t not in ("city", "town")]
        if not hits and bare and bare != tokens:  # "Lavaridge City" is a Town
            hits = [f for f in folders if all(t in f.lower() for t in bare)]
        if "underwater" not in want:  # the pocket over a cave is not the cave: `go` stopped there and said it arrived
            hits = [f for f in hits if not f.startswith("Underwater_")] or hits
    if hits:
        maps = set([f for f in hits if "_" not in f] or hits)
        if len(maps) > 1 and all("PokemonLeague" in f for f in maps):
            maps = {LEAGUE_HALL}  # "Pokemon League": with two maps the rival at its door was never met (TLS-040)
        if want in ("mart", "shop", "pokemart", "pokmart") and hall_open(g):
            maps.add(LEAGUE_HALL)  # its counter is a shop, and from Victory Road the nearest one
        return "maps", maps, to
    hidden, cave = None, set()  # someone of the name who isn't there now (Wattson's place in his Gym after Badge 5)
    for by_trainer in (True, False):  # a trainer somewhere else (before someone a script names: WALLACE was found in the Cave
        for folder in folders:        # of Origin, Dec 19), then someone the story names: Dock
            a = area(folder)
            for n, o in enumerate(a.json.get("object_events", [])):
                role = o["script"].rpartition("EventScript_")[2]
                name = a.trainers.get(o["script"], "") if by_trainer else role
                if not want or not (squash(name).startswith(want) if by_trainer else squash(name) == want):
                    continue
                found = "person", folder, n, shows(g, folder, n)[0] if not by_trainer and "_VAR_" in o["graphics_id"] else name
                if present(g, folder, o):
                    return found
                if CAVE.match(folder):
                    cave.add(folder)
                else:
                    hidden = hidden or found
    if hidden:
        return hidden
    if cave:
        need_storm(g, cave)
    names = {squash(n): n for f in folders for n in [f, *area(f).trainers.values()]}
    close = [names[n] for n in difflib.get_close_matches(want, names, 3, 0.7)]
    raise gba.ToolError(f"Nothing is called {to!r}." + (f" Close: {', '.join(close)}." if close else "") +
                        (f" The quest log's next step: {next_step(g)}" if re.search("aqua|magma", want) else "") +
                        " Give a map's name as `look` writes it, \"Pokemon Center\", \"Mart\", \"Gym\", a trainer's name or a kind of person on this map (nurse).")


def go(name: str, to: str, fight: bool = True) -> str:
    """Travel to a place or a person by name, across maps and through doors, the shortest way you can walk
    (and Surf, once you can). This is the normal way to get anywhere.
      a map:      "RustboroCity_Gym", "Route 104", "Petalburg Woods", "Rustboro" (names as `look` shows them)
      the nearest: "Mart", "Gym" (in a town that has a Gym, "Gym" is that one, open or shut)
      "Pokemon Center": the one with the shortest way there and back to where you are; it flies there when that
        is shorter than walking. The Pokémon League's hall counts (its nurse; its counter is a "Mart" too)
      a trainer:  "IVAN" (from `state` or `look`), or your rival ("MAY"): you stop beside them, facing them, or they challenge you first
      a Gym Leader: "WINONA": beaten or not, you stop beside them, and the reply says if a rematch waits
      someone on this map by kind: "nurse", "mentor", "aide" (kinds as `look` lists them). Then `interact`.
      a wild Pokémon you can see: "ZIGZAGOON", or "wild" for the nearest. You walk into it and the battle starts.
        (Wild Pokémon appear in tall grass, caves and water as you walk around in them; `look` lists those in view.)
      "TOTEM DEN": the clearing behind the gap in Route 118's trees, by its west end; "storm": the storm's cave mouth or dark patch
      a tile: "12,7" on this map, "FortreeCity 25,8" from anywhere
    On every map it passes through, the trip beats the trainers left there and picks up the item balls;
    battles are fought as an average player would (one line each in the reply) and a worn-out party is
    healed at a Pokémon Center first. It flies first (from the 3rd Badge) where that is much shorter than the walk (in
    some games only where the walk would meet no trainer you have left to beat); the reply says that it flew.
    A long trip comes back "Still on the way": call `go` again. It hands back to you for what is yours to decide: a boss, a wild
    Pokémon of your type you don't have (each time you meet one, with a Ball in the bag; it says first when one is in view,
    and `go` again walks on), a loss, a question. It knows the maps, not the story: where a
    story event or a missing Badge blocks the road, it says there is no way, and names who stands there if it can.
    A Strength boulder in the way is pushed where one push does it; where it is a puzzle, the boulders are taken off
    that map until it is entered again, and the reply says so.
    Up a muddy slope it rides the Mach Bike and gets off again (without that bike it says where to get it).
    fight=False: only walk, and stop at any battle."""
    g = game(name)
    nested = getattr(g, "sweeping", False)  # called by clear_map: its list of what happened, and it does the telling
    heard: list[str] = g.heard if nested else []
    g.heard = heard
    told = lambda: "" if nested else tell(g, heard)
    if not ready(g):
        stop = settle(name, g, *g.advance(), heard) if fight else report(g, *g.advance())
        if stop:
            return told() + stop
    if not nested and folder_now(g) in LEAGUE:
        # The rooms' doors change as their trainers are beaten and shut again after a loss, but a room's walls were read
        # live only while you stood in it: a long session kept an old room shut and said "No way" from the halls (ten runs,
        # Dec 20; the same spot from a snapshot, in a fresh process, walked on). Forget them and read again.
        area.cache_clear()
        g.refresh()
    target, label, still = find(g, to), to, 0
    if target[0] != "wild":
        need_storm(g, set(target[1]) if target[0] == "maps" else {target[1]})
    flight, flight_note = "", ""  # the town to fly to, as soon as the trip is under the open sky; why, for an explorer
    # A trip to a trainer ends early if they are beaten on the way (they challenged you). One beaten before the call, as a
    # Leader asked for their rematch, is walked to: any other fight on the way ended the trip there, far from the Gym.
    unbeaten = target[0] == "person" and target[3] in TRAINER_IDS and not g.beaten(target[3])
    if target[0] == "tile":
        label = target[3]
    elif target[0] == "maps" and len(target) > 3:
        label, flight = target[2], target[3]
    elif target[0] != "wild" and not nested:  # anywhere else far off (a person, a map): by air first, as a player would
        flight = far_town(g, set(target[1]) if target[0] == "maps" else {target[1]})
        if flight and explores():
            flight_note = ": it leaves no trainer you have not beaten behind"  # (true where there is no way on foot too)
    pressed, been, weighed = set(), {}, set()  # (weighed: the boulders looked at, from where)
    views, arrived, spot = {}, None, None  # (for blocked_by: who stood where on each map of this trip)
    deadline, heals, cleared, halted = g.deadline, 0, set(), {}  # (one deadline for the whole call, trips inside it too)
    def spot_now() -> tuple:
        me = g.player()
        return g.map_folder(), me["x"], me["y"]
    # Where this call began, and how many calls in a row handed this trip back from there (TLS-068).
    began, tried = None if nested else spot_now(), []
    stalled = None
    if not nested:
        stalled, g.stalled = g.stalled, None
    def later(searching: bool = False) -> str:
        """The handback when the call's time is up. The second one running without a step gives the trip up: a plan that
        outlasts the call, or a walk that doesn't get through, comes out the same every time (27 calls on one tile). So
        does the third that ends on one tile: the trip leads back there."""
        here = spot_now()
        at, going = f"{here[0]} ({here[1]}, {here[2]})", ""
        if searching:  # (a room's search goes back to its start by design: it says how far it is instead, TLS-068)
            looked = len(g.unfinished["seen"]) if g.unfinished else 0
            going = f"; the way through this room is being walked out, {looked} places tried so far, and goes on from there" if looked else ""
        elif not nested:
            ends = stalled[1] if stalled and stalled[0] == label else []  # [(where a call ran out, without a step)]
            stood = here == began and not heard
            stuck = stood and ends[-1:] == [(here, True)]
            if stuck or sum(spot == here for spot, _ in ends) >= 2:
                why = f"a step toward ({tried[-1][0]}, {tried[-1][1]}) doesn't get through" if tried else "working out the way took the whole call"
                ran = (f"two calls in a row ran out of time without a step from {at}: {why}" if stuck else
                       f"three calls ran out of time on {at}: the way keeps leading back there")
                return (f"Gave up on the way to {label}: {ran}. "
                        "`look` shows who stands near; go(to=...) a place or a tile closer by first, or `fly` to a town near it.")
            g.stalled = (label, ends + [(here, stood)])
        return f"Still on the way to {label}: this call's time is up. Call `go` again. (Now on {at}{going}.)"
    def searched(number: int, spot: tuple) -> str:
        """The way to someone walked out in the room itself (walking.search), and what is found there."""
        found = search(g, spot)
        if found is None:
            g.pending = {"target": target, "number": number, "spot": spot}
            g.keep_search()
            return told() + later(True) + g.poll()
        if not found:
            return ""
        walk_xy(g, *spot)
        why, said = g.advance()
        return (met(g, label, number) if why == "free" and not said else "") + report(g, why, said)
    # A search of this room that the last call's time cut short goes on first: any step taken before it would undo it.
    cut, g.pending = (None, g.pending) if nested else (g.pending, None)
    if g.unfinished and not nested and not (cut and cut["target"] == target and g.map_folder() == g.unfinished["folder"]
            and (g.player()["x"], g.player()["y"]) == g.unfinished["start"][:2]):
        g.unfinished = None  # asked for something else, or moved since: from the start
    if cut and g.unfinished and free(g):
        pressed.add("searched")
        label = target[3]  # (as the loop below has it: `met` asks by the trainer's name)
        reply = searched(cut["number"], cut["spot"])
        if reply:
            return reply
    def kept(kind: str) -> None:
        """A snapshot of the spot, to try the same call again by hand: the League's "No way" and Victory Road's loop (ten
        runs, Dec 20) showed in no copy made afterwards. states/KIND.ss holds the last one, stops.log every one."""
        if not nested:
            g.e.command(f"savestate {g.e.folder / 'states' / kind}.ss")
            with open(g.e.folder / "stops.log", "a") as log:
                log.write(f"{kind} {g.playtime()} {folder} {me} to={to!r} target={target!r} party={[(m['name'], m['hp']) for m in g.party()]}\n")

    for _ in range(120):
        if time.monotonic() > deadline:
            return told() + later() + g.poll()
        if free(g):
            carried_on(g)
        # A wild Pokémon of your type in view that you don't have: yours to catch. Said once while you stay on its map (the
        # next call goes on past it), again when you have been elsewhere or have more Balls; met, `settle` hands it back.
        # Not in the trips `go` makes itself (to a map's trainers): their replies are dropped, and the notice was (TLS-080).
        if fight and target[0] != "wild" and not nested and not getattr(g, "healing", False) and free(g):
            folder, balls = g.map_folder(), sum(n for _, n in g.bag()["Poké Balls"])
            g.in_view = {species: (where, had) for species, (where, had) in g.in_view.items() if where == folder}
            mine = {m["species"] for m in g.party()} | set(g.status.get("owned", []))
            new = next((o["wild"] for o in g.objects() if o["wild"] and o["wild"] not in mine and balls > g.in_view.get(o["wild"], ("", 0))[1]
                        and g.status.get("type") in g.e.types_of(o["wild"])), 0)
            if new:
                g.in_view[new] = (folder, balls)
                species = gba.SPECIES_NAMES.get(new, "?")
                return told() + (f"A wild {species} of your type, which you don't have, is in view: catch(pokemon=\"{species}\")"
                                 f" ({balls} Balls in the bag), then `go` on.\n") + report(g, "free", [])
        if fight and target[0] != "wild" and not getattr(g, "healing", False):
            front(name, g)
            # (not inside the League: no Center can be reached there, and the trip must go on to the next room. Ground and Grass sat there, Dec 18)
            if worn_out(g) and heals < 2 and not re.fullmatch(r"EverGrandeCity_(\w+Room|Hall\d)", folder_now(g)):
                heals += 1
                g.healing = True
                try:
                    healed = heal(name)
                finally:
                    g.healing = False
                where = center_name(folder_now(g)) if is_center(folder_now(g)) else ""
                heard.append(f"(The party was worn out: healed at {where or 'a Pokémon Center'} on the way.)")
                if worn_out(g) and time.monotonic() < deadline:
                    return told() + "The party is worn out and the Pokémon Center could not be reached:\n" + healed
                if where and target[0] == "maps" and len(target) > 3:  # a Center was where the trip went: no walk on to the one chosen before
                    return told() + f"You are on {folder_now(g)}." + g.poll()
                been.clear()
        me, folder = g.player(), g.map_folder()
        if (fight and target[0] != "wild" and folder not in cleared and not getattr(g, "healing", False) and not getattr(g, "sweeping", False)
                and not label.startswith("the storm's")  # (no trainers and items on the way to a storm: the trip is for its cave)
                # ...nor on Routes 132 to 134 in passing: going after them, a current took you off the way, and round the world
                and (not area(folder).one_way or target[0] in ("person", "tile") and target[1] == folder)):
            cleared.add(folder)  # every map on the way: its trainers and its items
            stop = clear_map(name, g, heard, deadline)
            if stop:  # (its own handback says neither where you are nor that nothing moves: TLS-068)
                return told() + (later() + g.poll() if stop == TIME_UP else stop)
            if g.map_folder() != folder:
                cleared.discard(folder)  # left it to heal: the rest when the trip comes back through
            been.clear()
            continue
        g.refresh()
        g.snap_place()
        a = area(folder)
        if flight and a.json.get("map_type") in OUTDOORS:
            town, flight = flight, ""
            try:
                if "You flew to" in str(fly(name, town)):
                    heard.append(f"(Flew to {town.replace('_', ' ')}{flight_note}.)")
            except gba.ToolError:
                pass  # no Pokémon's menu offers it, or the cursor missed: walk
            back_to_the_map(g)  # a flight that didn't start leaves its menu open
            continue
        views.pop(folder, None)  # (the latest last)
        views[folder] = ((me["x"], me["y"], me["elevation"], me["surfing"]),
                         {(o["x"], o["y"]): o["local"] for o in g.objects() if o["here"] and not o["wild"] and o["index"] != me["index"]
                          and 0 < o["local"] <= len(a.json.get("object_events", [])) and a.clearable.get((o["x"], o["y"])) not in g.can()})
        # Back on the same tile a third time: going round in a loop (Sootopolis, Dec 17: someone off screen stands
        # in the doorway, so the plan from afar walks up to them, then goes round through another door and back).
        been[folder, me["x"], me["y"]] = been.get((folder, me["x"], me["y"]), 0) + 1
        if been[folder, me["x"], me["y"]] == 2:
            g.e.command("wait 60")  # someone walking past, or your own Pokémon still stepping aside: a moment, then look again
        if been[folder, me["x"], me["y"]] == 3:
            if target[0] == "person" and target[1] == folder and "WALK" in a.json["object_events"][target[2]]["movement_type"]:
                # Someone who runs round the room (Mr. Briney in his cottage, five calls a time on Dec 22): `interact` waits for them
                g.talk_to = (folder, target[2] + 1)
                return told() + f"{label} keeps walking about, close to you. `interact` catches up with them.\n" + report(g, *g.advance())
            kept("loop")
            who = arrived and blocked_by(g, views, arrived, spot)
            if who:
                return told() + f"Something blocks the way to {label}: {who}\n" + report(g, *g.advance())
            return told() + f"Something blocks the way to {label}: going round in a loop.{way(g)} `look` shows who stands in the way; from the water or from far away, `fly` to a town near it first.\n" + report(g, *g.advance())
        if target[0] == "wild":  # it wanders: walk up to where it is now, then into it
            wild = [o for o in g.objects() if o["wild"] and target[1] in ("wild", "wildpokemon", squash(gba.SPECIES_NAMES.get(o["wild"], "?")))]
            # Only those you can walk up to: the nearest one behind a wall or a ledge sent `go` round in a loop
            # (Granite Cave, Jagged Pass: a dozen reports, Dec 18).
            came = a.reach((me["x"], me["y"]), me["elevation"], me["surfing"], in_the_way(g, a, me), can=g.can())
            # ...and on their level: one on a bridge over you shares your tile and is met from its end (BUG-010).
            wild = [o for o in wild if a.beside(came, (o["x"], o["y"]), o["elevation"]) is not None]
            if not wild:  # none in view: walk about in the nearest tall grass until one shows
                grass = [n for n in came if a.tile(n[0], n[1])[2] in ("MB_TALL_GRASS", "MB_LONG_GRASS", "MB_CAVE", "MB_INDOOR_ENCOUNTER")]
                still += 1
                kinds = ("MB_TALL_GRASS", "MB_LONG_GRASS", "MB_CAVE", "MB_INDOOR_ENCOUNTER")
                if not grass and "grass" not in pressed and not nested:
                    # A dead-end pocket at the map's edge (Route 117 from Verdanturf, Dec 20: `train` found no battle on a
                    # route full of grass): walk to the map's nearest grass by the whole-map plan, which may leave and come back.
                    pressed.add("grass")
                    far_grass = sorted((abs(x - me["x"]) + abs(y - me["y"]), x, y) for y in range(a.height) for x in range(a.width) if a.tile(x, y)[2] in kinds)
                    g.sweeping = True
                    try:
                        for _, x, y in far_grass[:1]:
                            go(name, f"{x},{y}", fight=False)
                    except gba.ToolError:
                        pass
                    finally:
                        g.sweeping = False
                    if far_grass and free(g):
                        still = 0
                        continue
                if not grass or still > 12:
                    seen = sorted({gba.SPECIES_NAMES.get(o["wild"], "?") for o in g.objects() if o["wild"]})
                    return (f"No {'wild Pokémon' if target[1].startswith('wild') else to} showed up" + ("" if grass else ": there is no tall grass you can reach on this map") +
                            (f". In view now: {', '.join(seen)}" if seen else "") + ".\n") + report(g, *g.advance())
                # Farther out each time: wild Pokémon in view on a ledge you can't reach keep new ones from appearing until they are
                # left behind. Coming back over a tile is no loop here, `still` ends it (Granite Cave, both faults, Dec 23).
                spot = grass[min(len(grass) - 1, still * 9)]
                been.clear()
                walk_xy(g, spot[0], spot[1])
                why, said = g.advance()
                if why != "free" or said:
                    return report(g, why, said)
                continue
            if not wild:
                return f"The wild Pokémon is gone. `look` for another.\n" + report(g, *g.advance())
            it = min(wild, key=lambda o: abs(o["x"] - me["x"]) + abs(o["y"] - me["y"]))
            if abs(it["x"] - me["x"]) + abs(it["y"] - me["y"]) == 1 and same_level(me["elevation"], it["elevation"]):
                walk(g, next(l for l, (dx, dy, _) in STEPS.items() if (me["x"] + dx, me["y"] + dy) == (it["x"], it["y"])))
            else:
                walk_xy(g, it["x"], it["y"], it["elevation"])
            why, said = g.advance()
            if why != "free" or said:
                return report(g, why, said)
            continue
        if target[0] == "tile":
            _, there, spot, label = target  # (the way to a tile may lead out of its map and back in: Route 125's sea, Dec 18)
            arrived = lambda b, came: b.folder == there and b.beside(came, spot) is not None
        elif target[0] == "person":
            _, there, number, label = target
            if fight and unbeaten and g.beaten(label):
                return told() + f"{label} is beaten.\n" + report(g, *g.advance())
            g.talk_to = (there, number + 1)  # for `interact`, if they walk off
            entry = area(there).json["object_events"][number]
            live = next((o for o in g.objects() if o["local"] == number + 1 and o["here"]), entry) if there == folder else entry
            spot = (live["x"], live["y"])
            arrived = lambda b, came: b.folder == there and b.beside(came, spot) is not None
        else:
            arrived = lambda b, came: b.folder in target[1]
        if flight:  # out under the open sky first
            arrived = lambda b, came: b.json.get("map_type") in OUTDOORS
        # The League's doors open one by one, as each room's trainer is beaten: a target further in is walked to room
        # after room (ten runs got "No way" to DRAKE or WALLACE from the lobby, Dec 19).
        far = target[1] if target[0] in ("person", "tile") else next(iter(target[1])) if target[0] == "maps" and len(target[1]) == 1 else ""
        if folder == "EverGrandeCity" and far in LEAGUE and me["y"] < 30 and not g.flag(0x25) and "rival" not in pressed and not nested:
            # FLAG_HIDE_EVER_GRANDE_CITY_RIVAL: your rival stands before the League's door (18, 6) and fights you there.
            # The plan from afar walked up, found the door shut by them and went back into Victory Road (Rock, Ghost, Dec 19).
            pressed.add("rival")
            walk_xy(g, 18, 6)
            g.e.command("press A 4 12")
            why, said = g.advance()
            if not fight and (why != "free" or said):
                return f"On the way to {label}:\n" + report(g, why, said)
            stop = settle(name, g, why, said, heard)
            if stop:
                return told() + f"Your rival before the League's door:\n" + stop
            been.clear()
            continue
        wally = area("MauvilleCity").json["object_events"]
        wally = next(o for o in wally if o["flag"] == "FLAG_HIDE_MAUVILLE_CITY_WALLY")
        if folder == "MauvilleCity" and not g.flag(FLAG_IDS[wally["flag"]]) and "wally" not in pressed and not nested:
            # Wally stands at the Gym's door until you battle him; planned round him, the trip left the city (Dec 22).
            # Whatever was asked: "Gym" from Route 111 was walked into the city and out again, round and round.
            door = far == "MauvilleCity_Gym"
            if not door and target[0] == "maps":  # without him, would the way lead through that door?
                past = plan(folder, (me["x"], me["y"], me["elevation"], me["surfing"]), in_the_way(g, a, me) - {(wally["x"], wally["y"])},
                            g.can(), lambda b, came: b.folder in target[1])
                door = bool(past) and past[3] == "MauvilleCity_Gym"
            if door:
                pressed.add("wally")
            if door and walk_xy(g, wally["x"], wally["y"])[0] == "done":
                g.e.command("press A 4 12")
                why, said = g.advance()
                return told() + "WALLY stands before the Gym's door.\n" + report(g, why, said)
        if folder == LEAGUE[0] and far in LEAGUE[1:] and not g.flag(0x107) and "guards" not in pressed and not nested:
            # FLAG_ENTERED_ELITE_FOUR: the two guards stand before the lobby's inner door until one is spoken to
            pressed.add("guards")
            walk_xy(g, 9, 2)  # (where the map's script puts him until then)
            g.e.command("press A 4 12")
            for _ in range(4):
                why, said = g.advance()
                if why == "free":
                    break
            been.clear()
            continue
        if folder in LEAGUE and far in LEAGUE and LEAGUE.index(far) > LEAGUE.index(folder) + 1:
            arrived = lambda b, came, after=LEAGUE[LEAGUE.index(folder) + 1]: b.folder == after
        elif folder not in LEAGUE and far in LEAGUE[2:]:
            arrived = lambda b, came: b.folder == LEAGUE[0]  # first to the lobby
        elif far == "MauvilleCity_Gym" and folder not in ("MauvilleCity", far) and not g.flag(FLAG_IDS[wally["flag"]]):
            arrived = lambda b, came: b.folder == "MauvilleCity"  # first to the city: its Gym's door is taken
        # Without the wild Pokémon: one in a corridor one tile wide sent the trip back out by another ladder and in again
        # (Victory Road's loop, all 18 games of Dec 23). walk_xy goes round one where it can, else into it: a battle.
        # In Fortree's and Mossdeep's Gyms the whole way is worked out from gates, switches and pads (rooms.py), and walk_xy walks it.
        within = folder in (rooms.GATES, rooms.STATUES) and target[0] in ("person", "tile") and target[1] == folder
        solved = within and rooms.way(g, a, me, spot)
        if within and not solved and folder == rooms.GATES and "gates" not in pressed:
            # The gates can stand so that nobody inside can be reached (down the ledges from Winona): the door sets them anew.
            walk_xy(g, a.json["warp_events"][0]["x"], a.json["warp_events"][0]["y"])
            why, said = g.advance()
            if why != "free":
                stop = settle(name, g, why, said, heard) if fight else report(g, why, said)
                if stop:
                    return told() + stop
                continue
            pressed.add("gates")
            if g.map_folder() != folder:
                walk(g, "U")
                g.advance()
            been.clear()
            continue
        leg = () if solved else plan(folder, (me["x"], me["y"], me["elevation"], me["surfing"]), in_the_way(g, a, me, wild=False), g.can(), arrived)
        if os.environ.get("PLAY_DEBUG"):
            print("LEG", folder, me["x"], me["y"], to, sorted(in_the_way(g, a, me)), sorted(g.can()), leg if leg is None else leg[:12] if isinstance(leg, (list, str)) else leg, file=open(os.environ["PLAY_DEBUG"], "a"))
        # A Leader behind the Gym's switches or puzzle can't be planned to from outside (Wattson from Mauville's Center:
        # nine "No way"s, Tate and Liza, Dec 20): first into the Gym, where its switches and maze are handled. Worked out
        # here: where it leads in, the two plans below (each the whole world over) are not asked for every leg (TLS-068).
        inside = None
        if leg is None and target[0] == "person" and folder != target[1] and "_Gym" in target[1]:
            inside = plan(folder, (me["x"], me["y"], me["elevation"], me["surfing"]), in_the_way(g, a, me), g.can(), lambda b, came: b.folder == target[1])
        # (before the ways round below: from Rustboro they stepped on the city's triggers for sixty legs and gave up)
        if leg is None and inside is None and "MACH_BIKE" not in g.can():
            start, taken = (me["x"], me["y"], me["elevation"], me["surfing"]), in_the_way(g, a, me, wild=False)
            rocks = set(boulders(g, a).values()) if "PUSHABLE_BOULDER" in g.can() else set()  # (those are dealt with below)
            if plan(folder, start, taken - rocks, g.can(), arrived) is None and plan(folder, start, taken, g.can() | {"MACH_BIKE"}, arrived) is not None:
                return told() + f"No way to {label}: {need_bike(g)}" + g.poll()
        # A Gym's barriers: step on a floor switch not tried yet, look again. Indoors only: a town's triggers are no
        # switches, and with people walking about each state was new (60 legs on Littleroot's, before the boat, TLS-062).
        # ...and none where the Gym asked for can be walked to: the way there needs no switch here (TLS-067).
        if leg is None and inside is None and a.width * a.height <= 2500 and a.json.get("map_type") not in OUTDOORS:
            came = a.reach((me["x"], me["y"]), me["elevation"], me["surfing"], in_the_way(g, a, me), can=g.can())
            # Once for each state of the doors: New Mauville's blue and green buttons undo each other, and its
            # way in needs a button pressed again after another (Psychic and Steel went round in loops, Dec 18).
            # (and of the statues: Mossdeep's switches turn objects, not tiles, so each switch was tried only once, Dec 20)
            # (not the wild Pokémon nor your follower: they walk about, and each step made every switch a new try)
            doors = hash((a.blocks, frozenset((o["x"], o["y"]) for o in g.objects()
                                              if o["here"] and o["index"] != me["index"] and not o["wild"] and o["local"] < 0xFE)))
            switch = switch_order(g, a, me, arrived) or next(((x, y) for x, y in a.switches
                           if (folder, x, y, doors) not in pressed and any(n[0] == x and n[1] == y for n in came)), None)
            if switch:
                pressed.add((folder, *switch, doors))
                if (me["x"], me["y"]) == switch:  # standing on it already: off and on again (Mossdeep's red switch, 22 "No way"s, Dec 20)
                    step_on(g, folder, *switch)
                else:
                    walk_xy(g, *switch)
                now = g.player()
                if (now["x"], now["y"]) != switch and ("on it", *switch) not in pressed:
                    # an item ball lies on the button (New Mauville has four): pick it up, then step on
                    pressed.add(("on it", *switch))
                    pressed.discard((folder, *switch, doors))
                    g.e.command("press A 4 12")
                why, said = g.advance()
                if why != "free":
                    return report(g, why, said)
                g.e.command("wait 90")  # Mossdeep's statues turn for a moment after the switch
                been.clear()  # each switch state is tried once (`pressed`), so coming back to a tile is no loop
                continue
        if leg is None and folder == "SootopolisCity_Gym_1F" and pressed_ice(pressed) and sootopolis(g):
            continue
        if leg is None and folder == "SootopolisCity_Gym_1F" and me["y"] <= 16 and target[1] != folder:
            # Down from Juan there is no way round the ice you broke going up: through it, and out by the basement (190 "No way"s, Dec 23)
            walk(g, "DDDDDD")
            g.advance()
            if g.map_folder() != folder:
                been.clear()
                continue
        if leg is None:
            leg = inside
        if leg is None and folder != "SootopolisCity_Gym_1F" and target[0] == "person" and target[1] == "SootopolisCity_Gym_1F":
            # Juan can't be planned to until the ice is walked: first to his floor (from the basement: down the slides, up the ladder)
            leg = plan(folder, (me["x"], me["y"], me["elevation"], me["surfing"]), in_the_way(g, a, me), g.can(), lambda b, came: b.folder == "SootopolisCity_Gym_1F")
        if "PUSHABLE_BOULDER" in g.can():  # (also when a way round through other rooms was planned: it led back here, in a loop)
            # Strength boulders (Seafloor Cavern, Victory Road). Where one push opens the way, it is pushed. shortcut: the
            # tools can't solve harder pushes (a search by real steps ran past ten minutes), and an agent jams them. So
            # where the only thing in the way is boulders, they are taken off the map until it is entered again, and the
            # reply and the journal say so: a walkover, like the fifth loss to a trainer. Solve the pushes when a run is
            # meant to judge them. All of the map's boulders, not only those on screen: one off screen let the plan walk
            # through it while the walk stopped before it, and `go` went round in a loop (Magma Hideout, six runs, Dec 20).
            rocks = boulders(g, a)
            tiles = set(rocks.values())
            start = (me["x"], me["y"], me["elevation"], me["surfing"])
            # (by where you stand too: they are back when the map is entered again, and a way they aren't in from
            # one side of the map may need them gone from another)
            seen = (folder, "boulders", frozenset(tiles), start)
            clear = plan(folder, start, in_the_way(g, a, me) - tiles, g.can(), arrived) if rocks and seen not in weighed else None
            weighed.add(seen)
            # (() is a way, to a place on this map: `if clear` left the boulders there, and blamed Strength)
            if clear is not None and clear != plan(folder, start, in_the_way(g, a, me) | tiles, g.can(), arrived):
                # (not `there`: that name is the target's map, which `arrived` reads)
                opens = (lambda came: arrived(a, came)) if clear == () else (lambda came: any(n[:2] == clear[:2] for n in came))
                found = plain_push(g, a, me, opens)
                if found and push(g, *found):
                    heard.append(pushed_note(found[2], found[1]))
                    been.clear()
                    continue
                if not free(g):  # a wild Pokémon or a trainer on the walk to the boulder
                    why, said = g.advance()
                    stop = settle(name, g, why, said, heard) if fight else report(g, why, said)
                    if stop:
                        return told() + f"On the way to {label}:\n" + stop
                    weighed.discard(seen)
                    been.clear()
                    continue
                shutting = needed(a, start, in_the_way(g, a, me), g.can(), tiles, opens) or sorted(tiles)
                base, away = g.save1() + g.flags_at - 64 * 24, struct.pack("<hh", 300, 300)
                for local in rocks:
                    # Where it stands in the list, and where it stands now if it is on screen: the game then takes it
                    # away itself at the next step. (Switching the object off left its picture behind, and
                    # the game put a second boulder there: "too many objects".)
                    g.e.write(base + (local - 1) * 24 + 4, away)
                    for o in g.objects():
                        if o["here"] and o["local"] == local:
                            g.e.write(g.at["gObjectEvents"] + o["index"] * g.object_size + g.coords_at - 4, away * 3)
                heard.append(f"Boulders at {', '.join(map(str, shutting[:4]))} were a puzzle (more than one push): "
                             "`go` took this map's boulders away until it is entered again.")
                views[folder] = (views[folder][0], {spot: n for spot, n in views[folder][1].items() if spot not in tiles})
                journal = g.e.folder / "journal.md"
                if f"Boulders in {folder} " not in (journal.read_text() if journal.exists() else ""):  # once a map: it repeats on every visit
                    g.jot(f"(auto) Boulders in {folder} were in the way and the tool took them off the map (the pushes are not played).")
                been.clear()
                continue
        # An unseen Kecleon on the road (Routes 119 and 120; Fire's second trial lies past one): with the Devon Scope,
        # walk up to it, show it and fight it, then look again.
        for o in g.objects() if g.flag(0x11D) else []:
            tile = (o["x"], o["y"])
            if (not o["here"] or not 0 < o["local"] <= len(a.json["object_events"]) or (folder, "kecleon", tile) in pressed
                    or "Kecleon" not in a.json["object_events"][o["local"] - 1]["script"]):
                continue
            pressed.add((folder, "kecleon", tile))
            clear = plan(folder, (me["x"], me["y"], me["elevation"], me["surfing"]), in_the_way(g, a, me) - {tile}, g.can(), arrived)
            if clear and clear != leg and walk_xy(g, *tile)[0] == "done":
                g.e.command("press A 4 12")
                why, said = g.advance()
                if "YesNo" in why:
                    g.e.command("press A 4 12")
                    why, said = g.advance()
                stop = settle(name, g, why, said, heard)
                if stop:
                    return told() + stop
                been.clear()
                leg = "again"
                break
        if leg == "again":
            continue
        if leg is None and target[0] == "person" and target[1] == folder and a.width * a.height <= 2500 and "searched" not in pressed and not nested \
                and a.json["map_type"] == "MAP_TYPE_INDOOR":  # (outdoors it is a tree to Cut or water: Route 116 took minutes, Dec 23)
            pressed.add("searched")  # a maze that rooms.py does not know: find the way by walking it
            reply = searched(number, spot)
            if reply:
                return reply
        ashore = target[1] if target[0] == "maps" else {target[1]} if target[0] == "person" else set()
        if leg is None and not nested and re.fullmatch(r"EverGrandeCity_\w+Room", folder) and ("league", folder) not in pressed:
            # The League: the way on opens when the room's own trainer is beaten, and after a loss all of them wait again.
            # (Ground stood in Sidney's room for six sessions looking for a door, Dec 18.)
            pressed.add(("league", folder))
            boss = next((o for o in a.json["object_events"] if o["script"] in a.trainers), None)
            if boss and walk_xy(g, boss["x"], boss["y"])[0] == "done":
                g.e.command("press A 4 12")
                stop = settle(name, g, *g.advance(), heard)
                if stop:
                    return told() + stop
                been.clear()
                continue
        if leg is None and fight and not nested and folder == "PetalburgCity_Gym":
            # The way on is behind a door that a room's trainer keeps shut: beat one who can be reached, then look again.
            # Only one who can be reached now is marked as tried: marked from the start, the later rooms' were never
            # gone to, and `go` gave up in the third room (44 games of 54, TLS-042).
            fought = False
            stand = {a.trainers[o["script"]]: (o["x"], o["y"]) for o in a.json["object_events"] if o["script"] in a.trainers}
            left = [t for t in sorted(set(GYM_DOORS.values()) - {""} - pressed) if not g.beaten(t)]
            while left and not fought:
                near: list[str] = []
                def reached(b, came) -> bool:  # (one search for all of them; the doors' rides are part of the plan)
                    near.extend(t for t in left if b.folder == folder and b.beside(came, stand[t]) is not None)
                    return bool(near)
                if plan(folder, (me["x"], me["y"], me["elevation"], me["surfing"]), in_the_way(g, a, me), g.can(), reached) is None:
                    break
                trainer = near[0]
                left.remove(trainer)
                pressed.add(trainer)
                g.sweeping = True
                try:
                    last = go(name, trainer)
                finally:
                    g.sweeping = False
                if "facing them" in last:
                    g.e.command("press A 4 12")
                    stop = settle(name, g, *g.advance(), heard)
                    if stop:
                        return told() + stop
                    fought = True
                    break
                if not free(g):
                    return told() + last
                if g.beaten(trainer):  # they saw you on the way
                    fought = True
                    break
            g.refresh()
            if fought or time.monotonic() > deadline:  # (out of time: the trip to a trainer came back part way)
                been.clear()
                continue
        coast = lambda fs: ("DEWFORD" if all(re.match(r"(Dewford|GraniteCave|Route10[67])", f) for f in fs) else
                            "PETALBURG" if all(re.match(r"(Route10[1234]|Route11[56]|Petalburg|Rustboro|Oldale|Littleroot|Rusturf)", f) for f in fs) else "SLATEPORT")
        side = coast(ashore)
        if (leg is None and not nested and ashore and coast({folder}) != side and pressed.isdisjoint({"sailed twice", "no boat"}) and not g.badges() >= 5
                and (side != "SLATEPORT" or g.flag(0xBD))):  # (FLAG_DELIVERED_STEVEN_LETTER: before it he sails only to Petalburg and back)
            # Mr. Briney's boat, the only way between Dewford, Route 109 and Route 104 before Surf: a run that lost
            # near Slateport woke up in Dewford and spent ten calls a time on the way back (Dec 17).
            pressed.add("sailed twice" if "sailed" in pressed else "sailed")
            for dock, role in (("DewfordTown", "briney"), ("Route109", "mrbriney"), ("Route104_MrBrineysHouse", "briney")):
                g.sweeping = True  # the trips to him tell nothing of their own
                try:
                    if g.map_folder() != dock:
                        go(name, dock, False)
                    if g.map_folder() != dock:
                        continue
                    for _ in range(5):  # in his house he and PEEKO walk about: A can reach the bird instead
                        go(name, role, False)
                        interact(name)  # (it catches up with someone who has walked on)
                        why, said = g.advance(120)
                        if "YesNo" in why or g.choices():
                            break
                finally:
                    g.sweeping = False
                if g.in_battle():  # a wild Pokémon on the way to the dock (Granite Cave)
                    return told() + f"On the way to {label}:\n" + report(g, *g.advance())
                options = [o.upper() for o in g.choices()]
                want = next((i for i, o in enumerate(options) if o.startswith(side)), 0)
                if "YesNo" in why:  # at Dewford he asks about Petalburg, in his house about Dewford
                    if (dock == "DewfordTown") != (side == "PETALBURG"):
                        g.e.command("press B 4 12")
                        g.advance()
                        continue
                    g.e.command("press A 4 12")
                elif options:
                    at = g.choice_cursor(len(options))
                    for _ in range(abs(want - at)):
                        g.e.command("press DOWN 3 9" if want > at else "press UP 3 9")
                    g.e.command("press A 4 12")
                else:
                    continue
                for _ in range(6):  # the voyage: nothing to press, and `advance` gives up on a still screen
                    why, said = g.advance()
                    if why == "free" and g.map_folder().split("_")[0] != dock.split("_")[0]:
                        break
                heard.append(f"Sailed with Mr. Briney from {dock} to {g.map_folder()}.")
                break
            else:
                pressed.add("no boat")
            been.clear()
            continue
        if leg is None:
            moves = frozenset({"CUTTABLE_TREE", "BREAKABLE_ROCK", "SURF", "DIVE", "WATERFALL"})
            start, taken = (me["x"], me["y"], me["elevation"], me["surfing"]), in_the_way(g, a, me) - set(a.clearable)
            if plan(folder, start, taken, moves, arrived) is not None:
                shut = next((what for move, what in (("BREAKABLE_ROCK", "Breakable rocks shut the road"), ("CUTTABLE_TREE", "Trees to Cut shut the road"))
                             if move not in g.can() and plan(folder, start, taken, g.can() | {move}, arrived) is not None),
                            "The road needs a field move you don't have")
                nth = {move: place + 1 for move, place in FIELD_BADGE.items()}  # the Badge's number
                return told() + (f"No way to {label} yet. {shut}. Cut comes with Badge {nth['CUT']}, Rock Smash with {nth['ROCK_SMASH']}, "
                        f"Surf with {nth['SURF']}, Dive with {nth['DIVE']}, Waterfall with {nth['WATERFALL']}, and no Pokémon needs to know the move: `go` uses it. If the story sends you there now, it gives you a ride (a boat, a cable car): "
                        "talk to the person who offers it. Mr. Briney's boat waits where you last got off it: Route104_MrBrineysHouse, the beach of "
                        f"Route109 (south of Slateport) or DewfordTown. Otherwise come back later.{way(g)}") + g.poll()
            kept("noway")
            who = blocked_by(g, views, arrived, spot) or wall(g, folder).strip()  # (in the chamber its own wall is read live)
            if not who and target[0] == "person" and folder != target[1] and "_Gym" in target[1]:
                # a Leader behind the Gym's puzzle can't be planned to: what shuts the Gym itself? (Juan's, TLS-043)
                who = blocked_by(g, views, lambda b, came: b.folder == target[1], None)
            if who:
                return told() + f"No way to {label}: {who}" + g.poll()
            return told() + (f"No way to {label} from here" + (" on foot or by Surf" if "SURF" in g.can() else " on foot") + ". The story, a tree to cut, "
                    f"water or a ledge is in the way.{way(g)} `look` shows this map.") + g.poll()
        if leg == ():
            if target[0] == "maps":
                return told() + f"You are on {folder}.{above(a)}{wall(g, folder)}" + g.poll()
            walk_xy(g, *spot)
            if fight and target[0] == "person" and label in TRAINER_IDS and not g.beaten(label):
                beat = area(target[1]).json["object_events"][number]["movement_type"]
                if "WALK" in beat and "IN_PLACE" not in beat:
                    ambush(g, number)
            why, said = g.advance()
            if fight and (why != "free" or g.in_battle()):
                stop = settle(name, g, why, said, heard)
                if stop:
                    return told() + stop
                been.clear()
                continue
            if target[0] == "tile":
                then = {"the storm's dark patch": "You are on the storm's dark patch. Now go(to=\"MarineCave_End\"): it dives here (no Pokémon has to know "
                                                  "Dive) and walks in past the grunts; then go(to=\"MarineCave_End 9,26\"): the boss, then the legendary.\n",
                        "the storm's cave mouth": "The storm's cave mouth is right above you. Now go(to=\"TerraCave_End\"): it walks in past the grunts; "
                                                  "then go(to=\"TerraCave_End 17,26\"): the boss, then the legendary.\n",
                        "the TOTEM DEN": "You are in the TOTEM DEN, at the ring of flowers: today's totem stands right above you (`interact`; one a day, from the 3rd "
                                         "Badge). Your mentor near the way out trains a stat for a BOTTLE CAP: go(to=\"mentor\").\n"}
                now = g.player()
                there_now = g.map_folder() == there and (now["x"], now["y"]) == tuple(spot)
                if why == "free" and not said and not there_now and (now["x"], now["y"]) != (me["x"], me["y"]) and (label in then or "cut" not in pressed):
                    pressed.add("cut")  # (once, for any other tile: one beside a wall is never stood on)
                    continue  # the walk was cut short (a long way over water, a landing from it): on from here
                return told() + (then.get(label, "") if why == "free" and there_now else "") + report(g, why, said)
            now = g.player()
            if why == "free" and not said and abs(now["x"] - spot[0]) + abs(now["y"] - spot[1]) > 2 and len(pressed) < 12:
                if (now["x"], now["y"]) == (me["x"], me["y"]) or (folder, now["x"], now["y"], "cut short") in pressed:
                    # no step forward: the room isn't what its map says (turning gates). Find the way by walking it.
                    reply = searched(number, spot) if a.width * a.height <= 2500 else ""
                    return reply or f"No way to {label} was found in this room. `look`, or `screenshot`.\n" + report(g, *g.advance())
                pressed.add((folder, now["x"], now["y"], "cut short"))  # a floor switch on the way moved the barriers: plan again from here
                continue
            if target[0] == "person" and why == "free" and not said and len(pressed) < 12:
                moved = next(((o["x"], o["y"]) for o in g.objects() if o["local"] == number + 1 and o["here"] and there == g.map_folder()), spot)
                now = g.player()
                if moved != spot and abs(moved[0] - now["x"]) + abs(moved[1] - now["y"]) > 1:  # they walk about (BILLY on Route 104, two runs, Dec 18)
                    pressed.add(("moved",) + moved)
                    continue
            return told() + (met(g, label, number) if why == "free" and not said else "") + report(g, why, said)
        # The hideout's door is planned as open (Game.refresh) but is rock until, with the Magma Emblem, you step on one of
        # Jagged Pass's triggers: onto the nearest of them first.
        if folder == "JaggedPass" and leg[3] == "MagmaHideout_1F" and struct.unpack("<H", g.e.read(g.save1() + g.vars_at + 2 * 0xC8, 2))[0] < 2:
            triggers = {(c["x"], c["y"]) for c in a.json["coord_events"] if c.get("script", "").endswith("_OpenMagmaHideout")}
            came = a.reach((me["x"], me["y"]), me["elevation"], me["surfing"], in_the_way(g, a, me), can=g.can())  # (nearest first)
            opener = next((place[:2] for place in came if place[:2] in triggers and place[:2] != (me["x"], me["y"])), None)
            leg = (*opener, "", folder) if opener else leg
        x, y, step, _ = leg
        tried.append((x, y))
        why, exact = walk_xy(g, x, y)
        if os.environ.get("PLAY_DEBUG"):
            print("WALK", (x, y), why, exact, g.player()["x"], g.player()["y"], file=open(os.environ["PLAY_DEBUG"], "a"))
        if why == "done" and exact and step:
            follow(g, step)
        why, said = g.advance()
        now = g.player()
        # (a ladder too, when the trip starts on the one it has to take: Victory Road, where eight runs went "round in a loop", Dec 19)
        if (why == "free" and not said and g.map_folder() == folder and (now["x"], now["y"]) == (x, y)
                and (a.tile(x, y)[2] in STEP_ON_WARPS or a.tile(x, y)[2] == "MB_LADDER" and (me["x"], me["y"]) == (x, y))):
            step_on(g, folder, x, y)
            why, said = g.advance()
        if why != "free" or said:
            if not fight:
                return f"On the way to {label}:\n" + report(g, why, said)
            fought = g.in_battle()
            stop = settle(name, g, why, said, heard)
            if stop:
                return told() + f"On the way to {label}:\n" + stop
            halted[folder, me["x"], me["y"]] = halted.get((folder, me["x"], me["y"]), 0) + (not fought)
            if halted[folder, me["x"], me["y"]] == 2:  # someone who sends you back each time (Petalburg's west exit before the Gym visit)
                return told() + f"Stopped here twice on the way to {label}: what was said tells why.{way(g)}\n" + report(g, "free", [])
            been.clear()
            continue
        now = g.player()
        still = still + 1 if (g.map_folder(), now["x"], now["y"]) == (folder, me["x"], me["y"]) else 0
        if still == 3:
            who = blocked_by(g, views, arrived, spot)
            return told() + f"Something blocks the way to {label}{': ' + who if who else f' here.{way(g)} `look`, or `screenshot`.'}\n" + report(g, why, said)
    return f"Gave up on the way to {label} after 60 legs.{way(g)} `look`, or `screenshot`.\n" + report(g, *g.advance())


def wall(g: Game, folder: str) -> str:
    """What opens the wall of the chamber `folder`, while it is shut (maps.WALLS); else ""."""
    flag, what = WALLS.get(folder, (0, ""))
    return f" {what}" if what and not g.flag(flag) else ""


def above(a) -> str:
    """Under water over a cave: surfacing into it is Dive again, which no reply said (50 games of 54 stopped here)."""
    over = next((m for m, spot in a.dive if spot and not m.startswith("Route")), "") if a.underwater else ""
    return f' {over} is above: go(to="{over}") surfaces into it (a person presses B).' if over else ""


def worn_out(g: Game) -> bool:
    team = [m for m in g.party() if not m["egg"]]
    # ...or nobody standing has an attack with PP left (Ground's Sandile fought on with Leer and Sand Attack, Dec 18)
    # Half the team or more under a third (it was all of them: trips went on with one left standing, a dozen reports, Dec 23)
    return (sum(m["hp"] * 3 >= m["max_hp"] for m in team) * 2 <= len(team) - (len(team) == 2)
            or not any(m["hp"] and any(pp and g.move_value(move, []) for move, pp in m["moves"]) for m in team))


def front(name: str, g: Game) -> None:
    """Between battles: if the first Pokémon has fainted or is under a third, the healthiest goes first."""
    team = g.party()
    if team and (team[0]["egg"] or team[0]["hp"] * 3 < team[0]["max_hp"]):
        fit = [(m["hp"] / m["max_hp"], i) for i, m in enumerate(team[1:], 2) if not m["egg"] and m["hp"] * 3 >= m["max_hp"]]
        if fit:
            try:
                lead(name, max(fit)[1])
            except gba.ToolError:
                pass


def clear_map(name: str, g: Game, heard: list[str], deadline: float) -> str:
    """Beat every trainer left on this map (bosses apart) and pick up the item balls in reach. Battle lines
    go to `heard`. Returns "" when done, else what stopped it (a decision for the player, or the clock)."""
    folder, skipped = g.map_folder(), set()
    a = area(folder)
    spots = {a.trainers[o["script"]]: (o["x"], o["y"]) for o in a.json["object_events"] if o["script"] in a.trainers}
    def unbeaten() -> list[str]:
        return [t for t in spots if not BOSS.match(t) and not g.beaten(t)]
    g.sweeping = True
    try:
        while True:
            left = [t for t in unbeaten() if t not in skipped]
            if not left or g.map_folder() != folder:
                break
            if time.monotonic() > deadline:
                return TIME_UP
            me = g.player()
            came = a.reach((me["x"], me["y"]), me["elevation"], me["surfing"], in_the_way(g, a, me), can=g.can())
            near = [t for t in left if a.beside(came, spots[t]) is not None]
            if not near:  # the rest stand across water, a ledge or a puzzle: go(to=their name) tries harder
                skipped.update(left)
                break
            left = sorted(near, key=lambda t: abs(spots[t][0] - me["x"]) + abs(spots[t][1] - me["y"]))
            last = go(name, left[0])
            if g.map_folder() != folder:  # lost (back at a Pokémon Center), healed on the way or walked out a door: the reply says
                return last if not free(g) or "lost" in last else ""
            if "facing them" in last and left[0] in unbeaten():
                g.e.command("press A 4 12")
                stop = settle(name, g, *g.advance(), heard)
                if stop:
                    return stop
            elif not free(g):
                return last
            if left[0] in unbeaten():  # out of reach, or only a line to say
                if time.monotonic() > deadline:
                    continue  # ...or the walk to them was cut for time: not out of reach
                skipped.add(left[0])
        done = g.status.setdefault("items", [])
        for n, o in enumerate(a.json["object_events"], 1):
            if g.map_folder() != folder or time.monotonic() > deadline:
                break
            if "ITEM_BALL" not in o["graphics_id"] or f"{folder}:{n}" in done:
                continue
            me = g.player()
            came = a.reach((me["x"], me["y"]), me["elevation"], me["surfing"], in_the_way(g, a, me), can=g.can())
            if a.beside(came, (o["x"], o["y"])) is None:
                continue  # behind a field move or a puzzle: another visit
            if not any(x["local"] == n and x["here"] for x in g.objects()) and abs(o["x"] - me["x"]) <= 6 and abs(o["y"] - me["y"]) <= 4:
                done.append(f"{folder}:{n}")  # in view and not there: picked up before
                continue
            walk_xy(g, o["x"], o["y"])
            why, said = g.advance()
            if why == "free" and not said and any(x["local"] == n and x["here"] for x in g.objects()):
                g.e.command("press A 4 12")
                why, said = g.advance()
                heard += [f"Picked up: {t}" for t in said if "found" in t][:1]
            done.append(f"{folder}:{n}")
            if why != "free":
                stop = settle(name, g, why, said, heard)
                if stop:
                    return stop
        if skipped and folder not in g.status.setdefault("out_of_reach", []):  # said once a run; `state` lists who is left
            g.status["out_of_reach"].append(folder)
            heard.append(f"(Out of reach on {folder} for now: {', '.join(sorted(skipped))}.)")
        return ""
    finally:
        g.sweeping = False


def sweep(name: str) -> str:
    """Clear the map you are on: beat every trainer left on it (bosses apart) and pick up its item balls.
    `go` already does this for every map it passes through; use `sweep` for a place you are standing in."""
    g = game(name)
    heard: list[str] = []
    g.heard = heard
    stop = settle(name, g, *g.advance(), heard) if not ready(g) else ""
    stop = stop or clear_map(name, g, heard, g.deadline)
    if stop == TIME_UP and free(g):  # say where you stand (TLS-068)
        stop += "\n" + report(g, "free", [])
    return tell(g, heard, True) + (stop if stop else report(g, "free", []))
