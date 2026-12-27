"""What every tool that acts answers (report): the text that went by, why the game stopped and what it waits for.
And what a reply must not leave out (with_news): what the game told on the way, and what changed without a word.
Needs common and Game."""

import re
import struct
from collections import Counter

from .common import BOSS, EVOLVES_FROM, ITEM_IDS, ITEM_NAMES, MEGA_STONES, MOVE_NAMES, TRAINER_NAMES, decode, item_text, squash
from .game import Game


def holdings(g: Game) -> tuple[int, set[int]] | None:
    """The money and the key items, where the save can be read: taken before and after a tool."""
    if g.screen() not in ("CB2_Overworld", "BattleMainCB2"):
        return None
    return g.money(), {item for item, _ in g.bag()["Key Items"]}


def held_mega(mon: dict) -> bool:
    """Whether this Pokémon holds the Mega Stone of its own species."""
    return not mon["egg"] and mon["name"].split("_MEGA")[0] in MEGA_STONES.get(ITEM_NAMES.get(mon["item"], ""), ())


def stone_owner(g: Game, stone: str) -> tuple[int, str]:
    """(how near you are to using it, what to do): the species it is for in the team (0) or the PC (1), one that evolves
    into it in the team (2) or the PC (3), or none (4)."""
    species = sorted(MEGA_STONES[stone])
    team = [(n, m) for n, m in enumerate(g.party(), 1) if not m["egg"]]
    boxed = [name for _, _, name in g.boxed(True)]

    def give(n: int | str) -> str:
        return f'use_item(item="{stone}", pokemon={n})'

    for n, mon in team:
        if mon["name"] in species:
            first = f'use_item(item="take", pokemon={n}), then ' if mon["item"] else ""
            return 0, f"{first}{give(n)} gives it to your {mon['name']}"
    for name in species:
        if name in boxed:
            return 1, (f'your {name} is in the PC: at a Pokémon Center pc(take_out="{name}") brings it (put_in=N too when the team '
                       f"is full), then {give('N')} gives it")
    for in_pc in (False, True):
        for name in species:
            younger, way = name, []
            while younger in EVOLVES_FROM:
                before, how = EVOLVES_FROM[younger]
                way.insert(0, f"{before} {how or 'by a way of its own'} into {younger}")
                younger = before
                n = next((n for n, m in team if m["name"] == younger), 0)
                if (younger in boxed) if in_pc else n:
                    where = f"{younger} in the PC (`pc`)" if in_pc else younger
                    return 2 + in_pc, f"it is for {name}, which your {where} evolves into ({', '.join(way)}); then {give('N' if in_pc else n)} gives it"
    return 4, f"it is for {' or '.join(species)}, and you have none, in the team or the PC"


def mega_slot(g: Game) -> str:
    """At a boss: which of yours can Mega Evolve and in which slot, or that none can. In slot 1 it did in every boss
    fight, further back in 93 of 132: `auto` does not send it out for that (TLS-065)."""
    if ITEM_IDS["MEGA_RING"] not in [i for i, _ in g.bag()["Key Items"]]:
        return ""
    number, mon = next(((n, m) for n, m in g.team() if held_mega(m)), (0, None))
    if not mon:
        return "(Mega: no Pokémon of yours holds its Mega Stone, so none can Mega Evolve against them.)"
    name = mon["name"].split("_MEGA")[0]
    if g.in_battle():
        out = number in [g.number_out(b) for b in g.own_battlers()]
        how = 'it is out: "fight N mega"' if out else f'battle(action="switch {number}") sends it in, then "fight N mega"'
    else:
        how = ('it goes out first: "fight N mega" ("auto" does it by itself)' if number == 1 else
               f'`auto` does not send it out for that: lead(pokemon={number}) before the fight, so that it starts')
    return f"(Mega: your {name} in slot {number} holds its Mega Stone; {how}.)"


def boss_battle(g: Game) -> int:
    """The trainer's number while the battle on is a boss's, else 0."""
    if not g.in_battle() or not g.u32(g.at["gBattleTypeFlags"]) & 8:
        return 0
    number = struct.unpack("<H", g.e.read(g.at["gTrainerBattleParameter"] + g.opponent_at, 2))[0]
    return number if BOSS.match(TRAINER_NAMES.get(number, "")) else 0


def mega_hint(g: Game) -> str:
    """When the Mega Ring is yours and nobody holds its stone: what to do with them. Said once for each way you stand to
    it: again when its species shows up in the team, the PC or in a younger form (17 of 50 games never Mega Evolved,
    TLS-065). (Two rounds of 54 games never Mega Evolved before the tools said the word at all, TLS-063.)"""
    # (only when you can move: in the middle of the trial's scene the guardian that may use the stone has not joined yet)
    if g.in_battle() or g.screen() != "CB2_Overworld" or g.locked():
        return ""
    bag = g.bag()
    stones = [ITEM_NAMES[i] for i, _ in bag["Items"] if ITEM_NAMES.get(i) in MEGA_STONES]
    if not stones or ITEM_IDS["MEGA_RING"] not in [i for i, _ in bag["Key Items"]] or any(map(held_mega, g.party())):
        return ""
    (near, give), stone = min((stone_owner(g, stone), stone) for stone in stones)
    told = g.status.get("mega_told")
    told = told if isinstance(told, list) else []
    if f"{stone}:{near}" in told:
        return ""
    g.status["mega_told"] = told + [f"{stone}:{near}"]  # (poll writes status.json)
    return (f"You have the MEGA RING, and nobody holds your {stone}: {give}. Then Mega Evolve in boss fights: "
            'battle(action="fight N mega"); "auto" does it by itself.')


def with_news(g: Game, before: tuple[int, set[int]] | None, reply: str) -> str:
    """`reply` plus the news it doesn't have yet. A tool reads on through a whole script and keeps only its last lines,
    and the automatic battler none: a guardian joined, its rewards were handed out, and the reply said "You can move"."""
    heard = []
    for text, times in Counter(g.news).items():
        if squash(text) in squash(reply):
            continue
        # A trip fights many and `auto` Mega Evolves in each: the same line eleven times under the fights read as the
        # game replaying a message (33 games, TLS-066).
        mega = re.match(r"(.+?) has Mega Evolved into ", text)
        heard += [f"{mega[1]} Mega Evolved in {times} of these fights."] if mega and times > 1 else [f'"{text}"'] * times
    g.news = []
    after = holdings(g)
    if before and after:
        told = squash(reply + " ".join(heard))
        for head, items in (("No longer in your bag", before[1] - after[1]), ("Now in your bag", after[1] - before[1])):
            names = [item_text(i) for i in sorted(items) if squash(ITEM_NAMES.get(i, "")) not in told]
            if names:
                heard.append(f"{head}: {', '.join(names)}.")
        money = after[0] - before[0]
        if money and "¥" not in reply:  # one sum, not a line a trainer
            heard.append(f"Money: {'+' if money > 0 else '-'}¥{abs(money)}.")
    if after and (hint := mega_hint(g)):
        heard.append(hint)
    boss = boss_battle(g)  # said once, as its first reply
    if boss and boss != g.mega_at and (slot := mega_slot(g)):
        heard.append(slot)
    g.mega_at = boss
    return "\n".join([reply.rstrip("\n")] + heard) if heard else reply


# Lines of a battle: a turn or two of it is more than the six boxes of talk a reply keeps.
BATTLE_LINE = re.compile(r" used .+!$|fainted!$|Exp\. Points|^What will .+ do\?$|super effective|not very effective|doesn.t affect|was hurt by")


def move_screen(g: Game) -> str:
    """Which move goes for the new one. The screen's own cursor is all that says it, and a text reply has none: 23 games
    pressed A with no idea which move they gave up (TLS-072)."""
    screen = g.move_screen()
    if not screen:
        return ("The move screen: a new move wants a slot. `screenshot` shows the moves; `keys` \"A\" on the move to forget "
                "(DOWN moves the cursor; the fifth line is the new move: A there, or B, keeps the old four).")
    mon, new, cursor = screen
    name = MOVE_NAMES[new]
    old = "".join(f"\n  {i}. {g.move_text(move, pp)}" for i, (move, pp) in enumerate(mon["moves"], 1))
    return (f"The move screen: {mon['name']} wants to learn {g.move_text(new, g.move_pp(new))} and knows four moves:{old}\n"
            f"answer(choice=1) to answer(choice=4) forgets that move for {name}, at once: there is no further question. "
            f"answer(choice=5) keeps the four. (With `keys`: the cursor is on line {cursor + 1}, line 5 being {name}.)")


def report(g: Game, why: str, said: list[str]) -> str:
    """What every action tool returns: the text that went by, why the game stopped, and what it waits for."""
    # The last few boxes, without the one-word ones (a cry's name). Each arrives whole: its end is often what to do, and
    # a box cut mid-sentence was filed as broken dialogue (TLS-025).
    heard = [t for t in said if " " in t or len(t) >= 20]
    # A battle keeps more: with six, the foe's move and "badly poisoned" fell off the front of a turn (TLS-062).
    keep = 16 if any(BATTLE_LINE.search(t) for t in heard) else 6
    heard = [t for t in heard[:-keep] if "Mega Ev" in t or "Mega Ring" in t] + heard[-keep:]  # a Mega comes first in its turn
    lines = [f'"{text}"' for text in heard]
    able = lambda: ", ".join(f"{i}. {m['name']} Lv{m['level']} HP {m['hp']}/{m['max_hp']}" for i, m in g.bench()) or "none"
    if why.startswith("battle") and "YesNo" in why and g.asks_use_next():
        lines.append(f"Use next Pokémon? battle(action=\"switch N\") sends one in, battle(action=\"run\") tries to flee. Able to fight: {able()}.")
    elif why.startswith("battle") and "YesNo" in why:
        lines.append("The battle asks Yes or No (see the text above). `keys` \"A\" answers Yes, \"DOWN A\" No; then `advance`.")
    elif why.startswith("battle"):
        lines.append(f"Battle, your turn ({why.split(': ')[1]}). Choose with `battle`.\n{g.battle_text(short=True)}")
    elif why == "free":
        me = g.player()
        lines.append(f"You can move. {g.map_folder()} ({me['x']}, {me['y']}).")
    elif g.screen() == "CB2_NamingScreen":  # "a menu or choice is open": a run of A's was typed looking for a way out
        lines.append("The naming screen is up (a Pokémon's nickname): A types the letter under the cursor. `keys` \"B*12 START A\" "
                     "leaves it with the old name.")
    elif why.startswith("menu"):
        if "YesNo" in why:
            lines.append("A Yes/No box is open. answer(choice=1) says Yes, answer(choice=2) No.")
        elif g.choices()[3:4] == ["POKéNAV"] and len(g.choices()) == 8:
            # Rustboro's Match Call lesson: a made-up START menu that takes only POKéNAV, then a call to Mr. Stone and SWITCH OFF.
            # Two Haiku runs (Dec 17) spent a session each on it, so the tool does it.
            for _ in range(3 - g.choice_cursor(8)):
                g.e.command("press DOWN 3 9")
            for press in ["A 4 240", "DOWN 4 20", "DOWN 4 20", "A 4 120", "A 4 60", "A 4 200"] + ["B 4 90"] * 12 + ["B 4 180"]:  # B reads the call, then leaves the list
                g.e.command("press " + press)
            for _ in range(3):
                if g.screen() == "CB2_Pokenav":
                    g.e.command("press DOWN 4 20")
                    g.e.command("press A 4 240")
            return report(g, *g.advance(), ) if not g.choices() else "\n".join(lines + ["The scientist's START menu is open: pick 4 (POKéNAV), call Mr. Stone in MATCH CALL, then SWITCH OFF."])
        elif g.choices():
            lines.append("A choice box is open: " + "  ".join(f"{i}. {text}" for i, text in enumerate(g.choices(), 1)) + ". Pick one with `answer`.")
            if g.choices()[-1] == "LOG OFF":  # the PC's own box: its Pokémon boxes are a long screen to work by buttons
                lines.append("For your Pokémon boxes, answer LOG OFF and use the `pc` tool.")
        elif g.box_lines():
            lines.append("A choice box is open that the tool cannot read in full. Its lines on screen (# unread): " +
                         " / ".join(g.box_lines()) + ". Use `keys` (it returns a picture) to answer it.")
        else:
            lines.append(f"A menu or choice is open ({why.split(': ')[1]}). Use `keys` (it returns a picture) to answer it.")
            if "HandleChooseMonInput" in why and g.u8(g.at["gPartyMenu"] + 8) & 0xF == 4:  # PARTY_MENU_TYPE_CHOOSE_NUMBER: STEVEN's tag battle and the like (Dec 23: two runs walked off from this screen)
                lines.append("You pick who fights: A on a Pokémon, then A on ENTER, for each one the screen asks for; then A on CONFIRM. The battle starts after that.")
    elif why.startswith("screen") and "PartyMenu" in why and g.in_battle():
        asked = dict(g.team())[g.number_out(g.chooser())]  # whom the screen would take out
        if g.u8(g.at["gPartyMenu"] + 11) == 1:  # PARTY_ACTION_SEND_OUT: it has to be answered (a faint, U-turn)
            start = "Your Pokémon is out of the fight and the game asks who comes in." if not asked["hp"] else f"The game asks who comes in for {asked['name']}."
            lines.append(f"{start} Choose with battle(action=\"switch N\"). Able to fight: {able()}.")
        else:  # "Will you switch?" answered Yes, or a switch of yours: B goes back
            lines.append(f"The party screen is open to switch. Choose with battle(action=\"switch N\"), or `keys` \"B\" keeps {asked['name']} in. Able to fight: {able()}.")
    elif why.startswith("screen") and g.exchanging():
        mons = g.to_send()
        lines.append(f"The PC is open for the exchange, {g.u8(g.at['sExchangeCount'])} of 3 picked. The aide takes: " +
                     "  ".join(f"{i}. {name}" for i, (_, _, name) in enumerate(mons[:40], 1)) + ". `answer` with a number sends that one; `keys` \"B\" leaves.")
    # The summary screen, here to pick the move a new one replaces (it cost runs a call or two each time, and one a scene).
    # Its callback is MainCB2, as the title screen's is: only with its task up (TLS-048).
    elif why == "screen: MainCB2" and "Task_HandleReplaceMoveInput" in g.tasks() or "ReplaceMove" in why:
        lines.append(move_screen(g))
    elif why == "screen: CB2_QuestLog":
        text = lambda name: " ".join(decode(g.e.read(g.at[name], 600).split(b"\xff")[0] + b"\xff").split())
        lines = [f"The quest log is open, on \"{text('gStringVar1')}\": {text('gStringVar4')}\n"
                 "It is one page: `keys` \"DOWN\" or \"UP\" goes to the next quest and its text is under the list, \"A\" turns a long text's page, \"B\" closes."]
    elif why.startswith("screen"):
        lines.append(f"Another screen is up ({why.split(': ')[1]}). Use `keys` to work it, or `screenshot` to look.")
    elif why in ("busy", "waiting") and g.in_battle() and len(g.own_battlers()) == 1 and g.u8(g.at["gBattlersCount"]) == 4 and not g.battler(0)["hp"] and not g.bench():
        lines.append("You have no Pokémon left to send in: your partner fights on alone. `advance` until the battle is over.")
    elif why == "waiting" and "Task_PCMainMenu" in g.tasks():
        lines.append("The PC's Pokémon storage menu is open. `keys` \"B\" goes back to the PC's choice box; after LOG OFF there, the `pc` tool takes Pokémon out and puts them in by itself.")
    elif why == "waiting":
        lines.append("The game seems to wait for you, with no text asking. `screenshot` to see why (a Yes/No box, a level-up, a cutscene).")
    else:
        lines.append("The game is still busy. Call `advance` again.")
    return "\n".join(lines) + g.poll()
