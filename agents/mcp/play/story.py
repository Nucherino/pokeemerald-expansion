"""What the story wants next: the quest log's own line (next_step), the longer hints for stretches where players got lost
(story), the trials, the mentor's Gym advice and what a Leader's rematch needs (rematch). After a story change, update these with docs/STORY.md.
Also who stands behind a picture that a variable chooses (shows): a guardian, a legendary, your rival...
Needs common, maps and Game."""

import re
import struct

from .common import ASK_HINTS, BADGE_PLACE, FLAG_IDS, ITEM_IDS, MAP_IDS, REPO, TRAINER_IDS, VAR_IDS, counted, decode, source, squash
from .maps import LEAGUE, LEAGUE_HALL, area, storm
from .game import Game

gba = None  # mcp_server, set by play_tools.register()


# Between Badges 6 and 7 the sea east of Lilycove stays shut until four story scenes are done. The people in the
# game say so, one line each, and an agent that skims them wanders for hours: (flag, what is still to do).
# shortcut: only this stretch, the one a run got lost in; the quest log itself should say it.
STORY_STEPS = [# (Dec 20: five of 15 runs tried the later steps first and stood before the Jagged Pass grunt and in the Harbor; one looked
               # for the couple from the summit's door, 26 tiles below them)
               (0xD4, "climb Mt. Pyre from Route 122 to the summit: go(to=\"MtPyre_Summit 23,7\") (the old couple stand at the far top, "
                      "26 tiles above the door) and `interact` with both"),
               (0x6F, "ride the cable car up Mt. Chimney (go(to=\"Route112_CableCarStation\"), talk to the attendant), walk down Jagged Pass into Team Magma's hideout (the Magma Emblem from Mt. Pyre opens it) and beat MAXIE on its lowest floor (go(to=\"MAXIE\")): a few grunts on the first floor are not the end of it"),
               # the Harbor scene opens only after the hideout's bottom (MagmaHideout_4F); Water waited there 15 sessions (Dec 17)
               # 0x61: the scene itself. (0x10F is set by Stern only after the hideout: Dragon went back to him for 28 minutes, Dec 17)
               # Stern waits by the door and talking to him starts nothing: the scene's trigger is three tiles left of the door.
               # Seven of 13 runs left without it and then met the hideout's two grunts, who only talk (Dec 18).
               # Outside first (Dec 19: Dragon, Fairy and Bug stood before the crowd at the Harbor's door): Capt. Stern is being
               # interviewed there (VAR_SLATEPORT_CITY_STATE 1) and talking to him plays that scene; then the crowd leaves.
               (0x61, "`fly` to Slateport. If a crowd with a TV crew stands before the Harbor's door, go(to=\"CaptStern\") and `interact` first (the "
                      "interview plays, Team Aqua speaks, the crowd leaves). Then go into the Harbor (go to SlateportCity_Harbor) and from the door walk LEFT toward the submarine (`steps` with LLL): "
                      "Team Aqua's scene plays there. Talking to Capt. Stern by the door does not start it. Until then two grunts who only talk block Team Aqua's hideout"),
               # (Dec 19: Dragon and Fairy talked to the grunts on the water outside for two sessions)
               (0x70, "enter Team Aqua's hideout, the cave in the cove at Lilycove's north-east (Surf), and reach its bottom: go(to=\"MATT\") walks there "
                      "through the warp pads (a boss battle). The grunts with WAILMER on the water outside only talk: leave them")]

# Between Badges 1 and 2: Mr. Briney sails only after the Devon goods are back (a Haiku run, Dec 17, waited at his boat).
STORY_STEPS_1 = [(0x8F, "Team Aqua stole Devon's goods: go east of Rustboro along Route 116 into Rusturf Tunnel and beat the thief "
                        "(go(to=\"GRUNT_RUSTURF_TUNNEL\"), `interact`; if he still stands there after a win, `interact` again and let the scene play out with `advance`)"),
                 (0x90, "bring the goods back to the Devon worker: he waits outside, in Rustboro City's north-east at (30, 10) on the way to Route 116 "
                        "(not inside Devon Corp.): go(to=\"RustboroCity 30,10\"), `interact`"),
                 (0xBC, "go up to Devon Corp.'s 3F (RustboroCity_DevonCorp_3F) and talk to the President: he gives you a letter for Dewford"),
                 (FLAG_IDS["FLAG_VISITED_DEWFORD_TOWN"], "talk to Mr. Briney in his cottage on Route 104 (go(to=\"Route104_MrBrineysHouse\")): he sails you to Dewford Town")]

# Between Badges 2 and 3, and 3 and 4 (Haiku runs, Dec 17: one looked for Cut, one for Strength).
STORY_STEPS_2 = [(0xBD, "take the LETTER to Steven in Granite Cave, north-west of Dewford Town (go(to=\"GraniteCave_StevensRoom\"), then go(to=\"Steven\") "
                        "and `interact`): until then Mr. Briney sails only to Petalburg and back, and has no SLATEPORT to choose"),
                 (FLAG_IDS["FLAG_VISITED_SLATEPORT_CITY"], "talk to Mr. Briney at Dewford's dock (or in his cottage on Route 104) and choose SLATEPORT"),
                 (0x94, "in Slateport, go into Stern's Shipyard and talk to Dock (go(to=\"Dock\")): Team Aqua's line outside the Oceanic Museum leaves after"),
                 (0x95, "take the Devon goods to Capt. Stern in Slateport's Oceanic Museum, 2F (Team Aqua is there): then the grunts on Route 110 leave"),
                 (FLAG_IDS["FLAG_VISITED_MAUVILLE_CITY"], "go north from Slateport City along Route 110 to Mauville City")]
STORY_STEPS_3 = [(0xCF, "go north from Mauville: Route 111, Route 112, through the Fiery Path to Route 113 and Fallarbor Town, "
                        "then Route 114 to Meteor Falls, where Team Magma shows up"),
                 (0x8B, "ride the cable car from Route 112 up Mt. Chimney (if you are up there, leave the station by its door) and beat Team Magma at the "
                        "top: until then they shut the way down Jagged Pass to Lavaridge"),
                 (FLAG_IDS["FLAG_VISITED_LAVARIDGE_TOWN"], "walk down Jagged Pass, below Mt. Chimney, to Lavaridge Town")]

# Between Badges 5 and 6 (Flying, Dec 17: two hours at the lookouts on Route 119's bridge).
STORY_STEPS_5 = [(0x37A, "go into the Weather Institute on Route 119 and beat Team Aqua on both floors (the stairs are at the back of 1F): "
                         "then the lookouts on the bridge north leave"),
                 # Eight Haiku runs (Dec 17) reached Fortree's Gym and filed the unseen Kecleon in front of it as a bug.
                 (0x11D, "something unseen blocks Fortree's Gym: go east onto Route 120 (go(to=\"Route120\")), then go(to=\"Steven\") on the bridge, "
                         "`interact` and answer Yes: a battle with a Kecleon, then he gives the DEVON SCOPE"),
                 (0x3C9, "go(to=\"FortreeCity 25,8\") (the unseen thing stands there, on the walkway to the Gym), `interact` and say Yes to use the DEVON SCOPE: "
                         "it shows itself and runs, and the Gym door is free")]

# Between Badges 7 and 8 (the first run looked for HM Dive for half an hour).
STORY_STEPS_7 = [(0x75, "go into Mossdeep's Space Center (the big building in the east of town), up to 2F, and beat Team Magma there with Steven"),
                 (0x7B, "visit Steven's house in Mossdeep's north-west: he gives HM Dive (nothing to teach: any Pokémon dives)"),
                 (0x81, "the Seafloor Cavern, under Route 128: go(to=\"SeafloorCavern_Room9\") dives and walks there from anywhere (any Pokémon dives: no HM to teach), "
                         "then go(to=\"SeafloorCavern_Room9 17,42\") starts Archie's scene and battle"),
                 (0x137, "Dive on Route 126 to enter Sootopolis City and talk to Steven, then to Wallace in the Cave of Origin")]

# The three trials (src/monotype/trials.c): {type: [(map folder, guardian's species)] * 3}, open after Badges 3, 5 and 7.
TRIALS = {kind: [(MAP_IDS["MAP_" + args.split(", ")[i]], args.split(", ")[i + 1]) for i in (0, 3, 6)]
          for kind, args in re.findall(r"\[TYPE_(\w+)\]\s*= TRIALS\((.*?)\)", (REPO / "src/monotype/trials.c").read_text())}


def trial(g: Game) -> tuple | None:
    """(map folder, guardian's species, its place in the map's list of things) of the trial open now, or None."""
    stage = struct.unpack("<H", g.e.read(g.save1() + g.vars_at + 2 * 0x9B, 2))[0]  # VAR_MONOTYPE_TRIALS: how many are done
    sites = TRIALS.get(g.status.get("type", ""))
    if not sites or stage > 2 or g.badges() < (3, 5, 7)[stage]:
        return None
    folder, species = sites[stage]
    return folder, species, next(n for n, o in enumerate(area(folder).json["object_events"]) if o.get("script") == "Common_EventScript_TrialGuardian")


GFX_NAMES = counted("include/constants/event_objects.h", "OBJ_EVENT_GFX_")
# The maps whose variable Pokémon are legendaries (SetMonotypeSpotGfx, SetMonotypeLegendaryGfx): what each one's is.
LEGENDS = {"TerraCave_End": "a storm's legendary", "MarineCave_End": "a storm's legendary",
           "SkyPillar_Top": "your type's own legendary", "SootopolisCity": "your type's own legendary"}
LEGENDS |= dict.fromkeys(("DesertRuins", "IslandCave", "AncientTomb", "CaveOfOrigin_B1F"), "a legendary of your type")


def waits(folder: str, entry: dict) -> bool:
    """Whether this entry of a map's file is something a player came for: a legendary, a trial's guardian, the totem.
    (The same as `shows` names them.)"""
    if "_VAR_" not in entry["graphics_id"]:
        return False
    return (entry["script"] in ("Common_EventScript_TrialGuardian", "Common_EventScript_DenTotem")
            or folder in LEGENDS and int(entry["graphics_id"].rsplit("_", 1)[1], 16) < 2)


def shows(g: Game, folder: str, number: int, live: dict | None = None) -> tuple[str, str]:
    """(name, what the hack knows of them) for entry `number` (from 0) of `folder`'s file, whose picture a variable
    chooses (OBJ_EVENT_GFX_VAR_0 to VAR_F, set by the map's script). The picture is the one on screen (`live`, one of
    Game.objects); off screen on your own map, the variable's; on another map the variable holds some other map's."""
    entry = area(folder).json["object_events"][number]
    slot, script = int(entry["graphics_id"].rsplit("_", 1)[1], 16), entry["script"]
    value = live["gfx"] if live else 0
    if not live and folder == g.map_folder():  # VAR_OBJ_GFX_ID_0 is 0x4010
        value = struct.unpack("<H", g.e.read(g.save1() + g.vars_at + 2 * (0x10 + slot), 2))[0]
    picture = GFX_NAMES.get(value, "") if value else ""  # (0: never set)
    species = {squash(n): n for n in gba.SPECIES_NAMES.values()}
    pokemon = gba.SPECIES_NAMES.get(value & 0xFFF) if value & 0x4000 else species.get(squash(picture))  # OBJ_EVENT_MON
    if script == "Common_EventScript_TrialGuardian":
        site = trial(g)
        return pokemon or (site[1] if site and site[0] == folder else "a Pokémon"), "your type's guardian: go(to=\"guardian\")"
    if script == "Common_EventScript_DenTotem":
        return pokemon or "a Pokémon", "today's totem"
    if folder in LEGENDS and slot < 2:
        return pokemon or "a Pokémon", LEGENDS[folder]
    if slot == 4 and script != "0x0":  # (0x0: the things in the two bedrooms)
        return "your mentor", ""
    rival = rival_name(g)
    if picture.startswith("RIVAL_"):
        return (f"your rival {rival}" if rival in picture else "someone who looks like you"), ""
    if not picture and (script.endswith("_Rival") or slot == 3 and script == "0x0"):  # (slot 3: the rival on a bike)
        return f"your rival {rival}", ""
    if script == "NULL":  # Route 117's two
        return pokemon or "a Pokémon", "yours, at the Day Care"
    if pokemon:
        return pokemon, ""
    return {"BARD": "old man"}.get(picture, re.sub(r"(_[MF0-9])+$", "", picture).replace("_", " ").lower()) or "someone", ""


# Things the map files hold as unseen "people" with someone's picture: what they are, by their script.
PROPS = {"CheckStolenSub": "the stolen submarine's hull", "MagmaNote": "a note", "Letter": "a letter"}


def prop(entry: dict) -> str:
    """What an invisible entry of a map's file is, or "". (The submarine read "rival brendan" to 49 games, TLS-037.)"""
    return PROPS.get(entry["script"].rpartition("EventScript_")[2], "") if entry["movement_type"] == "MOVEMENT_TYPE_INVISIBLE" else ""


GYM_TOWNS = ("Rustboro City", "Dewford Town", "Mauville City", "Lavaridge Town", "Petalburg City", "Fortree City", "Mossdeep City", "Sootopolis City")


# The late gifts' columns, each (Badges, who gives its Mega Stone), as the game's own table has them.
POWER_UPS = [(int(count), giver) for count, giver in re.findall(r"\{(\d+), POWER_UP_(MENTOR|DEN)\}", source("src/monotype/data/power_ups.h"))]


def stone_tip(g: Game) -> str:
    """A Mega Stone the mentor still owes, and the talks that hand it over (the callers of Common_EventScript_PowerUps)."""
    var = lambda name: struct.unpack("<H", g.e.read(g.save1() + g.vars_at + 2 * (VAR_IDS[name] - 0x4000), 2))[0]
    owed = any(giver == "MENTOR" and g.badges() >= count and not var("VAR_MONOTYPE_POWER_UPS") >> column & 1
               for column, (count, giver) in enumerate(POWER_UPS))
    if not owed or not var("VAR_MONOTYPE"):  # no type, no mentor
        return ""
    return (" Your mentor has a Mega Stone for you (it needs room in the Bag). They hand it over after a scene in a Pokémon Center,"
            " after their advice before a Gym, or in the TOTEM DEN, where they are at any time: go(to=\"TOTEM DEN\"), then `interact`"
            " with your mentor, near the way in. The talk after a lost fight and the goodbye in Littleroot do not hand it over.")


def gym_tip(g: Game) -> str:
    """What waits with the mentor: their advice for the next Gym (gym_advice) and a Mega Stone they owe (stone_tip)."""
    return gym_advice(g) + stone_tip(g)


def gym_advice(g: Game) -> str:
    """The mentor's advice for the next Gym (src/monotype/mentor.c, SetUpMonotypeGymTip): once per Gym, in that Gym's
    town's Pokémon Center until the Badge is won. Roxanne's is part of the first talk, in Oldale."""
    gym = g.first_missing()  # as the quest log picks it
    heard = struct.unpack("<H", g.e.read(g.save1() + g.vars_at + 2 * 0xA1, 2))[0] >> 8  # VAR_MONOTYPE_GYM_TIPS: bits 8 to 15
    if gym == 0 or gym >= len(GYM_TOWNS) or heard >> gym & 1:  # (past the last Gym there is a town for, none is said)
        return ""
    return (f" Before that Gym: your mentor waits inside {GYM_TOWNS[gym]}'s Pokémon Center with advice: which Pokémon of your type"
            " to catch for it, where, and which TMs from the Poké Mart to teach them (walk in, `look`, `interact` with them). If you lose to a Leader it costs no money, and your mentor"
            " speaks to you where you wake: \"Straight back to the LEADER?\", answered Yes, puts you at the Gym's door."
            " After a lost fight with your rival your mentor speaks there too (their type, and one answer to the Pokémon that beat you).")


def rival_waits(g: Game) -> str:
    """A rival fight in Rustboro not yet won, after the story has gone past it: it can still be had (nothing needs it)."""
    if (g.flag(FLAG_IDS["FLAG_MET_RIVAL_RUSTBORO"]) and not g.flag(FLAG_IDS["FLAG_DEFEATED_RIVAL_RUSTBORO"])
            and not g.flag(FLAG_IDS["FLAG_HIDE_RUSTBORO_CITY_RIVAL"]) and g.flag(FLAG_IDS["FLAG_VISITED_DEWFORD_TOWN"])):
        return (f" Your rival {rival_name(g)} still waits in Rustboro City for the fight you haven't won: go(to=\"RustboroCity 16,50\") and"
                " `interact` if you want it (the story does not need it).")
    return ""


LEADER_NAMES = ("ROXANNE", "BRAWLY", "WATTSON", "FLANNERY", "NORMAN", "WINONA", "TATE_AND_LIZA", "JUAN")


def mentor_center(g: Game) -> str:
    """The Pokémon Center where your mentor waits now, in the quest log's order (GetMentorMeeting, src/monotype/mentor.c):
    for a scene of the story, else with the advice for the next Gym (gym_advice); "" if they wait nowhere."""
    scene = struct.unpack("<H", g.e.read(g.save1() + g.vars_at + 2 * (VAR_IDS["VAR_MONOTYPE_MENTOR"] - 0x4000), 2))[0]
    while scene + 1 < len(SCENE_BADGES) and g.badges() >= SCENE_BADGES[scene + 1]:
        scene += 1
    town = SCENE_TOWNS[scene].title() if scene < len(SCENE_BADGES) and g.badges() >= SCENE_BADGES[scene] else ""
    if not town and gym_advice(g):
        town = GYM_TOWNS[g.first_missing()]
    return town.replace(" ", "") + "_PokemonCenter_1F" if town else ""


SCENE_BADGES = [int(n) for n in re.search(r"sSceneBadges\[MENTOR_SCENES\] = \{([\d, ]+)\}", source("src/monotype/mentor.c"))[1].split(",")]
SCENE_TOWNS = re.findall(r'"(.*?)"', re.search(r"sMentorTowns\[MENTOR_SCENES\] =\s*\{(.*?)\};", source("src/monotype/data/quests.h"), re.S)[1])


# Where your rival is met, in the story's order: {the label's middle (MAY_ROUTE_110): (map, the flag that hides them there,
# or None where a step on a trigger starts the battle)}.
RIVAL_SPOTS = {"ROUTE_103": ("Route103", "FLAG_HIDE_ROUTE_103_RIVAL"), "RUSTBORO": ("RustboroCity", "FLAG_HIDE_RUSTBORO_CITY_RIVAL"),
               "ROUTE_104": ("Route104", "FLAG_HIDE_ROUTE_104_RIVAL"), "ROUTE_110": ("Route110", None), "ROUTE_119": ("Route119", None),
               "LILYCOVE": ("LilycoveCity", "FLAG_HIDE_LILYCOVE_CITY_RIVAL"), "EVER_GRANDE": ("EverGrandeCity", "FLAG_HIDE_EVER_GRANDE_CITY_RIVAL")}


def rival_name(g: Game) -> str:
    return "MAY" if g.u8(g.save2() + 8) == 0 else "BRENDAN"  # gSaveBlock2Ptr->playerGender, 0: a boy


def rival_spot(key: str) -> tuple:
    """One of RIVAL_SPOTS as a target of `go`: ("person", map, number in the map's file) or ("tile", map, (x, y))."""
    folder, flag = RIVAL_SPOTS[key]
    a = area(folder)
    if flag:
        return "person", folder, next(n for n, o in enumerate(a.json["object_events"]) if o["flag"] == flag)
    steps = sorted((c["x"], c["y"]) for c in a.json["coord_events"] if "RivalTrigger" in c.get("script", ""))
    return "tile", folder, steps[len(steps) // 2]


def rival_now(g: Game) -> str:
    """The key of RIVAL_SPOTS where your rival is in the story now: a battle still to be fought, or "" if none waits."""
    var = lambda name: struct.unpack("<H", g.e.read(g.save1() + g.vars_at + 2 * (VAR_IDS[name] - 0x4000), 2))[0]
    shown = lambda key: not g.flag(FLAG_IDS[RIVAL_SPOTS[key][1]])
    beaten = lambda key: any(g.beaten(f"{rival_name(g)}_{key}_{s}") for s in ("TREECKO", "TORCHIC", "MUDKIP"))
    if not g.flag(FLAG_IDS["FLAG_SYS_POKEDEX_GET"]):
        return "ROUTE_103"
    if g.badges() >= len(g.badge_flags) and shown("EVER_GRANDE"):
        return "EVER_GRANDE"
    if g.flag(FLAG_IDS["FLAG_DELIVERED_DEVON_GOODS"]) and not var("VAR_ROUTE110_STATE"):
        return "ROUTE_110"
    if g.flag(0x37A) and not var("VAR_ROUTE119_STATE"):  # Team Aqua has left the Weather Institute
        return "ROUTE_119"
    if g.badges() >= 6 and shown("LILYCOVE"):  # (beaten, they stay there and talk)
        return "LILYCOVE"
    if not beaten("RUSTBORO"):
        return next((key for key in ("RUSTBORO", "ROUTE_104") if shown(key)), "")
    return ""


def rematch(g: Game, label: str) -> str:
    """What talking to a Gym Leader you have beaten brings now, as their Gym's script decides it
    (app/data/maps/*_Gym*/scripts.inc), or "" for anyone else and for a first battle. `label` is what `go` calls them:
    "WINONA_1", but "Norman", whose script starts with no battle."""
    gym = next((i for i, leader in enumerate(LEADER_NAMES) if squash(label) in (squash(leader), squash(leader) + "1")), None)
    if gym is None or "_Gym" not in g.map_folder() or not g.beaten(LEADER_NAMES[gym] + "_1"):  # (Wattson outside his: the favour)
        return ""
    if not g.badge(BADGE_PLACE["RAIN"]):  # what the Gyms' scripts ask (FLAG_BADGE08_GET)
        return f" No rematch yet: the Leaders give one once you have all {len(g.badge_flags)} Badges."
    var = lambda at: struct.unpack("<H", g.e.read(g.save1() + g.vars_at + 2 * (at - 0x4000), 2))[0]
    if LEADER_NAMES[gym] == "WATTSON" and not g.flag(FLAG_IDS["FLAG_GOT_TM_THUNDERBOLT_FROM_WATTSON"]):
        if not g.flag(FLAG_IDS["FLAG_GOT_BASEMENT_KEY_FROM_WATTSON"]):
            return (" Before his rematch comes his favour: `interact` once and he gives the BASEMENT KEY, then `interact` again "
                    "(the errand in New Mauville can wait).")
        if var(0x40BA) == 2:  # VAR_NEW_MAUVILLE_STATE: the generator is off
            return " New Mauville is done: `interact` once for his thanks and a TM, then `interact` again for the rematch."
    if g.flag(FLAG_IDS[f"FLAG_DAILY_GYM_REMATCH_{gym + 1}"]):
        return " No rematch today, one a day: `interact` only talks. Tomorrow again."
    won = g.flag(g.trainer_flags + TRAINER_IDS[LEADER_NAMES[gym] + "_5"])
    return (" A rematch waits: `interact` and answer Yes."
            + (" (You have won theirs before: for the League it counted then.)" if won and not g.flag(0x45) else ""))


def story(g: Game) -> str:
    """What the story still wants before the road ahead opens, or ""."""
    if not g.flag(FLAG_IDS["FLAG_SYS_POKEDEX_GET"]):
        return (" But first: your rival stands at the north end of Route 103, near (10, 3). Walk up to them and `interact` (a battle; before every fight with your rival or with Wally your team is healed),"
                " then go back to Prof. Birch's lab in Littleroot for the Pokédex. Until then the man in Oldale blocks the way west.")
    # Ten Haiku runs (Dec 17) spent seven sessions each at Petalburg's west exit: the boy there walks you back to the Gym until you go in.
    if not g.badges() and not struct.unpack("<H", g.e.read(g.save1() + g.vars_at + 2 * 0x57, 2))[0]:  # VAR_PETALBURG_CITY_STATE
        return (" But first: go into Petalburg City's Gym (go(to=\"PetalburgCity_Gym\")) and talk to the leader inside; a boy comes in"
                " and you show him how to catch a Pokémon. Until then the boy at Petalburg's west exit walks you back to the Gym.")
    every = len(g.badge_flags)
    if g.badges() == every and g.flag(FLAG_IDS["FLAG_SYS_GAME_CLEAR"]):
        return " The Champion is beaten and the credits have run: the story is finished. What is left is yours to choose."
    if g.badges() == every and g.flag(0x45):
        # Dec 19: ten runs asked for DRAKE or WALLACE by name and got "No way", or were walked to the Cave of Origin's Wallace
        return (" go(to=\"WALLACE\") walks the whole way, one stretch a call: through Victory Road, to your rival before the League's door (a boss battle), "
                "past the lobby's guards, then room after room; each of the five is a boss battle of yours, and after a loss all five wait again. "
                "Before the rooms: `heal` and `buy` in the lobby (EverGrandeCity_PokemonLeague_1F); inside there is no Center, but your team is healed after each of the first four rooms.")
    if g.badges() == every and not g.flag(0x45):  # FLAG_LEAGUE_GATE_OPEN: the official at Victory Road's door (docs/DESIGN.md, Decided Dec 18)
        spots = sum(g.flag(f) for f in (0x41, 0x1BB, 0x1BC, 0x1BD, 0x1BE, 0x1BF))  # Cave of Origin, the three Regi chambers, Marine and Terra Cave
        leaders = LEADER_NAMES
        vouch = sum(g.flag(g.trainer_flags + TRAINER_IDS[leader + "_5"]) for leader in leaders)
        open_now = ", ".join(l for l in leaders if not g.flag(g.trainer_flags + TRAINER_IDS[l + "_5"]))
        if spots < 3 or vouch < 4:
            up = storm(g)  # (Dec 18: eight runs took an ended storm for a closed road, and tried to teach Dive)
            weather = (f"A storm is up now on {up[0]} and stays there until its legendary is caught or beaten: go(to=\"storm\") walks (and Surfs) to its "
                       f"{'dark patch' if up[3] else 'cave mouth'} and says what comes next" +
                       (" (that one lies above a muddy slope: it takes the Mach Bike, and go says where to get it)" if up[:2] == ("Route115", 36) else "") + ". "
                       if up else "No storm is up now: ask him for one (it then stays until its legendary is caught or beaten). ")
            return (f" But first the League asks two things (its official turns you back at Victory Road until both are done). (1) Face three legendary Pokémon, "
                    f"catch or beat them: {spots} of 3 so far. " + ("" if g.flag(0x41) else "One waits in the Cave of Origin: `fly` to Sootopolis, "
                    "go(to=\"CaveOfOrigin_B1F 9,13\") (it rests there) and `interact`. ") + "For the others, "
                    "go(to=\"Route119_WeatherInstitute_2F\"), then go(to=\"WeatherScientist\") and `interact` (upstairs, not the men on 1F; again if he first hands you "
                    "something): he names the route where a storm hides a cave "
                    "(on land a cave mouth, at sea a dark patch to DIVE into); inside, a boss fights you before the legendary: in the last room walk along "
                    "its bottom row (go(to=\"TerraCave_End 17,26\"), or go(to=\"MarineCave_End 9,26\")), the legendary wakes as you pass. " + weather +
                    "Surf and Dive work with the Badges alone, for a team of any type: no Pokémon has to learn them (the HMs can't be taught and are not needed). "
                    "(Three more sleep in the sealed ruins; the quest log's LEGENDS entry says how their doors open, but go has no route into the Sealed Chamber.) "
                    "Two Team Magma or Aqua grunts stand at each of the six spots (Lv48-54): fight them, they are the experience for the League. "
                    + ("(2) The four Gym Leader rematches are won: nothing more to do there." if vouch >= 4 else
                       f"(2) Win four Gym Leader rematches: {vouch} of 4 so far. Go into a Gym you have beaten, go(to=\"<the Leader>\"), `interact`, answer Yes "
                       "(six Pokémon around level 60; a lost rematch can be tried again at once; a Leader you have beaten only talks). "
                       f"Not yet won: {open_now}. START > QUESTS lists both."))
    steps = {1: STORY_STEPS_1, 2: STORY_STEPS_2, 3: STORY_STEPS_3, 5: STORY_STEPS_5, 6: STORY_STEPS, 7: STORY_STEPS_7}.get(g.badges(), [])
    done = max((i for i, (flag, _) in enumerate(steps) if g.flag(flag)), default=-1)  # a later step done: the earlier ones are behind you
    left = [what for flag, what in steps[done + 1:]]
    if g.badges() == 7 and g.flag(0x137) and not g.flag(0x138):  # after the Cave of Origin, until Wallace's HM Waterfall
        # By VAR_SKY_PILLAR_STATE: five runs (Dec 18) went back up the Sky Pillar after Sootopolis's scene, as one fixed hint said.
        sky = struct.unpack("<H", g.e.read(g.save1() + g.vars_at + 2 * 0xCA, 2))[0]
        # (Dec 18: five runs with all three trials done read "pass the three trials" and searched for a fourth)
        done = struct.unpack("<H", g.e.read(g.save1() + g.vars_at + 2 * 0x9B, 2))[0] >= 3  # VAR_MONOTYPE_TRIALS
        left = [(("your three trials are done: " if done else "pass the three trials (the summit is silent until all three are done), then ") +
                 "climb the Sky Pillar (its door is on Route 131, east of Pacifidlog): go(to=\"SkyPillar_Top\"), then go(to=\"SkyPillar_Top 14,8\"): "
                 "the scene starts as you walk up to the one asleep there" if sky == 0 else
                 "go back to Sootopolis City (go(to=\"SootopolisCity\")): the scene there plays as you arrive" if sky == 1 else
                 "go(to=\"SootopolisCity\") first. Only once you stand in the city: go(to=\"Archie\"), `interact`; go(to=\"Maxie\"), `interact`: "
                 "they leave. Then go(to=\"Wallace\") and `interact`: he gives HM Waterfall and the Gym opens. (Your legendary waits on the Sky Pillar's top "
                 "now, but its floors have cracked and only the Mach Bike crosses them: leave it.)")]
    # Seven of ten runs (Dec 17) reached Badge 7 with no trial done, then searched whole routes for the first guardian.
    site = trial(g)
    quest = (f" A trial is open (all three are needed before the Sky Pillar): go(to=\"guardian\") walks to the {site[1].title()} that waits in {site[0]}; "
             "`interact`, then beat it or `catch` it: it is yours either way (in the PC if your party is full)." if site else "")
    if site and site[0] == "NewMauville_Inside" and not g.flag(0xD0):  # FLAG_GOT_BASEMENT_KEY_FROM_WATTSON (Electric and Steel waited at the door)
        quest += (" New Mauville's door is locked: first go(to=\"MauvilleCity\"), and once there go(to=\"Wattson\") (he stands outside) and `interact`: "
                  "he gives the BASEMENT KEY. At the door answer Yes.")
    quest += rival_waits(g)
    if not left:
        return quest
    after = " After it: " + "; then ".join(left[1:]) + "." if left[1:] else ""
    return " The story's next step (nothing later opens before it is done, so do not try the later ones first): " + left[0] + "." + after + quest


STORY_WHEN = re.findall(r"STEP_(\w+),", re.search(r"enum\n\{\n(    STEP_ALWAYS,.*?)\};", source("src/monotype/data/quests.h"), re.S)[1])


def story_steps(rom: bytes, at: int) -> list[tuple[int, str, int, int, str]]:
    """The quest log's story table as the built ROM holds it (sStorySteps, src/monotype/data/quests.h; `at` is its address):
    (Badges held, `when`, the flag or variable that ends the step, the variable's value, the text). Its last row is never done."""
    steps, at = [], at - gba.ROM_START
    while not steps or steps[-1][1:3] != ("ALWAYS", 0):
        badges, when, done, value, text = struct.unpack_from("<BBHHxxI", rom, at)
        text -= gba.ROM_START
        # {STR_VAR_2} and {STR_VAR_3}, which decode leaves out, go through as <2> and <3>
        raw = rom[text:rom.index(b"\xff", text)].replace(b"\xfd\x03", b"\x85\xa3\x86").replace(b"\xfd\x04", b"\x85\xa4\x86")
        steps.append((badges, STORY_WHEN[when], done, value, decode(raw)))
        at += 12
    return steps


# The types that get one Pokémon for nothing from the aide in Petalburg's Center before the first Badge (IsMonotypeGiftWaiting).
GIFT_TYPES = re.findall(r"TYPE_(\w+)", re.search(r"sGiftTypes\[\] = \{(.*?)\}", source("src/monotype/monotype.c"))[1])


def _trial_adds() -> tuple[dict[str, str], str]:
    """What the quest log puts after the open trial's line (src/monotype/mentor.c): {map folder: where on it the guardian
    stands} (GetTrialSpot) and who has New Mauville's key. (`state` left both out, TLS-071.)"""
    code = source("src/monotype/mentor.c")
    plain = lambda text: re.sub(r"\\[nlp]", " ", text)
    spots = code[code.index("static const u8 *GetTrialSpot("):code.index("static void AppendTrialSpot(")]
    spots = {MAP_IDS[m]: plain(text) for m, text in re.findall(r'case (MAP_\w+):\s*return COMPOUND_STRING\("(.*?)"\);', spots)}
    key = re.search(r'COMPOUND_STRING\("\\p(WATTSON [^"]*)"\)', code)
    assert spots and key, "src/monotype/mentor.c: the trial's spot or WATTSON's key reads differently now: fit _trial_adds to it"
    return spots, plain(key[1])


TRIAL_SPOTS, TRIAL_KEY = _trial_adds()


def after_trial(g: Game, site: tuple) -> str:
    """The quest log's sentences after the trial's line, for the guardian `site` (trial)."""
    said = [TRIAL_SPOTS.get(site[0], "")]
    if site[0] == "NewMauville_Inside" and ITEM_IDS["BASEMENT_KEY"] not in [i for i, _ in g.bag()["Key Items"]]:
        said.append(TRIAL_KEY)
    return "".join(" " + line for line in said if line)


def next_step(g: Game) -> str:
    """The quest log's first line, as START > QUESTS shows it now. (Dec 23: `state` gave only the Badge's line, so players
    circled Lilycove for hours where the log itself says "Climb MT. PYRE".)"""
    badges, every = g.first_missing(), len(g.badge_flags)  # by the first Badge missing, as the game picks the step
    var = lambda at: struct.unpack("<H", g.e.read(g.save1() + g.vars_at + 2 * (at & 0xFFF), 2))[0]
    try:
        here = g.map_folder()
    except (KeyError, StopIteration):
        here = ""
    clear = g.flag(FLAG_IDS["FLAG_SYS_GAME_CLEAR"])
    # The Hall of Fame first: its script clears the Elite Four's flags, so during the credits `state` read "0 of 4, SIDNEY next".
    if badges == every and here == "EverGrandeCity_HallOfFame":
        return "You are the CHAMPION! The credits come next."
    # BufferLeagueStep, which the log asks first. (`state` puts "Next: " before this.) After the credits only the rooms
    # have a next one, on another round.
    if badges == every and (here in LEAGUE or here.startswith("EverGrandeCity_Hall")) and not (clear and here == LEAGUE_HALL):
        if here == LEAGUE_HALL:
            return "The ELITE FOUR wait behind the door in this hall. Beyond it there is no shop: stock up on REVIVES first."
        beaten = next((i for i in range(4) if not g.flag(0x4FB + i)), 4)
        if beaten == 4 and not clear and g.flag(g.trainer_flags + TRAINER_IDS["WALLACE"]):
            return "WALLACE is beaten: the League is won. `advance` plays the ending on to the Hall of Fame."
        return (("You are the CHAMPION, on another round of the League. " if clear else "")
                + f"{('SIDNEY and his DARK types', 'PHOEBE and her GHOST types', 'GLACIA and her ICE types', 'DRAKE and his DRAGON types', 'WALLACE, the CHAMPION')[beaten]}. "
                f"ELITE FOUR beaten: {beaten} of 4. Your team is healed after each win. If you lose, you start again at SIDNEY.")
    spots = sum(g.flag(f) for f in (0x41, 0x1BB, 0x1BC, 0x1BD, 0x1BE, 0x1BF))
    again = sum(g.flag(g.trainer_flags + TRAINER_IDS[leader + "_5"]) for leader in LEADER_NAMES)
    if badges == every and not clear and not g.flag(0x45):  # FLAG_LEAGUE_GATE_OPEN
        if spots < 3 or again < 4:
            left = ", ".join(leader.replace("_", " ").replace("TATE AND LIZA", "TATE and LIZA") for leader in LEADER_NAMES
                             if not g.flag(g.trainer_flags + TRAINER_IDS[leader + "_5"]))
            text = "VICTORY ROAD opens once you have faced 3 legendary POKéMON and beaten 4 GYM LEADERS again. "
            text += f"Legends faced: {spots} of 3. The quest log's LEGENDS entry (`keys` \"START\", QUESTS, then DOWN) says where they wait. " if spots < 3 else f"Legends faced: {spots}. That is enough. "
            return text + (f"LEADERS beaten again: {again} of 4. They wait in their GYMS. Still to face: {left}." if again < 4
                           else f"LEADERS beaten again: {again}. That is enough.")
    if clear:
        badges = every + 1  # STEP_AFTER_CREDITS
    hidden = {"GIFT_WAITING": not (g.status.get("type", "") in GIFT_TYPES and not g.badges() and not g.flag(FLAG_IDS["FLAG_RECEIVED_PETALBURG_GIFT"])),
              "IN_CAVERN": not here.startswith("SeafloorCavern_"), "REMATCHES": again >= every, "SPOTS": spots >= 6}
    for held, when, done, value, text in story_steps(g.e.rom, g.at["sStorySteps"]):  # as StoryStepDone (src/monotype/mentor.c) asks
        if held != badges or hidden.get(when, False) or (when not in ("REMATCHES", "SPOTS") and (var(done) >= value if done >= 0x4000 else done and g.flag(done))):
            continue
        site = trial(g) if when == "TRIALS" else None
        return text.replace("<2>", str({"REMATCHES": again, "SPOTS": spots}.get(when, var(0x9B)))).replace(
            "<3>", f"{site[1].replace('_', ' ')}, waiting in {site[0]}.{after_trial(g, site)}" if site else "a guardian.")
    raise AssertionError("sStorySteps has no step for this moment")


def way(g: Game) -> str:
    """What a blocked road's message says of the story: the next step, or who to ask for it."""
    return " Read what people here say, `state` for the quest log's line, or ask with `hint`." if ASK_HINTS else story(g)
