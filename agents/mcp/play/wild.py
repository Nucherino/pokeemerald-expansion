"""The tools for wild Pokémon: `train` and `catch`.
Needs common, travel, services, battles, replies and Game."""

import struct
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


# The one `catch` sends in to weaken: this many levels under the wild one at most (lower ones go down to its hit).
UNDER = 5
NONE_FITS = (f"no one else in your party is fit to weaken it (half HP or more, awake, from {UNDER} levels under it to 11 over, "
             "not weak to its types, with an attack that can't knock it out)")


def hits_of(g, moves: list, shut: set, by: dict | None = None) -> list:
    """(damage, number, move) of the attacks with PP whose damage can be told (Game.damage), weakest first."""
    return sorted((d, i, m) for i, (m, pp) in enumerate(moves, 1) if pp and m not in shut for d in [g.damage(m, by)] if d)


def dents(hits: list, foe: dict) -> list:
    """Those of `hits` that are worth a turn and can't knock it out, even with a critical hit."""
    return [h for h in hits if foe["max_hp"] / 10 <= h[0] < foe["hp"] / 2]


def weakener(g, foe: dict, shut: set) -> int:
    """The party number of the one to send in to weaken the wild Pokémon, 0 where none fits: half HP or more, awake,
    from UNDER levels under it to 11 over, its types not hit double by the wild one's (a PINSIR 10 levels over a
    VOLCARONA fainted in two turns), with an attack that dents it and can't knock it out. The one its types hurt least
    comes first, then the healthiest."""
    data = g.e.read(g.at["gParties"], 600)
    slots = {mon["id"]: slot for i in range(6) if (mon := g.mon(slot := data[i * 100:(i + 1) * 100]))}
    ids, fit = {n: i for i, n in gba.TYPE_NAMES.items()}, []
    for number, mon in g.bench():
        if (mon["hp"] * 2 < mon["max_hp"] or mon["status"] & 0x27  # asleep or frozen: it would not attack
                or not foe["level"] - UNDER <= mon["level"] < foe["level"] + 12):
            continue
        types, slot = g.e.types_of(mon["species"]), slots[mon["id"]]
        by = {"level": mon["level"], "types": types,  # struct Pokemon: attack at 90, spAttack at 96
              "attack": (struct.unpack_from("<H", slot, 90)[0], struct.unpack_from("<H", slot, 96)[0])}
        danger = max(g.matchup(ids.get(t, 0), types) for t in foe["types"])
        if danger < 2 and dents(hits_of(g, mon["moves"], shut, by), foe):
            fit.append((danger, -mon["hp"] / mon["max_hp"], number))
    return min(fit)[2] if fit else 0


def unweakened(me: dict, foe: dict, hits: list) -> str:
    """Why the Pokémon that is out can't bring a wild one under half HP."""
    who = me["name"]
    if me["level"] >= foe["level"] + 12:
        return f"{who} is 12 or more levels over it and might knock it out"
    if me["hp"] * 2 < me["max_hp"]:
        return f"{who} was under half HP"
    if not hits:
        return f"{who} has no attack that is fit to weaken it"
    if all(h[0] >= foe["hp"] / 2 for h in hits):
        return f"any attack of {who} might knock it out"
    if all(h[0] < foe["max_hp"] / 10 for h in hits):
        return f"{who}'s attacks barely scratch it"
    return f"{who}'s attacks either might knock it out or barely scratch it"


def fate(on: bool, another: bool, has_it: bool, outcome: str) -> str:
    """What became of the wild Pokémon `catch` was after: "caught", "on" (its battle goes on), or how its battle ended
    ("" where another has begun since, so that can't be read). on: a battle is on; another: not the one that was being
    thrown at; has_it: the party or the PC holds it; outcome: the game's last outcome in words, read with no battle on."""
    if has_it or not on and outcome == "caught":
        return "caught"
    if on:
        return "" if another else "on"
    return outcome


def holds(g, personality: int) -> bool:
    """Is the Pokémon with this personality, which a caught one keeps, in the party or in the PC?"""
    if any(mon["id"][0] == personality for mon in g.party()):
        return True
    start, size = g.u32(g.at["gPokemonStoragePtr"]) + g.boxes_at, g.box_mon_size
    for box in range(14):
        data = g.e.read(start + box * 30 * size, 30 * size)
        if any(struct.unpack_from("<I", data, at)[0] == personality and data[at + 19] & 2 for at in range(0, len(data), size)):
            return True
    return False


def catch(name: str, pokemon: str = "", balls: int = 5, ball: str = "", weaken: bool = True) -> str:
    """Catch a wild Pokémon in one call: the one you are fighting, or first walk into `pokemon` (a species
    in view; "" for the nearest wild one of your type, and where none is in view, none is walked into). It is
    weakened if that is safe, by another of yours sent in where the one out can't, then at most `balls` Balls are thrown. Where
    no one can bring it to half HP, no Ball is thrown: the reply says why, the battle still on; only one 12 or more levels
    under yours is then thrown at as it is. weaken=false throws at it as it is (the Master Ball needs no asking).
    It stops sooner, the battle still on, if your Pokémon faints or is under a third of its HP. Where the catch is followed
    at once by another battle (a trainer, a Trial), the reply says caught and shows that battle, at which nothing was thrown.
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
    well, had = {m["id"] for m in g.party() if m["hp"]}, g.money()
    # The wild one's personality, which it keeps when caught. None is read once a battle is over, as in the evolution
    # that follows it.
    first_foe = lambda: [m["id"][0] for m in g.party(enemy=True)][:1]
    mark = first_foe()
    # The battle on now is not the one thrown at: a trainer or a Trial began before the catch was read, and the reply said
    # 'NOT caught' while `catch` threw at the new foe (TLS-079).
    another = lambda: g.in_battle() and (bool(g.u32(g.at["gBattleTypeFlags"]) & 8) or first_foe() not in ([], mark))
    thrown = swings = 0  # counted by the throw: a Trial's reward is a Ball, and the bag then held as many as before
    acted, stop, rest, tried, shut = False, "", "", set(), set()
    lead, sent, notes = g.battler(0), False, []  # the one out as the Balls' turn begins; one is sent in to weaken, once
    knocked = ""  # the attack of yours that knocked it out

    def attack(number: int, move: int) -> None:
        nonlocal knocked
        who = g.battler(0)["name"]
        battle(name, f"fight {number}")
        if not g.in_battle() or another() or not g.battler(1)["hp"]:
            knocked = f"{who}'s {MOVE_NAMES.get(move, move)}"

    for _ in range(2 * balls + 20):
        why, said = g.advance()
        if not g.in_battle() or another():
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
        hits = hits_of(g, me["moves"], shut)
        # Weaken only when safe: no knock-out even with a critical hit, enough of a dent to be worth a turn ("lost, 0 Balls
        # thrown": turn after turn of a move that barely scratched), a healthy Pokémon, three turns at most.
        safe = dents(hits, foe)
        acted = True
        unweak = weaken and not thrown and want != "MASTERBALL" and foe["hp"] * 2 > foe["max_hp"]
        if unweak and safe and swings < 3 and me["hp"] * 2 >= me["max_hp"] and me["level"] < foe["level"] + 12:
            pick, turn = next((h for h in safe if h[0] >= foe["max_hp"] / 4), safe[-1]), g.u8(g.at["gBattleTurnCounter"])
            attack(*pick[1:])
            swings += 1
            if g.in_battle() and g.u8(g.at["gBattleTurnCounter"]) == turn and "ChooseMove" in g.controller(0):
                shut.add(pick[2])  # refused (Disable, Taunt, Torment)
            continue
        if unweak:
            # One of yours that can is sent in, as the reply used to advise: a third of all calls ended there, and the
            # player switched by hand or threw at full HP (TLS-076).
            held_in = g.held(0)
            other = weakener(g, foe, shut) if swings < 3 and not held_in and g.u8(g.at["gBattlersCount"]) == 2 else 0
            if other and not sent:
                sent, out = True, g.u8(g.at["gBattlerPartyIndexes"])
                battle(name, f"switch {other}")
                if g.u8(g.at["gBattlerPartyIndexes"]) != out:
                    notes.append(f"({unweakened(me, foe, hits)}: {g.battler(0)['name']} was sent in to weaken it.)")
                continue
            if swings >= 3:
                cannot = "three hits were not enough: `catch` again to hit it more."
            else:
                cannot = (f"{unweakened(me, foe, hits)}, and " +
                          (f"{me['name']} is{held_in}, so no one can be sent in." if held_in
                           else "`catch` sends in one a call: call it again for another." if other else NONE_FITS + "."))
            # Said before the first Ball, not after the last: 785 Balls went that way (TLS-057), and 156 more where a
            # weakening hit had been tried and left it over half (TLS-069). Far below yours, a Ball at full HP is worth it.
            if swings or other or lead["level"] < foe["level"] + 12:
                tried_it = "it is still over half HP" if swings else "it can't be weakened"
                stop = f"{tried_it}, so no Ball was thrown: {cannot} catch(weaken=false) throws at it as it is."
                rest = report(g, why, [])
                break
            full = f"(Thrown at full HP, as it is 12 or more levels under your {lead['name']}: {cannot})"
            notes += [full] * (full not in notes)
        held = total()
        battle(name, f"ball {ITEM_NAMES[max(stock())[1]]}")
        if g.in_battle() and not another() and total() == held:
            # it is out of reach (Bounce, Dig, Fly): the game gives the Ball back, so let its turn pass
            # (Dec 23: "15 Balls thrown" with none gone, in three runs). Only with an attack that leaves it standing:
            # the weakest one knocked out a Diglett that came up first.
            if not hits or hits[0][0] >= foe["hp"] / 2:
                stop = ("A Ball can't reach it just now (Dig, Fly and the like), and no attack of yours is safe to pass the turn with: "
                        'use a status move or switch (`battle`), then `catch` again.')
                rest = report(g, *g.advance())
                break
            attack(*hits[0][1:])
        else:
            thrown += 1
    on, moved = g.in_battle(), another()
    became = fate(on, moved, any(holds(g, m) for m in mark), "" if on else OUTCOMES.get(g.u8(g.at["gBattleOutcome"]) & 0x7F, "?"))
    if moved and became == "caught" and target["species"] not in g.status.setdefault("owned", []):
        g.status["owned"].append(target["species"])  # the books saw no end to that battle
    if not became and knocked:
        became = "won"
    after = (rest or report(g, *g.advance())) if on else settle(name, g, *g.advance(), heard)
    gone = f" and were taken to a Pokémon Center (-¥{had - g.money()})" if became in ("lost", "drew") else ""
    ended = {"on": "the battle is still on", "": "its battle is over", "won": "it fainted", "lost": "you lost" + gone,
             "drew": "a draw (both last Pokémon fainted): you lost" + gone}
    result = "caught" if became == "caught" else "NOT caught, " + ended.get(became, became)
    left = ", ".join(f"{n} {ITEM_NAMES[i]}" for n, i in stock()) or "none"
    earlier = "".join(h + "\n" for h in heard if h.startswith("Beat ") or " against " in h)  # another fight on the way here
    earlier += "".join(n + "\n" for n in notes)
    if walked:
        earlier = f"(No battle was on: walked into a wild {mine} Pokémon, {walked}.)\n" + earlier
    boxed = next((" " + h for h in heard if h.startswith("(Your party is full")), "")
    fainted = "".join(f" {m['name']} fainted." for m in g.party() if not m["hp"] and m["id"] in well)
    note = ""
    if became == "won" and knocked:
        note = f"\n{knocked} knocked it out: it hit harder than worked out (a critical hit, an Ability or an item)."
    return (f"{earlier}{target['name']} Lv{target['level']}: {result}. Balls: {thrown} thrown, left {left}.{boxed} "
            f"Party: {g.brief(g.party())}.{fainted}" + (f"\nStopped: {stop}" if stop else "") + note + "\n"
            + ("Another battle began at once: it is the one below, and no Ball was thrown at it.\n" if moved else "") + (after or report(g, "free", [])))
