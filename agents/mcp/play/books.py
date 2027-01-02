"""Game's methods for the run's books in agents/runs/NAME/: the album of pictures of new things, the journal, battles.csv,
status.json and the stuck rule. `poll` runs after every tool.
Needs common; mixed into Game (game.py)."""

import csv
import json
import os
import re
import struct
import time
import zlib

from .common import ASK_HINTS, BOSS, LEADER, OUTCOMES, TRAINER_NAMES, UNTIL_BADGES, clock, decode

gba = None  # mcp_server, set by play_tools.register()


# One screen a Badge to look at with a designer's eye (user, Dec 23): each run begins at another one, so 54 runs see each about 50 times.
UI_SCREENS = ("the START menu", "the party screen and the menu on one Pokémon", "a Pokémon's summary, every page", "the bag, two pockets",
              "the battle screen with FIGHT open (in your next battle)", "a Pokédex entry, every page", "the quest log (START, QUESTS)",
              "the DexNav", "the PC's boxes (in a Pokémon Center)", "a shop's list (in a Mart)", "the PokéNav's map", "the trainer card and the Options (look, change nothing)")
# One question a Badge for the team that reads the answer, in the owner's words (TLS-263): it changes with the Badge and the run,
# as the screen does, so a game is asked all three within three Badges.
TEAM_QUESTIONS = (
    ("story", "Tell the story so far in two sentences: what has happened, and why you are going where you are going."),
    ("text", "Quote the line of text that was hardest to understand, and say what you took it to mean. If every line was clear, say so."),
    ("maps", "Name the one place you remember best or got lost in, and say why."))
# The stuck rule: losses to one trainer, play time without progress (the launcher sets a shorter one: with the
# tools playing the routine, half an hour without a new trainer, level or place is a finding, not a slow patch).
STUCK_LOSSES, STUCK_SECONDS = 5, 60 * int(os.environ.get("PLAY_STUCK_MINUTES", "120"))
NUDGE_SECONDS = STUCK_SECONDS // 4          # play time without progress before the tools say so


class KeepsBooks:
    """Game's keeping of the run's books."""

    # -- pictures for the album --
    def snap(self, keys, label: str, show: bool = False, settle: int = 0) -> None:
        """A picture for the run's album, once a run for each key ("map:Route104", "front:GASTLY"). The text tools play
        from memory, so without these nobody sees the game: the first runs missed every fault that is only visible.
        show: the player gets it too, with the reply of the tool that is running."""
        keys = [k for k in ([keys] if isinstance(keys, str) else keys) if k not in self.seen]
        if not keys or not os.environ.get("PLAY_RUN"):
            return
        self.e.command(f"wait {settle}") if settle else None
        for _ in range(30):  # a screen that is still fading in is black
            if not self.fading():
                break
            self.e.command("wait 4")
        folder = self.e.folder / "album"
        folder.mkdir(exist_ok=True)
        self.shots = getattr(self, "shots", None) or len(list(folder.glob("*.png")))
        self.shots += 1
        path = folder / f"{self.shots:04d}.png"
        for tries in range(3):
            self.e.command(f"screenshot {path}")
            with gba.PILImage.open(path) as picture:
                blank = len(picture.convert("RGB").getcolors(4096) or range(9)) == 1
            if not blank:
                break
            self.e.command("wait 60")
        if blank:
            with open(self.e.folder / "bugs.md", "a") as file:
                file.write(f"- [{clock(self.status['playtime'])}, {self.status['badges']} badges, {self.map_folder()}, album/{path.name}] (auto) the whole screen is one colour: {label}\n")
        index = folder / "album.csv"
        new = not index.exists()
        with open(index, "a", newline="") as file:
            writer = csv.writer(file)
            if new:
                writer.writerow(["key", "picture", "playtime", "badges", "map", "label"])
            for key in keys:
                writer.writerow([key, path.name, self.status["playtime"], self.status["badges"], self.map_folder(), " ".join(label.split())])
        self.seen.update(keys)
        if show:
            self.fresh.append((label, path))

    def snap_place(self) -> None:
        folder = self.map_folder()
        if f"map:{folder}" not in self.seen:
            # (the insides that look alike in every town: only the first is shown)
            alike = re.search(r"PokemonCenter_[12]F|_Mart|_House", folder)
            again = alike and any(alike[0] in key for key in self.seen if key.startswith("map:"))
            self.snap(f"map:{folder}", f"{folder}, the first time here", show=not again)

    def snap_text(self) -> None:
        """The text box that waits for a button: each page once. (What a line says is in the tools' text; how it sits in its box is only here.)"""
        raw = self.said["gStringVar4"]
        pages = 1 + raw.count(b"\xfb") + raw.count(b"\xfa")  # (\\p and \\l; the same line said again starts over)
        self.page = (raw, self.page[1] % pages + 1 if self.page[0] == raw else 1)
        self.snap(f"text:{zlib.crc32(raw):08x}-{self.page[1]}", decode(raw + b"\xff")[:90])

    def snap_battle(self) -> None:
        """At the first choice of a battle, and when someone new is out: every Pokémon's front and back once, every boss once."""
        if not self.fight:
            self.fight, self.roster, self.picked, self.mega_used = True, [m["id"] for m in self.party()], None, False
            self.fight_news.clear()  # a new fight: its lines are news again
        own, foe = self.battler(0)["species"], self.battler(1)["species"]
        trainer = struct.unpack("<H", self.e.read(self.at["gTrainerBattleParameter"] + self.opponent_at, 2))[0] if self.u32(self.at["gBattleTypeFlags"]) & 8 else 0
        name = TRAINER_NAMES.get(trainer, "") if trainer else ""
        boss = bool(BOSS.match(name))
        names = [gba.SPECIES_NAMES.get(x, str(x)) for x in (own, foe)]
        first = boss and f"boss:{name}" not in self.seen
        yours = not trainer and foe not in self.status.get("owned", []) and self.status.get("type") in self.e.types_of(foe)
        self.snap([f"back:{names[0]}", f"front:{names[1]}"] + [f"boss:{name}"] * boss, f"{names[0]} against {name + ', ' if name else 'a wild '}{names[1]}",
                  show=first or yours and f"front:{names[1]}" not in self.seen, settle=32)  # (the button hint slides in for 28 frames)

    # -- the books --
    def jot(self, text: str) -> None:
        """A line in the run's journal. The tools write the milestones themselves, so a session that is cut off loses none."""
        with open(self.e.folder / "journal.md", "a") as journal:
            journal.write(f"- [{clock(self.status['playtime'])}, {self.status['badges']} badges, {self.map_folder()}] {' '.join(text.split())}\n")

    def interview(self, reply: str) -> str:
        """The interviewer's question (agents/players/interview.py) for `reply` to carry, said once: ask.txt in the run's
        folder, renamed ask.asked.txt. Not beside another NOTE, and not on a run that is over. play_tools adds it to what
        the player is sent, not `poll`: a tool that calls another throws that one's reply away."""
        if self.status.get("state") != "playing" or getattr(self, "warning", "") or "NOTE:" in reply:
            return ""
        ask = self.e.folder / "ask.txt"
        try:
            question = " ".join(ask.read_text().split())
            if not question:
                return ""
            ask.replace(ask.with_name("ask.asked.txt"))
        except (OSError, ValueError):  # no question, or a file that can't be read: a game is never stopped by it
            return ""
        return (f"\nNOTE: someone who has not seen your game asks: {question} Answer now with bug(kind=\"interview\"), "
                "up to six sentences, honest and specific, then play on.")

    def book(self, playtime: int = 0, badges: int = 0, folder: str = "") -> None:
        """Open the record of a battle that is on, or write the one that has ended to battles.csv. `poll` calls it after
        every tool, and `advance` where it sees a battle wait for a choice or the map come back: a battle over in one turn
        was in no file, and of two that followed each other in one call only one was, as the first one's (TLS-083: a loss
        to the second went uncounted)."""
        if self.in_battle() == (self.battle is not None):
            return
        playtime, badges, folder = playtime or self.playtime(), badges or self.badges(), folder or self.map_folder()
        s = self.status
        if self.battle is None:
            self.wild = self.battler(1)["species"]
            flags = self.u32(self.at["gBattleTypeFlags"])
            trainer = struct.unpack("<H", self.e.read(self.at["gTrainerBattleParameter"] + self.opponent_at, 2))[0] if flags & 8 else 0
            # 0x200 is BATTLE_TYPE_CATCH_TUTORIAL: Wally's catching lesson is not the player's battle.
            self.battle = {"start": playtime, "map": folder, "kind": "tutorial" if flags & 0x200 else "trainer" if flags & 8 else "wild",
                           "opponent": TRAINER_NAMES.get(trainer, str(trainer)) if flags & 8 else "", "badges": badges,
                           "party": self.brief(self.party()), "foe": self.brief(self.party(enemy=True))}
            if LEADER.match(self.battle["opponent"]):  # (playthrough.py's gym report reads battles.csv; these lines are for whoever watches)
                self.jot(f"(auto) Reached {self.battle['opponent']}, try {s['losses'].get(self.battle['opponent'], 0) + 1}. Party: {self.battle['party']}. Theirs: {self.battle['foe']}.")
            if s["losses"].get(self.battle["opponent"], 0) >= STUCK_LOSSES:
                # A walkover (user, Dec 2026): five losses are the finding; the run goes on to show the rest of
                # the game. The foe's Pokémon are left with 1 HP, so the game's own scripts hand out the Badge.
                base = self.at["gParties"] + 600
                for i in range(6):
                    if self.e.read(base + 100 * i + 86, 2) != b"\0\0":
                        self.e.write(base + 100 * i + 86, b"\1\0")
                for b in range(1, self.u8(self.at["gBattlersCount"]), 2):
                    at = self.at["gBattleMons"] + b * self.battle_mon_size + self.bm_hp
                    if self.e.read(at, 2) != b"\0\0":
                        self.e.write(at, b"\1\0")
        else:
            outcome = OUTCOMES.get(self.u8(self.at["gBattleOutcome"]) & 0x7F, "?")
            row = {**self.battle, "end": playtime, "outcome": outcome, "party_after": self.brief(self.party())}
            path = self.e.folder / "battles.csv"
            new = not path.exists()
            with open(path, "a", newline="") as file:
                writer = csv.DictWriter(file, fieldnames=list(row))
                if new:
                    writer.writeheader()
                writer.writerow(row)
            s["battles"] += 1
            lost = outcome in ("lost", "drew")  # a draw (both last Pokémon faint) whites you out like a loss
            if lost and row["opponent"]:
                s["losses"][row["opponent"]] = s["losses"].get(row["opponent"], 0) + 1
            if outcome == "caught" and row["kind"] == "wild" and getattr(self, "wild", 0) not in s.setdefault("owned", []):
                s["owned"].append(self.wild)
            if (lost or outcome == "caught") and row["kind"] != "tutorial":
                told = f"Lost to {row['opponent'] or 'a wild Pokémon'}{' (a draw)' if outcome == 'drew' else ''}" if lost else "Caught"
                self.jot(f"(auto) {told}: {row['foe']}. Party: {row['party_after']}.")
            if outcome == "won" and LEADER.match(row["opponent"]):
                self.jot(f"(auto) Won against {row['opponent']}.")
            self.battle = None
            if lost and row["opponent"] and s["losses"][row["opponent"]] >= STUCK_LOSSES:
                self.warning = (f"\n\nNOTE: that is loss {s['losses'][row['opponent']]} to {row['opponent']}. It is recorded as a fight this team "
                                "could not win. So the run can show the rest of the game, their Pokémon will have 1 HP from now on: heal, go back, "
                                "win it and carry on with the story.")
            elif lost and row["opponent"]:
                # Said once, right after the loss: what a friend watching would say.
                top = max((int(m.split(":")[1]) for m in row["foe"].split()), default=0)
                self.warning = (f"\nNOTE: loss {s['losses'][row['opponent']]} of {STUCK_LOSSES} to {row['opponent']} ({row['foe']}). Change something before "
                                f"the rematch: more Pokémon near Lv{top}, a catch or a TM that covers the weakness.")

    def poll(self) -> str:
        """Called after every tool: notes battles that began or ended and progress made, and applies the stuck rule.
        Returns a notice for the agent when the run is over, else ""."""
        if self.screen() not in ("CB2_Overworld", "BattleMainCB2"):
            return ""  # the title, the intro, a menu: before CONTINUE or NEW GAME the save data is noise (a Haiku run "won" Badge 1 at 0:04)
        try:
            playtime, badges, trainers, folder = self.playtime(), self.badges(), self.trainers_beaten(), self.map_folder()
        except Exception:
            return ""  # the title screen: no save data yet
        if os.environ.get("PLAY_RUN") and time.monotonic() - getattr(self, "snapped", 0) > 1:
            # A snapshot after every call. The emulator's own came every 30 seconds of play, and a session that ended
            # between two woke the next one up to a trip earlier, with the notes and the battle list ahead of the game
            # (Dec 17: runs "took over" in places they had left, and one was sent back out of a Gym it had walked into).
            self.snapped, self.snap_slot = time.monotonic(), 1 - getattr(self, "snap_slot", 0)
            try:
                self.e.command(f"savestate {self.e.folder / 'states' / 'auto.ss'}.{self.snap_slot}")
            except gba.ToolError:
                pass
        s = self.status
        if playtime > s["playtime"] + 1800 and s["playtime"] and not getattr(self, "jumped", False):
            self.jumped = True  # no call plays half an hour: a misread clock, unless the next look says the same
            return ""
        self.jumped = False
        if os.environ.get("PLAY_RUN") and not getattr(self, "quick", False):
            # A playthrough's Options (nobody watches it): text at once, no battle animations, battle style SET
            # (no "Will you switch?"). Bits of SaveBlock2's options, 6 and 7 bytes past the play time. Not BATTLE SPEED
            # FAST (bit 4): with it a thrown Poké Ball hangs the battle (found Dec 17; the game is fixed since).
            self.quick = True
            at = self.save2() + self.time_at + 6
            low, high = self.e.read(at, 2)
            speed, bits = (int(x, 0) for x in os.environ.get("PLAY_OPTIONS", "3,0b00110").split(","))
            self.e.write(at, bytes([low & 0xF8 | speed, high & ~0b10110 | bits]))
        self.book(playtime, badges, folder)
        levels = sum(m["level"] for m in self.party())  # training is progress too: a team that grows is not stuck
        if badges > s["badges"] or trainers > s["trainers"] or levels > s.get("levels", 0) or (folder not in s["maps"] and not folder.startswith("map ")):
            s["progress_at"] = playtime
        s["levels"] = max(levels, s.get("levels", 0))
        if badges > s["badges"]:
            self.jot(f"(auto) Badge {badges} won. Party: {self.brief(self.party())}.")
            if ASK_HINTS and badges <= UNTIL_BADGES:
                turn = zlib.crc32(self.e.folder.name.encode()) + badges
                team, question = TEAM_QUESTIONS[turn % len(TEAM_QUESTIONS)]
                self.warning = (f"\nNOTE: Badge {badges} is yours. Now your opinion of the stretch since the last one, before you go on: bug(kind=\"review\"), "
                                "starting with your score out of 10 written like 8/10, from 1 (I'd stop playing) to 10 (I couldn't put it down). 7 is not "
                                "allowed: decide between 6 and 8. Then what was fun, what dragged, what confused you, and whether your team felt "
                                "powerful (the Pokémon you could choose from, how they look, their moves) against bosses that are strong too.\n"
                                f"Then one screen: open {UI_SCREENS[turn % len(UI_SCREENS)]} with `keys` (look=True) and file "
                                "bug(kind=\"ui\") while it is up: name the screen, what is hard to read, find or understand, and the one change that would "
                                "make it clearer or more modern. The game's style is white cards, dark text and your type's colour. "
                                "If it is good as it is, say so. Then close it.\n"
                                f"Then one question, answered with bug(kind=\"review\", team=\"{team}\"), no score needed: {question} Then play on.")
        if folder not in s["maps"] and not folder.startswith("map "):
            s["maps"].append(folder)
        s.update(badges=max(badges, s["badges"]), trainers=max(trainers, s["trainers"]), playtime=playtime)
        kind = struct.unpack("<H", self.e.read(self.save1() + self.vars_at + 2 * (0x404E - 0x4000), 2))[0]  # VAR_MONOTYPE
        s["type"] = gba.TYPE_NAMES.get(kind, "?")  # the launcher restarts a run whose agent picked another type
        s["travel"] = os.environ.get("PLAY_TRAVEL", "flyer")  # explorer or flyer (travel.far_town): the boss numbers are read by it
        if s["state"] == "playing":
            worst = max(s["losses"].items(), key=lambda kv: kv[1], default=("", 0))
            # (the Hall of Fame room too: the game clear flag is set there, but the credits end in a reset, after which the save reads 0 until the game has loaded it)
            if self.flag(self.clear_flag) or badges >= UNTIL_BADGES or folder == "EverGrandeCity_HallOfFame":
                s["state"] = "done"
            elif playtime - s["progress_at"] >= STUCK_SECONDS:
                s["state"], s["why"] = "stuck", "two hours of play without a new badge, trainer or place"
        temporary = self.e.folder / "status.json.tmp"
        temporary.write_text(json.dumps(s))
        temporary.replace(self.e.folder / "status.json")  # replace is atomic: a crash can't leave half a file
        if s["state"] == "playing" and playtime - s["progress_at"] >= NUDGE_SECONDS and playtime - s.get("nudged_at", 0) >= NUDGE_SECONDS:
            s["nudged_at"] = playtime
            (self.e.folder / "status.json").write_text(json.dumps(s))
            return (f"\nNOTE: {(playtime - s['progress_at']) // 60} minutes of play without a new trainer, level, Badge or place "
                    f"(the run ends as stuck at {STUCK_SECONDS // 60}). Do something else: `state` for the next step, or `train`. If the game itself is in the way, `bug`.")
        if s["state"] in ("playing", "done") and getattr(self, "warning", ""):
            warning, self.warning = self.warning, ""
            return warning
        if s["state"] == "done":
            # A game that its job ended at a Badge (playthrough.py --until) has shown a part of the game, and its player is asked
            # about that part (TLS-244). With the Hall of Fame reached (the test of `done` above), about the whole game.
            part = s["badges"] >= UNTIL_BADGES and not (self.flag(self.clear_flag) or folder == "EverGrandeCity_HallOfFame")
            asked = f"the part of the game you played (Badges: {s['badges']} of {len(self.badge_flags)})" if part else "the whole game"
            return (f"\n\nRUN OVER: the run has reached its goal. First your review of {asked}, bug(kind=\"review\"): your score out of 10 "
                    "written like 8/10 (7 is not allowed), the best and the worst of it, and whether your team felt powerful against strong "
                    "bosses. Then a last note with `note`, and end with your summary.")
        if s["state"] == "stuck":
            return f"\n\nRUN OVER: this run is recorded as stuck ({s['why']}). Write a last note with `note`, and end with your summary."
        return ""
