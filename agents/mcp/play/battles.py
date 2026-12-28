"""Fighting: the tool `battle`, the battle played as an average player would (auto_battle), the questions a battle asks
(a new move, who comes in) and settle, which fights what a trip runs into and hands back what is the player's to decide.
Needs common, menus, replies and Game."""

import os
import re
import struct
import time

from .common import BOSS, CALL_SECONDS, MOVE_NAMES, OUTCOMES, TRAINER_NAMES, is_mega, squash
from .game import Game, game
from .replies import report
from .menus import bag_pick, battle_menu, item_id, move_cursor, party_pick, send_in

gba = None  # mcp_server, set by play_tools.register()


def said_after(g: Game, before: list[str]) -> tuple[str, list[str]]:
    why, said = g.advance()
    return why, before + said


def battle(name: str, action: str, repeat: int = 1) -> str:
    """Your choice in a battle, made on the battle menus like a player's:
      "fight 1" to "fight 4"   use that move (the numbers are those `state` and the battle report show)
                               In a double battle the report says whose turn it is; "fight 2 foe 2" aims
                               at the second foe listed (without it: the first foe still standing)
                               repeat=5 keeps using it for up to 5 turns, like holding A through an easy
                               fight (up to 10). It stops early when a foe comes in that is not at least
                               3 levels under yours, your Pokémon changes or drops under a third of its
                               HP, the move runs out of PP, or the game asks anything.
                               "fight 2 mega" Mega Evolves with that move, when the report says it can (your
                               Pokémon holds its Mega Stone, you have the Mega Ring; once a battle). Do it in boss fights
      "ball POKE_BALL"         throw that Ball from your bag (wild battles; weaken the Pokémon first)
      "item POTION 1"          use that item from your bag on party Pokémon 1 (numbers as `state` lists them)
      "switch 2"               send in party Pokémon 2, or by name, "switch GASTLY" (also when the game asks who
                               comes in after a faint). The numbers are those `state` lists, whatever order the
                               game's party screen shows; one that is out already or has fainted is refused
      "run"                    try to flee (wild battles)
      "bag" or "pokemon"       only open that menu; then work it with `keys`, which returns a picture
      "auto"                   the rest of this battle is played for you as an average player would (best
                               attack each turn, a Mega Evolution as soon as one can, sensible switches, no
                               items); one line comes back
    After the choice the turn plays out, and the reply tells what happened and what is asked next.
    """
    g = game(name)
    words = action.lower().split()
    foe = 0
    if words == ["auto"]:
        if not g.in_battle():
            raise gba.ToolError("No battle is going on.")
        summary, stop = auto_battle(name, g)
        if stop:
            return summary + "\n" + stop
        heard = [f'"{t}"' for t in g.field if len(t) >= 24]  # a scene that went on after the fight
        return summary + "\n" + (settle(name, g, *g.advance(), heard) or tell(g, heard, last=8) + report(g, "free", []))
    mega = words[:1] == ["fight"] and "mega" in words
    if mega:
        words.remove("mega")
    if len(words) == 4 and words[2] == "foe" and words[3] in ("1", "2"):
        foe, words = int(words[3]), words[:2]
    if not g.in_battle():
        raise gba.ToolError("No battle is going on.")
    verb = words[0] if words else ""
    if verb != "switch":
        battle_menu(g)  # a bag or party screen left open: B, back to the battle
    why, said = g.advance()
    if "HandleInputChooseMove" in why:
        # A refused move ("only allows the use of Sing!", a Disabled one) leaves the move list up, and nothing here worked
        # from there: every `battle` came back without a turn played (Dec 23). Back to the battle menu.
        g.e.command("press B 4 20")
        why, more = g.advance()
        said += more
    party = [m for _, m in g.team()]
    if verb == "switch":
        can = dict(g.bench())
        if not can:
            raise gba.ToolError('No one is left to come in, so there is no switch: the battle goes on. Choose a move with "fight N".')
        listed = "Can come in: " + ", ".join(f"{i}. {m['name']}" for i, m in can.items()) + "."
        if len(words) == 2 and not words[1].isdigit():
            named = [i for i, m in enumerate(party, 1) if squash(m["name"]) == squash(words[1])]
            words[1] = str(next((i for i in named if i in can), named[0])) if named else words[1]  # (two of one name: the one that can)
        if len(words) != 2 or not words[1].isdigit() or not 1 <= int(words[1]) <= len(party):
            raise gba.ToolError(f"Give the party number, 1 to {len(party)}. {listed}")
        number, mon = int(words[1]), party[int(words[1]) - 1]
        if number not in can:
            out = number in [g.number_out(b) for b in g.own_battlers()]
            raise gba.ToolError(("That one has fainted." if not mon["hp"] or mon["egg"] else f"{mon['name']} is out already." if out
                                 else f"{mon['name']} is already coming in for your other Pokémon.") + " " + listed)
    if verb in ("switch", "run") and "YesNo" in why and g.asks_use_next():  # "Use next Pokémon?": both answer it (TLS-041)
        g.e.command("press A 4 20" if verb == "switch" else "press B 4 20")
        why, said = said_after(g, said)
        if verb == "run":
            return report(g, why, said)
    if verb == "switch" and "PartyMenu" in g.screen():  # the game has already opened the party screen (after a faint)
        refused = send_in(g, number, mon)
        why, said = said_after(g, said)
        return report(g, why, said + [f"(Not sent in: {refused})"] * bool(refused))
    if "HandleInputChooseAction" not in why:
        return report(g, why, said)  # the game wants something else first
    battler = next(b for b in range(0, g.u8(g.at["gBattlersCount"]), 2) if "Input" in g.controller(b))
    if g.picked and g.picked[1] == battler:  # asked again: that switch was taken back
        g.picked = None
    box = {"fight": 0, "bag": 1, "ball": 1, "item": 1, "pokemon": 2, "switch": 2, "run": 3}.get(verb)
    if box is None:
        raise gba.ToolError('action is "fight N", "ball NAME", "item NAME N", "switch N", "run", "bag" or "pokemon".')
    if verb == "fight":
        moves = g.battler(battler)["moves"]
        if len(words) != 2 or not words[1].isdigit() or not 1 <= int(words[1]) <= len(moves):
            raise gba.ToolError(f"Give the move's number, 1 to {len(moves)}.")
        if not moves[int(words[1]) - 1][1] and any(pp for _, pp in moves):
            raise gba.ToolError("That move has no PP left.")
        if mega and (refusal := g.mega_refusal(battler)):
            raise gba.ToolError(f'No Mega Evolution now: {refusal}. Without it: "fight {words[1]}".')
    target = int(words.pop()) if verb == "item" and len(words) > 2 and words[-1].isdigit() else 1
    item = item_id(g, words[1:]) if verb in ("ball", "item") else 0
    held = lambda: sum(n for items in g.bag().values() for i, n in items if i == item)
    had, refused = held(), ""
    for turn in range(max(1, min(repeat, 10)) if verb == "fight" and g.u8(g.at["gBattlersCount"]) == 2 else 1):
        if turn:  # holding A: only while nothing has changed that a player would stop to think about
            mine, foe = g.battler(battler), g.battler(battler ^ 1)
            fresh = (foe["species"], foe["level"]) != same[1:]  # a new foe: go on only against one clearly weaker
            if ("HandleInputChooseAction" not in why or not g.in_battle() or plain(mine["name"]) != plain(same[0])
                    or (fresh and foe["level"] + 3 > mine["level"]) or (not fresh and foe["hp"] > foe_hp)
                    or mine["hp"] * 3 < mine["max_hp"] or not mine["moves"][int(words[1]) - 1][1]):
                break
        same, foe_hp = (g.battler(battler)["name"], g.battler(battler ^ 1)["species"], g.battler(battler ^ 1)["level"]), g.battler(battler ^ 1)["hp"]
        move_cursor(g, g.at["gActionSelectionCursor"] + battler, box)
        g.e.command("press A 3 20")
        if verb == "fight":
            for _ in range(20):
                if "ChooseMove" in g.controller(battler):
                    break
                g.e.command("wait 4")
            move_cursor(g, g.at["gMoveSelectionCursor"] + battler, int(words[1]) - 1)
            if mega and not turn and not arm_mega(g, battler):
                g.mega_used = True  # the game offers none: don't say it can again in this battle
                g.e.command("press B 4 20")
                raise gba.ToolError(f'The game offers no Mega Evolution here, and no turn was spent. Use "fight {words[1]}".')
            g.e.command("press A 3 20")
            if "ChooseTarget" in g.controller(battler):  # a double battle: foes are battlers 1 and 3
                alive = [b for b in (1, 3) if g.battler(b)["hp"]]
                want = (1, 3)[foe - 1] if foe and (1, 3)[foe - 1] in alive else alive[0] if alive else 1
                for _ in range(4):
                    if g.u8(g.at["gMultiUsePlayerCursor"]) == want:
                        break
                    g.e.command("press RIGHT 3 9")
                g.e.command("press A 3 20")
            elif re.search("Show(EntireField)?Targets", g.controller(battler)):
                # a move that hits several (Earthquake, Discharge, Surf) in a double battle: the game shows whom, A confirms.
                # (Ground and Electric, Dec 18: "a target prompt that never resolves", then A by hand each turn.)
                g.e.command("press A 3 20")
        elif verb in ("bag", "pokemon"):
            g.e.command("wait 60")
            return [f"The {verb} menu is open. Work it with `keys`; B goes back." + g.poll(), g.e.screenshot(2)]
        elif verb == "switch":
            now = g.u8(g.at["gBattleTurnCounter"])
            refused = send_in(g, number, mon)
            if not refused:
                g.picked = (now, battler, number)
        elif verb in ("ball", "item"):
            if not bag_pick(g, item):
                return ["The bag didn't open on that item. Work it with `keys`; B goes back." + g.poll(), g.e.screenshot(2)]
            g.e.command("press A 4 20")  # USE
            if g.wait_for("Task_HandleChooseMonInput|BattleMainCB2", 180) and "PartyMenu" in g.screen():
                party_pick(g, target, party[target - 1] if target <= len(party) else None)
        why, said = said_after(g, said)
        # Only an item that is still in the bag: after a catch the screen up may be the level-up's "forget a move?", and B
        # there lost the move and called a catch "Nothing was used" (then "No battle is going on": ten times in a night).
        if verb in ("ball", "item") and why.startswith("screen") and held() == had and battle_menu(g):  # the game gave the item back
            why, more = g.advance()
            said += more + ["(Nothing was used: it would have no effect, or can't be used here. Your turn is not spent.)"]
    return report(g, why, said + [f"(Not switched, and your turn is not spent: {refused})"] * bool(refused))


def plain(name: str) -> str:
    """A species' name without its Mega form: a Mega Evolution is not another Pokémon coming out."""
    return name.split("_MEGA")[0] if is_mega(name) else name


def arm_mega(g: Game, battler: int) -> bool:
    """On the move list: START, so that the move picked next comes with a Mega Evolution. True once the game's symbol
    shows it armed."""
    for _ in range(20):
        if "HandleInputChooseMove" in g.controller(battler) and g.mega_symbol() is not None:
            break
        g.e.command("wait 4")
    for _ in range(3):
        if g.mega_symbol() != 0:
            break
        g.e.command("press START 3 20")
    return g.mega_symbol() == 1


KEPT = {"CUT", "FLY", "SURF", "STRENGTH", "FLASH", "ROCK_SMASH", "WATERFALL", "DIVE"}  # the game may refuse to forget these


def move_cursor_to(g: Game, row: int) -> None:
    """On the screen that asks which move to forget: the cursor to line `row` (0 to 4), from wherever it is."""
    for at in range(8):
        screen = g.move_screen()
        if (screen[2] if screen else at) == row:  # (unread: counted from the top, where it starts)
            return
        g.e.command("press DOWN 4 12")


def move_screen_closed(g: Game) -> None:
    for _ in range(60):  # until it has gone: read while it was fading, the question was answered again
        if not any("ReplaceMove" in t for t in g.tasks()):
            return
        g.e.command("wait 8")


def forget_move(g: Game, choice: int) -> str:
    """`answer` on the move screen: 1 to 4 forgets that move for the new one, 5 keeps the four."""
    if not 1 <= choice <= 5:
        raise gba.ToolError("answer(choice=1) to answer(choice=4) forgets that move for the new one; answer(choice=5) keeps the four.")
    g.wait_for("Task_HandleReplaceMoveInput", 60)
    if choice <= 4:
        move_cursor_to(g, choice - 1)
        g.e.command("press A 4 20")
    else:
        g.e.command("press B 4 20")
    move_screen_closed(g)
    return report(g, *g.advance())  # (a next move to learn is the player's to decide too)


def learn(g: Game, text: str, forget: int | None = None) -> bool:
    """The Yes/No box "replace a move with NEW?" (or "give up on NEW?"), answered without a picture.
    forget: 1-4 drops that move, 0 keeps the four; None decides as an average player does: a new attack
    replaces the weakest move if it is stronger. True if the box was one of these and has been answered."""
    if re.search("give up on having|Stop trying to teach", text):
        g.e.command("press A 4 20")
        return True
    # Already on the summary screen, picking the move to drop. The line that named the move may be long gone (a
    # trip's last battle, read by another call): the game's own gMoveToLearn and the Pokémon the screen shows say it.
    # (Without this the screen went to the agents 358 times in the ten runs of Dec 18, and 226 moves were turned down.)
    chooser = g.screen() == "MainCB2" and "Task_HandleReplaceMoveInput" in g.tasks()
    scene = g.evolving()  # an evolution's own box, whose text may have been read by an earlier call (Dec 22: agents stood before it)
    new = re.search(r"replaced with (.+?)\?", text) or (re.search(r"wants to learn the\s+move (.+?)\.", text) if chooser else None)
    if not new and not chooser and not scene:
        return False
    move = next((i for i, n in MOVE_NAMES.items() if squash(n) == squash(new.group(1))), 0) if new else struct.unpack("<H", g.e.read(g.at["gMoveToLearn"], 2))[0]
    who = squash((re.search(r"([^.!?]*?) wants to learn", text) or re.search("()", ""))[1])
    full = [m for m in g.party() if len(m["moves"]) == 4 and not m["egg"] and move not in [x for x, _ in m["moves"]]]
    mon = next((m for m in full if who and squash(m["name"]).startswith(who)), full[0] if full else None)
    if chooser and "sMonSummaryScreen" in g.at:
        shown = g.mon(g.e.read(g.u32(g.at["sMonSummaryScreen"]) + 0xC, 100))  # PokemonSummaryScreenData.currentMon
        mon = shown if shown and len(shown["moves"]) == 4 else mon
    elif scene:
        mon = g.party()[scene[1]]
    if forget is None and mon:
        types = g.e.types_of(mon["species"])
        worth = [999.0 if MOVE_NAMES.get(m) in KEPT else g.move_value(m, types) or 12.0 for m, _ in mon["moves"]]
        forget = worth.index(min(worth)) + 1 if g.move_value(move, types) > min(worth) + 5 else 0
    if not forget:
        g.e.command("press B 4 20")  # No; "give up on it?" comes next and is answered Yes above
        return True
    if not chooser:
        g.e.command("press A 4 20")
    # The summary screen opens on the moves, the cursor on the first: after a line that waits for a button (from the
    # party screen), and it takes none while it opens. DOWNs and the A pressed before that were lost, and the question
    # was answered a second time (TLS-062: "learned X over Y" twice).
    for _ in range(60):
        if "Task_HandleReplaceMoveInput" in g.tasks() and g.wait_for("Task_HandleReplaceMoveInput", 60):
            break
        if g.printers()[1]:
            g.e.command("press A 2 6")
        g.e.command("wait 10")
    g.e.command("wait 40")
    move_cursor_to(g, forget - 1)
    g.e.command("press A 4 20")
    move_screen_closed(g)
    g.learned = getattr(g, "learned", []) + [f"{mon['name'] if mon else '?'} learned {new.group(1) if new else MOVE_NAMES.get(move, '?')} over {MOVE_NAMES.get(mon['moves'][forget - 1][0], '?') if mon else 'a move'}"]
    return True


def prompt(name: str, g: Game, why: str, said: list[str], tried: set) -> bool:
    """In a battle, the questions that need no thought: a new move (see learn), "Use next Pokémon?" (Yes), and who
    comes in after a faint (the best match-up left). True if `why` was one of them and it has been answered."""
    if "HandleInputChooseMove" in why:  # the move list, left up by a refused move: back to the battle menu
        g.e.command("press B 4 20")
        return True
    text = " ".join(said[-4:])
    if ("MainCB2" in why or "ReplaceMove" in why) and learn(g, " ".join(said[-8:])):  # the battle's own "replace a move?" was read past: pick on the summary screen
        return True
    if "YesNo" in why:
        if learn(g, text):
            return True
        if "Use next" in text or g.asks_use_next():  # (its text may have been read by an earlier call: Ghost's catch, Dec 18)
            g.e.command("press A 4 20")
            return True
        if "nickname" in text:  # No
            g.e.command("press B 4 20")
            return True
        return False
    if why.startswith("screen") and "PartyMenu" in why and g.in_battle():
        order = [n for n in g.best_switch() if n not in tried]
        if not order:
            return False
        tried.add(order[0])
        battle(name, f"switch {order[0]}")
        return True
    return False


def auto_battle(name: str, g: Game, flee: bool = False) -> tuple[str, str]:
    """Play the battle that is on as an average player would, with the buttons: each turn the attack that should
    hurt most (power, type match-up, own-type bonus), a switch when nothing can hurt the foe, the best match-up in
    after a faint. No items. Returns (one line on how it went, with who of yours went down or caught a status unless it was lost,
    "" if it is over, else the report of a question this doesn't answer)."""
    g.duds, g.refused = set(), set()
    well = {m["id"] for m in g.party() if m["hp"]}
    clean = {m["id"] for m in g.party() if not m["status"]}
    trainer = bool(g.u32(g.at["gBattleTypeFlags"]) & 8)
    number = struct.unpack("<H", g.e.read(g.at["gTrainerBattleParameter"] + g.opponent_at, 2))[0]
    who = TRAINER_NAMES.get(number, str(number)) if trainer else "a wild " + g.battler(1)["name"]
    if g.practice():
        who = "the mentor's practice fight against " + g.battler(1)["name"]
    foes = g.brief(g.party(enemy=True)) if trainer else f"Lv{g.battler(1)['level']}"
    turns, stop, tried, benched, runs, idle = 0, "", set(), set(), 0, 0
    g.field = []
    # The call's own time, with 30 seconds for a battle that begins as it runs out.
    deadline = max(min(g.deadline, time.monotonic() + CALL_SECONDS), time.monotonic() + 30)
    while g.in_battle():
        why, said = g.advance()
        if os.environ.get("PLAY_DEBUG"):
            print("AUTO", why, g.screen(), said[-3:], file=open(os.environ["PLAY_DEBUG"], "a"))
        if not g.in_battle():
            break
        if turns > 150 or time.monotonic() > deadline:
            stop = report(g, why, said)
            break
        if prompt(name, g, why, said, tried):
            continue
        if "HandleInputChooseAction" not in why:
            idle = idle + 1 if why == "busy" and not said else 0
            if why == "busy" and idle < 6:
                continue
            stop = report(g, why, said)  # (six waits with nothing said: the battle hangs, which is a finding)
            break
        tried, idle = set(), 0
        asking = next(b for b in range(0, g.u8(g.at["gBattlersCount"]), 2) if "Input" in g.controller(b))
        move, target = g.best_move(asking)
        turns += 1
        if flee and not trainer and runs < 3:
            runs += 1
            battle(name, "run")
            continue
        if not move:
            out = g.party()[g.u8(g.at["gBattlerPartyIndexes"] + asking)]["id"]
            current = next(i for i, m in g.team() if m["id"] == out)
            benched.add(current)
            order = [n for n in g.best_switch(skip=benched)] if g.u8(g.at["gBattlersCount"]) == 2 else []
            if order:
                benched.add(order[0])  # (a game that turns it down is not asked again)
                battle(name, f"switch {order[0]}")
                continue
            shut = [m for t, b, m in getattr(g, "refused", set()) if (t, b) == (g.u8(g.at["gBattleTurnCounter"]), asking)]
            move = next((i for i, (m, pp) in enumerate(g.battler(asking)["moves"], 1) if pp and m not in shut), 1)
        used, foe = g.battler(asking)["moves"][move - 1][0], g.battler((1, 3)[max(target, 1) - 1])["species"]
        turn = g.u8(g.at["gBattleTurnCounter"])
        action = f"fight {move}" + (f" foe {target}" if target else "")
        mega = not g.mega_refusal(asking)  # at the first turn it can, as an average player would
        try:
            result = battle(name, action + " mega" * mega)
        except gba.ToolError:
            if not mega or not g.mega_used:
                raise
            result = battle(name, action)
        if isinstance(result, str) and re.search("doesn’t affect|doesn't affect|had no effect", result):
            g.duds.add((used, foe))  # an ability the type table doesn't know (Levitate…): not that move again
        if (g.in_battle() and g.u8(g.at["gBattleTurnCounter"]) == turn and "InputChoose" in g.controller(asking)
                and g.battler(asking)["moves"][move - 1][0] == used):
            # The same choice is asked again in the same turn: the game refused the move (Disable, Torment, Taunt, Encore, a
            # Choice item). Another one this turn; without this the same move was picked until the turns ran out (Dec 22).
            g.refused = {r for r in getattr(g, "refused", set()) if r[0] == turn} | {(turn, asking, used)}
    if g.in_battle() and stop:
        return f"Still fighting {who} after {turns} turns: battle(action=\"auto\") goes on.", stop
    outcome = OUTCOMES.get(g.u8(g.at["gBattleOutcome"]) & 0x7F, "?")
    # Said, or the 0 HP that `state` shows later reads as a wrong readout. Not after a loss: all were down, and are healed.
    down = [] if outcome in ("lost", "drew") else [m["name"] for m in g.party() if not m["hp"] and m["id"] in well]
    fainted = f" Fainted: {', '.join(down)}." if down else ""
    # A status outlasts the battle: unsaid, "badly poisoned" had no source a fight later (TLS-062).
    ill = [] if outcome in ("lost", "drew") else [f"{m['name']}{g.status_text(m['status'])}" for m in g.party()
                                                  if m["hp"] and m["status"] and m["id"] in clean]
    fainted += f" Status now: {', '.join(ill)}." if ill else ""
    return f"{'Beat' if outcome == 'won' else outcome.capitalize() + ' against'} {who} ({foes}) in {turns} turns.{fainted}", stop


def tell(g: Game, heard: list[str], always: bool = False, last: int = 3) -> str:
    """What happened on the way, in a few lines: trainers one line each, wild battles as a count, the last
    things people said (`last` of them: a scene keeps more), and the party if there was any fighting."""
    lines = []
    for h in heard:  # what people said stays whole; any other long line is cut before its "Fainted: ...", not through it
        mark = re.search(" (Fainted|Status now): ", h)
        tail = h[mark.start():] if mark else ""
        lines.append(h if len(h) <= 150 or h.startswith('"') else h[:len(h) - len(tail)][:147 - len(tail)] + "…" + tail)
    wilds = [h for h in lines if h.startswith(("Beat a wild", "Ran against a wild"))]
    wild = len(wilds)
    told = lambda what: [found[1] for h in wilds if (found := re.search(rf" {what}: ([^.]*)\.", h))]
    down, ill = told("Fainted"), told("Status now")
    fights = [h for h in lines if not h.startswith(("Beat a wild", "Ran against a wild", '"'))]
    counted = (f"{wild} wild battles on the way." + (f" Fainted: {', '.join(down)}." if down else "") +
               (f" Status now: {', '.join(ill)}." if ill else ""))
    out = fights[-14:] + ([counted] if wild else []) + [h for h in lines if h.startswith('"')][-last:]
    if fights or wild or always:
        out.append("Party: " + ", ".join(f"{m['name']} L{m['level']} {m['hp']}/{m['max_hp']}" for m in g.party() if not m["egg"]) + ".")
    return "".join(line + "\n" for line in out)


def wanted(g: Game) -> str:
    """The reply's line for a wild Pokémon of this battle that is the player's to decide: of the run's type, not yet
    theirs, and a Ball in the bag; "" for any other battle. No tool fights such a one: it is handed back each time it is
    met, however often it was before (TLS-080: told once, then fought)."""
    flags = g.u32(g.at["gBattleTypeFlags"])
    if flags & (8 | 0x200) or not g.bag()["Poké Balls"]:  # 8: a trainer's; 0x200: Wally's catching lesson
        return ""
    mine = {m["species"] for m in g.party()} | set(g.status.get("owned", []))
    for battler in (1, 3)[:g.u8(g.at["gBattlersCount"]) // 2]:  # (a double battle has a second wild one)
        foe = g.battler(battler)
        if g.status.get("type") in foe["types"] and foe["species"] not in mine and foe["hp"]:
            return f"A wild {foe['name']} of your type, which you don't have: `catch` it, or battle(action=\"auto\")."
    return ""


def settle(name: str, g: Game, why: str, said: list[str], heard: list[str]) -> str:
    """Something happened on a trip or after a talk: read on, fight ordinary battles with the usual policy, answer
    the new-move question. Returns "" when you stand free again; else the report of what is yours to decide: a
    boss, a wild Pokémon of your type you don't have, a loss, any other question."""
    for _ in range(12):
        heard += [f'"{t}"' for t in said if len(t) >= 24 and not g.in_battle()]
        if g.in_battle():
            flags = g.u32(g.at["gBattleTypeFlags"])
            number = struct.unpack("<H", g.e.read(g.at["gTrainerBattleParameter"] + g.opponent_at, 2))[0]
            if g.practice():  # src/monotype/practice.c: not a wild Pokémon to run from or to catch
                return ('The mentor\'s practice fight, to try your Mega Evolution: nothing is gained or lost and the Bag stays shut. '
                        'Play it with battle(action="fight N mega") (or action="auto").\n' + report(g, *g.advance()))
            if flags & 8 and BOSS.match(TRAINER_NAMES.get(number, "")):
                return f"A boss battle: {TRAINER_NAMES[number]}. Play it (battle(action=\"auto\") lets the usual policy play it).\n" + report(g, *g.advance())
            if line := wanted(g):
                return line + "\n" + report(g, *g.advance())
            lead_hp = g.battler(0)
            # On the way to a Pokémon Center wild Pokémon are run from: a team of one, out of PP, never got there (Dec 17).
            summary, stop = auto_battle(name, g, flee=not flags & 8 and (lead_hp["hp"] * 2 < lead_hp["max_hp"] or getattr(g, "healing", False)))
            heard.append(summary)
            heard += [f'"{t}"' for t in g.field if len(t) >= 24]
            if stop:
                return stop
            why, said = g.advance()
            if summary.startswith(("Lost", "Drew")):  # a draw whites you out too
                return "You lost and were taken to a Pokémon Center.\n" + report(g, why, [])
            continue
        if why == "free":
            heard += getattr(g, "learned", [])
            g.learned = []
            return ""
        if "YesNo" in why and learn(g, " ".join(said[-4:])):
            why, said = g.advance()
            continue
        if why == "busy":
            why, said = g.advance()
            continue
        return report(g, why, said)
    return report(g, why, said)
