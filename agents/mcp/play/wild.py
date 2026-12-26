"""The tools for wild Pokémon: `train` and `catch`.
Needs common, travel, services, battles, replies and Game."""

import time

from .common import CALL_SECONDS, ITEM_NAMES, MOVE_NAMES, OUTCOMES, squash
from .game import game
from .replies import report
from .travel import go
from .services import plain
from .battles import auto_battle, battle, prompt, settle, tell

gba = None  # mcp_server, set by play_tools.register()


def train(name: str, move: int = 0, battles: int = 10, until_level: int = 0) -> str:
    """Train your first Pokémon on the wild Pokémon of this map, one battle after another in one call, with
    its best attack (or move `move`, 1-4). Stops after `battles` battles (at most 30), at `until_level`,
    under half its HP, when no wild Pokémon shows, at a lost battle, or at a question. `lead` chooses who trains."""
    g = game(name)
    first, fought, last, why, foes = None, 0, "", "", []
    deadline = time.monotonic() + CALL_SECONDS
    for _ in range(max(1, min(battles, 30))):
        if time.monotonic() > deadline:
            why = " Stopped: this call's time is up. Call it again to go on."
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
        had, summary = g.money(), ""
        if move:
            for _ in range(8):
                last = battle(name, f"fight {move}", 10)
                if not g.in_battle() or "Choose with `battle`" not in last or g.battler(0)["hp"] * 2 < g.battler(0)["max_hp"]:
                    break
        else:
            heard: list[str] = []
            summary, last = auto_battle(name, g)
        # Read before `settle` fights anything else. A draw (both last Pokémon faint) whites you out like a loss.
        lost = not g.in_battle() and OUTCOMES.get(g.u8(g.at["gBattleOutcome"]) & 0x7F) in ("lost", "drew")
        if not move:
            last = last or settle(name, g, *g.advance(), heard) or "You can move"
        if lost:  # said here: the whiteout ends free in a Pokémon Center, which read like any other stop
            said = (summary, f"You lost and were taken to a Pokémon Center (-¥{had - g.money()}).", report(g, *g.advance()))
            last = "\n".join(line for line in said if line)
            break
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


def unweakened(me: dict, foe: dict, hits: list) -> str:
    """Why `catch` did not bring a wild Pokémon under half HP, and what a player can do about it."""
    who, swap = me["name"], 'send in {} one (`battle` "switch N"), then `catch` again.'
    if me["level"] >= foe["level"] + 12:
        return f"{who} is 12 or more levels over it and might knock it out: {swap.format('a weaker')}"
    if me["hp"] * 2 < me["max_hp"]:
        return f"{who} was under half HP: {swap.format('a healthier')}"
    if not hits:
        return f"{who} has no attack that is fit to weaken it: {swap.format('another')}"
    if all(h[0] >= foe["hp"] / 2 for h in hits):
        return f"any attack of {who} might knock it out: {swap.format('a weaker')}"
    if all(h[0] < foe["max_hp"] / 10 for h in hits):
        return f"{who}'s attacks barely scratch it: {swap.format('a stronger')}"
    if not any(foe["max_hp"] / 10 <= h[0] < foe["hp"] / 2 for h in hits):
        return f"{who}'s attacks either might knock it out or barely scratch it: {swap.format('another')}"
    return "it is still over half HP after three hits."


def catch(name: str, pokemon: str = "", balls: int = 5, ball: str = "", weaken: bool = True) -> str:
    """Catch a wild Pokémon in one call: the one you are fighting, or first walk into `pokemon` (a species
    in view; "" for the nearest wild one of your type, and where none is in view, none is walked into). It is
    weakened if that is safe, then at most `balls` Balls are thrown. Where it can't be weakened, no Ball is thrown:
    the reply says why, the battle still on. weaken=false throws at it as it is (the Master Ball needs no asking).
    It stops sooner, the battle still on, if your Pokémon faints or is under a third of its HP.
    ball: the one kind to throw, by name ("ULTRA_BALL", "MASTER_BALL"). Without it, whichever you have most
    of, never the Master Ball."""
    g = game(name)
    heard: list[str] = []
    want, has = plain(ball), {plain(ITEM_NAMES[i]): ITEM_NAMES[i] for i, _ in g.bag()["Poké Balls"]}
    if want and want not in has:
        raise gba.ToolError(f"No {ball} in the bag. Balls you have: {', '.join(has.values()) or 'none: ' + g.balls_from()}.")
    mine, unnamed = g.status.get("type"), squash(pokemon) in ("", "wild")
    walked, to = "", pokemon or "wild"  # walked: what was walked into where no battle was on and none was named
    for _ in range(4):
        if not g.in_battle():
            # Not the nearest of any type: a Seedot and a Wingull went to the PC for a Ball each, and a player that
            # thought a battle was still on the screen got a LAIRON (TLS-062).
            if unnamed and mine in gba.TYPE_NAMES.values():
                me, had_it = g.player(), {m["species"] for m in g.party()} | set(g.status.get("owned", []))
                seen = [o for o in g.objects() if o["wild"]]
                ours = [o for o in seen if mine in g.e.types_of(o["wild"])]
                if not ours:
                    others = ", ".join(sorted({f"{gba.SPECIES_NAMES.get(o['wild'], '?')} [{'/'.join(g.e.types_of(o['wild']))}]" for o in seen}))
                    return (tell(g, heard) + f"No battle is on and no wild {mine} Pokémon is in view, so none was walked into and no Ball "
                            f'thrown. In view: {others or "no wild Pokémon"}. `catch(pokemon="NAME")` takes one of another type all the '
                            'same; `go(to="wild")` walks into the grass until one comes out.\n' + report(g, *g.advance()))
                best = min(ours, key=lambda o: (o["wild"] in had_it, abs(o["x"] - me["x"]) + abs(o["y"] - me["y"])))
                walked = to = gba.SPECIES_NAMES.get(best["wild"], "?")
            last = go(name, to, fight=False)
            if not g.in_battle():
                return last
        wrong = (not unnamed and squash(pokemon) != squash(g.battler(1)["name"])
                 or walked and mine not in g.e.types_of(g.battler(1)["species"]))  # another walked into you on the way
        if not g.u32(g.at["gBattleTypeFlags"]) & 8 and not wrong:
            break
        g.offered = getattr(g, "offered", set()) | {g.battler(1)["species"]}
        stop = settle(name, g, *g.advance(), heard)  # a trainer saw you, or another wild Pokémon walked in: that fight first
        if stop:
            return tell(g, heard) + stop
    else:
        return tell(g, heard) + "Trainers kept stepping in. " + report(g, *g.advance())
    target = g.battler(1)
    stock = lambda: [(n, i) for i, n in g.bag()["Poké Balls"]  # the Master Ball only when asked for by name
                     if (plain(ITEM_NAMES[i]) == want if want else ITEM_NAMES[i] != "MASTER_BALL")]
    total = lambda: sum(n for n, _ in stock())
    first, well, had = total(), {m["id"] for m in g.party() if m["hp"]}, g.money()
    swings, acted, stop, rest, tried, shut = 0, False, "", "", set(), set()
    full, knocked = "", ""  # why it stayed over half HP through three hits; the attack of yours that knocked it out

    def attack(number: int, move: int) -> None:
        nonlocal knocked
        who = g.battler(0)["name"]
        battle(name, f"fight {number}")
        if not g.in_battle() or not g.battler(1)["hp"]:
            knocked = f"{who}'s {MOVE_NAMES.get(move, move)}"

    for _ in range(2 * balls + 20):
        why, said = g.advance()
        if not g.in_battle():
            break
        # A careful player stops to think when their Pokémon is down or nearly
        if acted and "PartyMenu" in why and not g.battler(0)["hp"]:
            stop, rest = "send another in, then `catch` again.", report(g, why, [])
            break
        if prompt(name, g, why, said, tried):
            continue
        if "HandleInputChooseAction" not in why:
            rest = report(g, why, said)
            break
        tried = set()
        me, foe = g.battler(0), g.battler(1)
        thrown = first - total()
        if acted and me["hp"] * 3 < me["max_hp"]:
            stop = f"{me['name']} is at {me['hp']}/{me['max_hp']} HP: switch or heal with `battle`, or `catch` again for one more Ball."
        elif thrown >= max(1, balls):
            stop = "That is the limit of this call: `catch` again, or give `balls`."
        elif not stock():
            stop = (f"No {has[want]} left." if want else
                    'Only Master Balls are left, and `catch` keeps those until asked: catch(ball="MASTER_BALL") throws one, and it never fails.'
                    if g.bag()["Poké Balls"] else f"No Balls left: {g.balls_from()}.")
        if stop:
            rest = report(g, why, [])
            break
        hits = sorted((d, i, m) for i, (m, pp) in enumerate(me["moves"], 1) if pp and m not in shut for d in [g.damage(m)] if d)
        # Weaken only when safe: no knock-out even with a critical hit, enough of a dent to be worth a turn ("lost, 0 Balls
        # thrown": turn after turn of a move that barely scratched), a healthy Pokémon, three turns at most.
        safe = [h for h in hits if foe["max_hp"] / 10 <= h[0] < foe["hp"] / 2]
        acted = True
        if (safe and weaken and want != "MASTERBALL" and not thrown and swings < 3 and foe["hp"] * 2 > foe["max_hp"] and me["hp"] * 2 >= me["max_hp"]
                and me["level"] < foe["level"] + 12):
            pick, turn = next((h for h in safe if h[0] >= foe["max_hp"] / 4), safe[-1]), g.u8(g.at["gBattleTurnCounter"])
            attack(*pick[1:])
            swings += 1
            if g.in_battle() and g.u8(g.at["gBattleTurnCounter"]) == turn and "ChooseMove" in g.controller(0):
                shut.add(pick[2])  # refused (Disable, Taunt, Torment)
            continue
        if weaken and not thrown and want != "MASTERBALL" and foe["hp"] * 2 > foe["max_hp"]:
            if not swings:  # said before the first Ball, not after the last: 785 Balls went that way (TLS-057)
                stop = f"it can't be weakened, so no Ball was thrown: {unweakened(me, foe, hits)} catch(weaken=false) throws at it as it is."
                rest = report(g, why, [])
                break
            full = unweakened(me, foe, hits)
        held = total()
        battle(name, f"ball {ITEM_NAMES[max(stock())[1]]}")
        if g.in_battle() and total() == held:
            # it is out of reach (Bounce, Dig, Fly): the game gives the Ball back, so let its turn pass
            # (Dec 23: "15 Balls thrown" with none gone, in three runs). Only with an attack that leaves it standing:
            # the weakest one knocked out a Diglett that came up first.
            if not hits or hits[0][0] >= foe["hp"] / 2:
                stop = ("A Ball can't reach it just now (Dig, Fly and the like), and no attack of yours is safe to pass the turn with: "
                        'use a status move or switch (`battle`), then `catch` again.')
                rest = report(g, *g.advance())
                break
            attack(*hits[0][1:])
    on = g.in_battle()
    outcome = "" if on else OUTCOMES.get(g.u8(g.at["gBattleOutcome"]) & 0x7F, "?")
    thrown = first - total()
    after = (rest or report(g, *g.advance())) if on else settle(name, g, *g.advance(), heard)
    gone = f" and were taken to a Pokémon Center (-¥{had - g.money()})" if outcome in ("lost", "drew") else ""
    ended = {"won": "it fainted", "lost": "you lost" + gone, "drew": "a draw (both last Pokémon fainted): you lost" + gone}
    result = "caught" if outcome == "caught" else "NOT caught, " + ("the battle is still on" if on else ended.get(outcome, outcome))
    left = ", ".join(f"{n} {ITEM_NAMES[i]}" for n, i in stock()) or "none"
    earlier = "".join(h + "\n" for h in heard if h.startswith("Beat ") or " against " in h)  # another fight on the way here
    if walked:
        earlier = f"(No battle was on: walked into a wild {mine} Pokémon, {walked}.)\n" + earlier
    boxed = next((" " + h for h in heard if h.startswith("(Your party is full")), "")
    fainted = "".join(f" {m['name']} fainted." for m in g.party() if not m["hp"] and m["id"] in well)
    note = ""
    if outcome == "won" and knocked:
        note = f"\n{knocked} knocked it out: it hit harder than worked out (a critical hit, an Ability or an item)."
    elif full and outcome != "caught":
        note = f"\nNot weakened: {full}"
    return (f"{earlier}{target['name']} Lv{target['level']}: {result}. Balls: {thrown} thrown, left {left}.{boxed} "
            f"Party: {g.brief(g.party())}.{fainted}" + (f"\nStopped: {stop}" if stop else "") + note + "\n" + (after or report(g, "free", [])))
