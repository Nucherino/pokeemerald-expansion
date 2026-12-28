"""The tools for people and boxes: `interact`, `advance`, `answer` and `keys`.
Needs common, walking, team (send), battles (forget_move), replies and Game."""

from .common import BUTTON, STEPS
from .game import game
from .replies import report
from .walking import walk_xy
from .battles import forget_move
from .team import send

gba = None  # mcp_server, set by play_tools.register()


def interact(name: str) -> str:
    """Press A at whatever you face (talk to a person, read a sign, pick up an item, use a PC or a
    counter), then read on until the game needs you. Returns the text that was said."""
    g = game(name)
    if g.in_battle() or g.screen() != "CB2_Overworld" or g.locked():
        return report(g, *g.advance())
    # Forget the last text, in the game's buffer too: talking to someone twice read as silence (Dec 24, 5 runs).
    g.e.write(g.at["gStringVar4"], b"\xff")
    g.said["gStringVar4"] = b""
    g.e.command("press A 4 12")
    why, said = g.advance()
    # Someone who walks a beat (Mr. Briney in his house: a Haiku run tried 80 times, Dec 17) has stepped off the
    # tile you face: turn to them, or catch up with the one `go` went to, and try again.
    want = getattr(g, "talk_to", None)
    for tries in range(150):
        if why != "free" or said:
            break
        me = g.player()
        away = lambda o: abs(o["x"] - me["x"]) + abs(o["y"] - me["y"])
        people = [o for o in g.objects() if o["here"] and o["local"] < 0xFE and not o["wild"] and o["index"] != me["index"]]
        if want and want[0] == g.map_folder():
            people = [o for o in people if o["local"] == want[1]] or people
        near = next((o for o in people if away(o) == 1), None)
        if near:
            step = next(l for l, (dx, dy, _) in STEPS.items() if (me["x"] + dx, me["y"] + dy) == (near["x"], near["y"]))
            g.e.command(f"press {BUTTON[step]} 2 6")  # a tap turns without a step
            g.e.command("press A 4 12")
            why, said = g.advance()
            continue
        close = min(people, key=away, default=None)
        if not (want and close and away(close) <= 6) and tries >= 6:
            break
        if close and 1 < away(close) <= 5 and tries % 50 == 0:  # walk up to them, then wait for them to come by
            walk_xy(g, close["x"], close["y"])
        else:
            g.e.command("wait 4")
    return report(g, why, said)


def advance(name: str) -> str:
    """Let the game run until it needs you: reads through dialogue and battle messages (pressing A only
    where text waits for it) and stops at every real choice. Returns the text that went by and what
    the game waits for. Call it after `keys` or `press` set something in motion."""
    g = game(name)
    return report(g, *g.advance())


def answer(name: str, choice: int) -> str:
    """Answer the box that is open, without a picture: a Yes/No box (1 Yes, 2 No) or a choice box (the
    number of the line, as the report listed them). On the move screen (a new move wants a slot): 1 to 4
    forgets that move, 5 keeps the four. Then the game goes on until it needs you again."""
    g = game(name)
    if "Task_HandleReplaceMoveInput" in g.tasks():
        return forget_move(g, choice)
    why, _ = g.advance(120)
    options = g.choices()
    if "YesNo" in why:
        g.e.command("press A 4 12" if choice == 1 else "press B 4 12")
    elif g.exchanging():
        return send(g, choice)
    elif options and 1 <= choice <= len(options):
        # Some boxes start lower: Mr. Briney's at Dewford on EXIT (two runs, Dec 17, chose EXIT for "2").
        for _ in range(len(options) + 4):
            at = g.choice_cursor(len(options))
            if at == choice - 1:
                break
            g.e.command("press DOWN 3 9" if choice - 1 > at else "press UP 3 9")
        g.e.command("press A 4 12")
    else:
        raise gba.ToolError(f"No box to answer with {choice} ({why})." + (" Its lines: " + "  ".join(f"{i}. {t}" for i, t in enumerate(options, 1)) if options else " Use `keys`."))
    return report(g, *g.advance())


def keys(name: str, sequence: str = "", look: bool = False):
    """Press buttons one after the other, then let the game run until it needs you: for menus, and with no
    buttons just to read on. sequence: e.g. "START DOWN DOWN A"; "DOWN*3" repeats; WAIT is half a second.
    Buttons: A B START SELECT UP DOWN LEFT RIGHT L R. At most 40. The reply is what was said and what the
    game waits for, with a picture when a menu or another screen is up (look=True: always)."""
    g = game(name)
    presses = []
    for token in sequence.upper().split():
        button, _, times = token.partition("*")
        if button not in ("A", "B", "START", "SELECT", "UP", "DOWN", "LEFT", "RIGHT", "L", "R", "WAIT"):
            raise gba.ToolError(f"No button {button}. Buttons: A B START SELECT UP DOWN LEFT RIGHT L R, and WAIT (half a second).")
        presses += [button] * (int(times) if times.isdigit() else 1)
    if len(presses) > 40:
        raise gba.ToolError("Give at most 40 presses.")
    for button in presses:
        g.wait_settled()  # (the summary after SUMMARY: the next press of the sequence fell into its fade)
        g.e.command("wait 30" if button == "WAIT" else f"press {button} 4 14")
    why, said = g.advance(900)
    text = report(g, why, said)
    return [text, g.e.screenshot(2)] if look or why.startswith(("menu", "screen")) or why == "waiting" else text
