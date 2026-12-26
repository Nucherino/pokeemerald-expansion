"""What every tool that acts answers (report): the text that went by, why the game stopped and what it waits for.
And what a reply must not leave out (with_news): what the game told on the way, and what changed without a word.
Needs common and Game."""

from .common import ITEM_NAMES, decode, item_text, squash
from .game import Game


def holdings(g: Game) -> tuple[int, set[int]] | None:
    """The money and the key items, where the save can be read: taken before and after a tool."""
    if g.screen() not in ("CB2_Overworld", "BattleMainCB2"):
        return None
    return g.money(), {item for item, _ in g.bag()["Key Items"]}


def with_news(g: Game, before: tuple[int, set[int]] | None, reply: str) -> str:
    """`reply` plus the news it doesn't have yet. A tool reads on through a whole script and keeps only its last lines,
    and the automatic battler none: a guardian joined, its rewards were handed out, and the reply said "You can move"."""
    heard = [f'"{text}"' for text in g.news if squash(text) not in squash(reply)]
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
    return "\n".join([reply.rstrip("\n")] + heard) if heard else reply


def report(g: Game, why: str, said: list[str]) -> str:
    """What every action tool returns: the text that went by, why the game stopped, and what it waits for."""
    # The last few boxes, without the one-word ones (a cry's name). Each arrives whole: its end is often what to do, and
    # a box cut mid-sentence was filed as broken dialogue (TLS-025).
    heard = [t for t in said if " " in t or len(t) >= 20][-6:]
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
        lines.append("The move screen: a new move wants a slot. `keys` \"A\" on the move to forget (DOWN moves the cursor; the fifth line is the new move: "
                     "A there, or B, keeps the old four), then `advance` until the battle's text is over.")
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
