"""The tools for wild Pokémon: `train` and `catch`.
Needs common, travel, battles, replies and Game."""

import time

from .common import CALL_SECONDS, ITEM_NAMES, OUTCOMES, squash
from .game import game
from .replies import report
from .travel import go
from .battles import auto_battle, battle, prompt, settle, tell


def train(name: str, move: int = 0, battles: int = 10, until_level: int = 0) -> str:
    """Train your first Pokémon on the wild Pokémon of this map, one battle after another in one call, with
    its best attack (or move `move`, 1-4). Stops after `battles` battles (at most 30), at `until_level`,
    under half its HP, when no wild Pokémon shows, or at a question. `lead` chooses who trains."""
    g = game(name)
    first, fought, last, why, foes = None, 0, "", "", []
    deadline = time.monotonic() + CALL_SECONDS
    for _ in range(max(1, min(battles, 30))):
        if time.monotonic() > deadline:
            why = f" Stopped: {CALL_SECONDS // 60} minutes are up. Call it again to go on."
            break
        mine = g.party()[0]
        first = first or f"{mine['name']} Lv{mine['level']}"
        if mine["hp"] * 2 < mine["max_hp"]:
            why = f" Stopped: {mine['name']} is at {mine['hp']}/{mine['max_hp']} HP. Heal it, or `lead` another."
            break
        if until_level and mine["level"] >= until_level:
            break
        last = go(name, "wild")
        if not g.in_battle() and "showed up" in last:
            last = go(name, "wild")  # they come back after a moment: one more walk through the grass
        if not g.in_battle():
            break
        foe = g.battler(1)
        if (g.status.get("type") in foe["types"] and foe["species"] not in {m["species"] for m in g.party()} | set(g.status.get("owned", [])) | getattr(g, "offered", set())
                and g.bag()["Poké Balls"]):  # a player would look twice (Dec 23: it beat the Goomy a Dragon player was after)
            g.offered = getattr(g, "offered", set()) | {foe["species"]}
            last = f"A wild {foe['name']} of your type, which you don't have: `catch` it, or battle(action=\"auto\").\n" + report(g, *g.advance())
            break
        fought += 1
        foes.append(foe["level"])
        if move:
            for _ in range(8):
                last = battle(name, f"fight {move}", 10)
                if not g.in_battle() or "Choose with `battle`" not in last or g.battler(0)["hp"] * 2 < g.battler(0)["max_hp"]:
                    break
        else:
            heard: list[str] = []
            _, last = auto_battle(name, g)
            last = last or settle(name, g, *g.advance(), heard) or "You can move"
        if g.in_battle() or "You can move" not in last:
            break
    else:
        last = ""
    mine = g.party()[0]
    team = ", ".join(f"{m['name']} Lv{m['level']} HP {m['hp']}/{m['max_hp']}" for m in g.party())
    if foes and max(foes) + 8 <= mine["level"]:  # said because agents ground for hours on the first routes
        why += (f" The wild Pokémon here are Lv{min(foes)}-{max(foes)}: far too weak to train a Lv{mine['level']}, each gives almost nothing."
                " Train where they are near your level (later routes and caves), or on trainers.")
    return f"Trained: {fought} wild battles, {first} -> {mine['name']} Lv{mine['level']}.{why} Team: {team}." + (f"\nStopped here:\n{last}" if last else "")


def catch(name: str, pokemon: str = "") -> str:
    """Catch a wild Pokémon in one call: the one you are fighting, or first walk into `pokemon` (a species
    in view; "" for the nearest wild one). It is weakened, then your Balls are thrown until it is caught,
    faints or flees. Needs Balls in the bag."""
    g = game(name)
    heard: list[str] = []
    for _ in range(4):
        if not g.in_battle():
            last = go(name, pokemon or "wild", fight=False)
            if not g.in_battle():
                return last
        wrong = pokemon and squash(pokemon) not in ("wild", squash(g.battler(1)["name"]))
        if not g.u32(g.at["gBattleTypeFlags"]) & 8 and not wrong:
            break
        g.offered = getattr(g, "offered", set()) | {g.battler(1)["species"]}
        stop = settle(name, g, *g.advance(), heard)  # a trainer saw you, or another wild Pokémon walked in: that fight first
        if stop:
            return tell(g, heard) + stop
    else:
        return tell(g, heard) + "Trainers kept stepping in. " + report(g, *g.advance())
    target, throws, tried, last = g.battler(1), 0, set(), ""
    for _ in range(30):
        why, said = g.advance()
        if not g.in_battle():
            break
        if prompt(name, g, why, said, tried):
            continue
        if "HandleInputChooseAction" not in why:
            return report(g, why, said)
        tried = set()
        me, foe = g.battler(0), g.battler(1)
        # The Master Ball only when it was asked for by name (Psychic's went on a Reuniclus, Dec 23)
        balls = sorted(((n, i) for i, n in g.bag()["Poké Balls"] if ITEM_NAMES[i] != "MASTER_BALL"), reverse=True)
        if not balls:
            return ((f"{throws} Balls thrown, all gone" if throws else "No Balls in the bag") + ": buy some at a Mart. The battle is still on.\n") + report(g, why, said)
        hits = sorted((g.move_value(m, me["types"], foe["types"]), i) for i, (m, pp) in enumerate(me["moves"], 1) if pp)
        # Not one that could knock it out, a critical hit included ("won, 0 Balls thrown": a dozen reports, Dec 23)
        hits = [h for h in hits if h[0] > 0 and ((0.4 * me["level"] + 2) * h[0] / 50 + 2) * 2 < foe["hp"]]
        if foe["hp"] * 2 > foe["max_hp"] and hits and me["level"] < foe["level"] + 12 and throws == 0:
            last = battle(name, f"fight {hits[0][1]}")  # the weakest attack that works, until it is under half
        else:
            last = battle(name, f"ball {ITEM_NAMES[balls[0][1]]}")
            if "(Nothing was used" in (last if isinstance(last, str) else str(last[0])):
                # it is out of reach (Bounce, Dig, Fly): the game gives the Ball back, so let its turn pass
                # (Dec 23: "15 Balls thrown" with none gone, in three runs)
                if hits:
                    last = battle(name, f"fight {hits[0][1]}")
                    continue
                break
            throws += 1
            if throws >= 15:
                break
    outcome = OUTCOMES.get(g.u8(g.at["gBattleOutcome"]) & 0x7F, "?") if not g.in_battle() else "still fighting"
    rest = settle(name, g, *g.advance(), heard) if not g.in_battle() else report(g, *g.advance())
    boxed = next((" " + h for h in heard if h.startswith("(Your party is full")), "")
    return (f"{target['name']} Lv{target['level']}: {'caught' if outcome == 'caught' else outcome}, {throws} Balls thrown.{boxed} "
            f"Party: {g.brief(g.party())}." + ("".join(f" {m['name']} fainted." for m in g.party() if not m["hp"])) + "\n" + (rest or report(g, "free", [])))
