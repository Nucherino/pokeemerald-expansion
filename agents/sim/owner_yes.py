"""The tuning scripts from before the 27 bands (gym_round.py, gym_level.py, rival_shift.py, floor.py) write only
with --owner-yes: nothing about a boss changes without the owner's yes. Without it they read and work out as ever,
say what they would write, and end with exit code 2. Each of them writes through save() and ends with done().
"""
import difflib
import sys

SWITCH = "--owner-yes"


def given() -> bool:
    """Whether the switch is on the command line. Takes it off, so a script reads its other arguments as before."""
    found = SWITCH in sys.argv
    sys.argv[:] = [arg for arg in sys.argv if arg != SWITCH]
    return found


def save(path: str, text: str, yes: bool, newline: str | None = None) -> None:
    """Writes the text to the file, with the owner's yes only; else says how many of its lines would change."""
    if yes:
        with open(path, "w", newline=newline) as file:
            file.write(text)
        return
    try:
        with open(path) as file:
            old = file.read().splitlines()
    except FileNotFoundError:
        old = []
    diff = list(difflib.unified_diff(old, text.splitlines(), lineterm="", n=0))[2:]  # without the two file names
    out, new = (sum(line.startswith(sign) for line in diff) for sign in "-+")
    print(f"would write {path} (lines out: {out}, in: {new})")


def done(yes: bool) -> None:
    """The end of a script's run: without the yes, says that nothing was written and ends with exit code 2."""
    if not yes:
        print(f"Nothing was written: a boss changes only with the owner's yes (then run it again with {SWITCH}).")
        sys.exit(2)
