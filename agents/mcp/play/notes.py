"""What the player writes down: the tools `bug`, `hint`, `note` and `notes`.
Needs common, story and Game."""

import re
import shutil

from .common import clock
from .game import game
from .story import gym_tip, story

gba = None  # mcp_server, set by play_tools.register()

# The teams a report can name: those agents/orchestrator/team_digest.py knows from TOPIC_TEAMS and KIND_TEAMS (its test holds the two alike).
REPORT_TEAMS = ("balance", "story", "text", "maps", "sprites", "ui", "bugs")
TAGGED = re.compile(rf"\[(?:{'|'.join(REPORT_TEAMS)})\] ")  # how a report's text begins in bugs.md when it names one


def team_tag(said: str) -> str:
    found = TAGGED.match(said)
    return found[0] if found else ""


def bug(name: str, text: str, kind: str = "bug", team: str = "") -> str:
    """Report on the game, in two sentences. kind "bug": something wrong: a freeze or crash, garbled or wrong
    text, a person, door or item that doesn't work, a place you can't get out of, a fight no team could win
    (what you did and what happened). kind "issue": it works, but it is unfair, confusing, boring, too hard
    or too easy. kind "idea": something the game should add or change. kind "review": your opinion after a
    Badge, up to six sentences, starting with your score out of 10 like 8/10 (7 is not allowed). kind "ui": a screen or menu that could be clearer or look more modern: name it, say
    what is wrong and the change you want, and file it while the screen is up. A picture of the screen is kept with it. kind "interview": your answer
    to the question a NOTE asked. team: leave it out unless a NOTE names one; a review with a team needs no score. Then play on."""
    if kind not in ("bug", "issue", "idea", "review", "ui", "interview"):
        return 'kind is "bug", "issue", "idea", "review", "ui" or "interview".'
    if team and team not in REPORT_TEAMS:
        return f"team is one of {', '.join(REPORT_TEAMS)}, or left out."
    if kind == "interview":  # an answer, not a report: no picture, snapshot or limit, and not in bugs.md
        g = game(name)
        asked = g.e.folder / "ask.asked.txt"
        try:
            question = " ".join(asked.read_text().split())
        except (OSError, ValueError):
            question = ""
        with open(g.e.folder / "interview.md", "a") as file:
            file.write(f"- [{clock(g.status['playtime'])}, {g.status['badges']} badges] Q: {question} | A: {' '.join(text.split())}\n")
        asked.unlink(missing_ok=True)
        return "Reported."
    if kind == "review":  # a score the makers can count; 7 is the answer of a player who has not decided
        score = re.match(r"\D{0,20}?(\d+)\s*/\s*10\b", text)
        if not score and not team or score and not 1 <= int(score[1]) <= 10:  # a team's answer needs none; a score it gives is held to the rule
            return "Start the review with your score out of 10, written like 8/10 (1: I'd stop playing, 10: I couldn't put it down). File it again."
        if score and int(score[1]) == 7:
            return "7 is not allowed as a score: decide between 6/10 and 8/10, and file the review again."
    g = game(name)
    g.poll()
    bugs = g.e.folder / "bugs.md"
    number = len(bugs.read_text().splitlines()) + 1 if bugs.exists() else 1
    shot = g.e.folder / "shots" / f"bug-{number}.png"
    g.e.command(f"screenshot {shot}")
    try:
        me = g.player()
        where = f"{g.map_folder()} ({me['x']}, {me['y']})"
    except gba.ToolError:
        where = g.screen()
    # Ten Haiku runs (Dec 17) filed 194 reports, most of them the same freeze again, up to 20 times.
    place = f"{g.status['badges']} badges, {where.split(' (')[0]} ("
    said = (f"[{team}] " if team else "") + " ".join(text.split())  # in the text, so that every reader of the line's form still reads it
    mark = f"] ({kind}) "
    # (a team's question is another report than the Badge's review from the same place: each is counted by itself)
    if bugs.exists() and sum(place in line and mark in line and team_tag(line.partition(mark)[2]) == team_tag(said) for line in bugs.read_text().splitlines()) >= 2:
        return "Already reported twice from this place: it is on file, don't report it again. Play on another way (`state` for the next step, `train` elsewhere)."
    if kind not in ("review", "ui"):  # to see it again: the moment itself, and the last save (which a later build can still load)
        try:
            g.e.command(f"savestate {g.e.folder / 'states' / f'bug-{number}.ss'}")
            shutil.copy(g.e.folder / "game.sav", g.e.folder / "states" / f"bug-{number}.sav")
        except (gba.ToolError, OSError):
            pass
    with open(bugs, "a") as file:
        file.write(f"- [{clock(g.status['playtime'])}, {g.status['badges']} badges, {where}, {shot.name}] ({kind}) {said}\n")
    return "Reported."


def hint(name: str, stuck_on: str) -> str:
    """Ask a friend who has finished the game where the story goes next, once you have looked yourself (the quest log's
    line in `state`, what people said, the places you haven't been) and are lost. stuck_on: what you can't find or
    don't understand, one sentence: it is kept as a place where the game should say more."""
    g = game(name)
    g.poll()
    with open(g.e.folder / "hints.md", "a") as file:
        file.write(f"- [{clock(g.status['playtime'])}, {g.status['badges']} badges, {g.map_folder()}] {' '.join(stuck_on.split())}\n")
    return ("Your friend says:" + story(g) + gym_tip(g)) if story(g) or gym_tip(g) else "Your friend says: nothing is in the way, just follow the quest log's line."


def note(name: str, text: str) -> str:
    """Write in the run's journal: what you just did, your plan, what to remember. A later session
    (after a crash, or when your memory is full) starts from these notes, so write one at every
    milestone: a new town, a badge, a catch, a change of team, a loss and what you will change.
    Also keeps a copy of the in-game save, if you have saved."""
    g = game(name)
    g.poll()
    g.jot(text)
    save = g.e.folder / "game.sav"
    if save.exists():
        shutil.copy(save, g.e.folder / "game.sav.note")
    return "Noted." + g.poll()


def notes(name: str, last: int = 40) -> str:
    """Read the run's journal (the last `last` notes). Do this first when you resume a run."""
    journal = gba.get(name).folder / "journal.md"
    return "\n".join(journal.read_text().splitlines()[-last:]) if journal.exists() else "The journal is empty."
