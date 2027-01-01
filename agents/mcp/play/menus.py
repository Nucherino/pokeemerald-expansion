"""Working the game's menus with the buttons: the battle's four boxes, the START menu, the bag, the party screen and the
PC's boxes.
Needs common and Game."""

import re
import struct

from .common import ITEM_NAMES, decode
from .game import Game

gba = None  # mcp_server, set by play_tools.register()


BAG_POCKET = {"Items": 0, "Poké Balls": 1, "TMs": 2, "Berries": 3, "Key Items": 4}  # enum Pocket: the order the bag screen shows them


def move_cursor(g: Game, address: int, want: int) -> None:
    """The battle's four-box menus: 0 top left, 1 top right, 2 bottom left, 3 bottom right. The move menu refuses a
    press onto an empty box, and only the last boxes are empty: go left and up first, then right and down."""
    for _ in range(4):
        now = g.u8(address)
        if now == want:
            return
        g.e.command(f"press {'LEFT' if now & 1 > want & 1 else 'UP' if now & 2 > want & 2 else 'RIGHT' if now & 1 < want & 1 else 'DOWN'} 3 9")


def item_id(g: Game, words: list[str]) -> int:
    """The item a tool was asked for, which must be in the bag."""
    want = re.sub("[^A-Z0-9]", "", " ".join(words).upper().replace("É", "E"))
    short = lambda name: re.sub(r"^(TM|HM)0+", r"\1", name.replace("_", ""))  # TM011 is TM11, and the bag's TM06 is TM6 too
    have = [i for items in g.bag().values() for i, _ in items]
    found = next((i for i in have if short(ITEM_NAMES.get(i, "")) == short(want)), None)
    if found is None:
        raise gba.ToolError(f"No {' '.join(words)!r} in the bag. You have: " + (", ".join(ITEM_NAMES.get(i, str(i)) for i in have) or "nothing") + ".")
    return found


def bag_goto(g: Game, item: int) -> int | None:
    """With the bag open: the cursor to the item's pocket and row. The row, or None if it was not reached."""
    if not g.wait_for("Task_BagMenu_HandleInput"):
        return None
    pocket = next(name for name, items in g.bag().items() if any(i == item for i, _ in items))
    want, position = BAG_POCKET[pocket], g.at["gBagPosition"]
    g.e.command("wait 20")  # the bag takes no buttons for a moment after it appears
    g.snap(f"screen:bag-{g.status['badges']}", f"The bag at {g.status['badges']} Badges")
    for _ in range(5):
        if g.u8(position + 5) == want:
            break
        g.e.command("press RIGHT 4 8")
        g.e.command("wait 12")
        g.wait_for("Task_BagMenu_HandleInput")
    # The row is read only now: the bag sorts the TM and Berry pockets as each is shown (UpdatePocketItemList).
    # Read before, a TM just received was still last in memory and its row held another TM or an HM
    # (15 runs on Dec 18: "the mentor said Rock Slide, TM037 taught Strength").
    row = [i for i, _ in g.bag()[pocket]].index(item)
    for _ in range(80):
        cursor = sum(struct.unpack("<H", g.e.read(position + at + 2 * want, 2))[0] for at in (8, 18))
        if cursor == row:
            return row
        g.e.command(f"press {'DOWN' if cursor < row else 'UP'} 3 7")
    return None


def bag_pick(g: Game, item: int) -> bool:
    """With the bag open: go to the item's pocket and row and press A on it (its little menu opens, cursor on top)."""
    row = bag_goto(g, item)
    for _ in range(4 if row is not None else 0):  # a press too soon after the bag appears is lost: press until the item's menu is up
        g.e.command("press A 4 12")
        if g.wait_for("Task_ItemContext", 40):
            chosen = struct.unpack("<H", g.e.read(g.at["gSpecialVar_ItemId"], 2))[0]
            if chosen == item:
                return True
            with open(g.e.folder / "bag_pick.log", "a") as file:  # the cursor is on another item: never use that one
                file.write(f"wanted {item} at row {row}, the cursor was on {chosen}\n")
            g.e.command("press B 4 20")
            return False
    return False


TAG_ROWS = (1, 3, 4)  # a tag battle's party screen (PARTY_LAYOUT_MULTI): your three, counted from 1, are the left column


def party_cursor(g: Game, target: int, second: bool = False) -> bool:
    """The party screen's cursor to a card, counted from 0. Two columns of three (src/monotype/party_grid.c): UP and DOWN
    stay in a column, LEFT and RIGHT change it. A tag battle's screen has your cards in the left column and your partner's
    in the right one, and the target there is one of yours: LEFT to your column, then DOWN.
    second: the cursor of a switch being made (slotId2)."""
    at = g.at["gPartyMenu"] + (10 if second else 9)
    last = None
    for _ in range(10):
        here = g.u8(at)
        if here == target:
            return True
        if g.u8(g.at["gPartyMenu"] + 8) >> 4 == 2 or here >= 6:  # the layout: MULTI; or on CONFIRM or CANCEL
            if here >= 6 or here + 1 in TAG_ROWS:
                button = "DOWN"
            else:  # your partner's card. LEFT stays put where you have no card in that row: then UP first
                button = "UP" if here == last else "LEFT"
        elif here % 2 > target % 2:  # the left column first, where a row always has its card
            button = "LEFT"
        elif here // 2 != target // 2:
            button = "DOWN" if here < target else "UP"
        else:
            button = "RIGHT"
        g.e.command(f"press {button} 3 9")
        last = here
    return g.u8(at) == target


def party_item(g: Game, pokemon: int, entry: int) -> bool:
    """START > POKéMON > that one > ITEM, then `entry` of the little menu that opens: 0 GIVE (the bag opens, and A on
    an item gives it), 1 TAKE."""
    if not start_menu(g, 1) or not party_pick(g, pokemon) or not g.wait_for("Task_HandleSelectionMenuInput", 60):
        return False
    # (its menu ends ITEM, CANCEL, and UP from the top wraps to the end)
    for press in ["UP 3 9", "UP 3 9", "A 4 30"] + ["DOWN 3 9"] * entry + ["A 4 30"]:
        g.e.command("press " + press)
    return True


def party_pick(g: Game, slot: int, want: dict | None = None) -> bool:
    """With the party screen open: move to a Pokémon (1 to 6) and press A on it. want: that Pokémon as the
    party read before the screen opened: in a battle the screen lists the party in battle order (the one out
    first), and the party in memory is in that order while it is open, so the Pokémon is looked up there."""
    if not g.wait_for("Task_HandleChooseMonInput"):
        return False
    g.e.command("wait 10")
    g.snap(f"screen:party-{g.status['badges']}", f"The party screen at {g.status['badges']} Badges", show=True)
    if g.in_battle() and want:
        slot = next((i for i, m in enumerate(g.party(), 1) if m["id"] == want["id"]), slot)
        if g.u8(g.at["gPartyMenu"] + 8) >> 4 == 2:  # the layout: MULTI
            slot = TAG_ROWS[slot - 1]
    party_cursor(g, slot - 1)
    for _ in range(4):
        g.e.command("press A 4 16")
        if "Task_HandleChooseMonInput" not in g.tasks():
            break
    return True


def send_in(g: Game, slot: int, mon: dict) -> str:
    """With the party screen open in battle: SHIFT, or SEND OUT, on that Pokémon. "" when it is on its way. Else what
    the game said as it turned the pick down (it can't switch out, say). The screen is then left with B, back to the
    battle menu; after a faint it can't be left, and waits for another pick."""
    if not party_pick(g, slot, mon):
        g.e.command("press B 4 20")  # a little menu or a message left up by hand
        if not party_pick(g, slot, mon):
            return "the party screen did not take the pick."
    g.e.command("press A 4 20")  # SHIFT or SEND OUT, the first entry of the little menu
    if "Task_ReturnToChooseMonAfterText" not in g.tasks():
        return ""
    said = decode(g.e.read(g.at["gStringVar4"], 200))
    for _ in range(8):
        if "Task_HandleChooseMonInput" in g.tasks():
            break
        g.e.command("press A 4 20")
    if g.u8(g.at["gPartyMenu"] + 11) != 1:  # PARTY_ACTION_SEND_OUT: B only beeps
        battle_menu(g)
    return said


def battle_menu(g: Game) -> bool:
    """Close a bag or party screen opened from the battle menu. True if one was open."""
    was = g.screen() != "BattleMainCB2"
    for _ in range(4):
        if g.screen() == "BattleMainCB2":
            break
        g.e.command("press B 4 40")
        g.wait_for("BattleMainCB2", 120)
    for _ in range(2):  # a move list or a target left open: B, back to the four choices
        if any(re.search("ChooseMove|ChooseTarget|Show(EntireField)?Targets", g.controller(b)) for b in range(0, g.u8(g.at["gBattlersCount"]), 2)):
            g.e.command("press B 4 20")
    return was


def start_menu(g: Game, entry: int) -> bool:
    """Open the START menu and press A on an entry (MENU_ACTION_* in src/start_menu.c: 1 Pokémon, 2 Bag, 5 Save)."""
    g.e.command("press START 4 30")
    count = g.u8(g.at["sNumStartMenuActions"])
    entries = list(g.e.read(g.at["sCurrentStartMenuActions"], count))
    if not g.wait_for("Task_ShowStartMenu", 60) or entry not in entries:
        return False
    g.snap(f"screen:start-menu-{g.status['badges']}", f"The START menu at {g.status['badges']} Badges")
    for _ in range(count):
        cursor = g.u8(g.at["sStartMenuCursorPos"])
        if cursor == entries.index(entry):
            break
        g.e.command(f"press {'DOWN' if cursor < entries.index(entry) else 'UP'} 3 8")
    g.e.command("press A 4 20")
    return True


def pc_cursor(g: Game, box: int, place: int) -> bool:
    """With the PC's boxes open: walk the cursor to a place in a box."""
    for _ in range(60):  # sCursorArea: 0 in the box, 2 the box's title, where LEFT and RIGHT turn to another box
        where, at, now = g.u8(g.at["sCursorArea"]), g.u8(g.at["sCursorPosition"]), g.u8(g.storage())
        if now != box:
            press = "UP" if where == 0 else ("RIGHT" if (box - now) % 14 <= 7 else "LEFT") if where == 2 else "DOWN"
        elif where != 0:
            press = "DOWN" if where == 2 else "UP"
        elif at == place:
            return True
        else:
            press = ("DOWN" if at // 6 < place // 6 else "UP") if at // 6 != place // 6 else "RIGHT" if at % 6 < place % 6 else "LEFT"
        g.e.command(f"press {press} 3 {40 if now != box else 14}")
    return False
