"""Game's methods about Pokémon: the party and the PC decoded, how they are written out for the player, the battle as it
stands (who is out, the choices on screen) and how hard a move should hit.
Needs common; mixed into Game (game.py)."""

import struct

from .common import ITEM_IDS, ITEM_NAMES, MEGA_STONES, MOVE_NAMES, TM_MOVES, decode, is_mega

gba = None  # mcp_server, set by play_tools.register()


STATUS = ((0x07, "asleep"), (0x08, "poisoned"), (0x10, "burned"), (0x20, "frozen"), (0x40, "paralyzed"), (0x80, "badly poisoned"))
# The order of the four 12-byte blocks in a Pokémon's data, by personality % 24 (sSubstructOffsets in src/pokemon.c).
BLOCK_ORDER = [[0, 0, 0, 0, 0, 0, 1, 1, 2, 3, 2, 3, 1, 1, 2, 3, 2, 3, 1, 1, 2, 3, 2, 3],
               [1, 1, 2, 3, 2, 3, 0, 0, 0, 0, 0, 0, 2, 3, 1, 1, 3, 2, 2, 3, 1, 1, 3, 2]]
# Attacks the automatic battler doesn't lean on: they faint the user, or only work in a set-up it doesn't make.
RISKY = {"EXPLOSION", "SELF_DESTRUCT", "MISTY_EXPLOSION", "MEMENTO", "FINAL_GAMBIT", "FOCUS_PUNCH", "DREAM_EATER", "LAST_RESORT",
         "BELCH", "SNORE", "FAKE_OUT", "FIRST_IMPRESSION", "COUNTER", "MIRROR_COAT", "METAL_BURST", "BIDE", "SPIT_UP", "NATURAL_GIFT"}
# Never to weaken a Pokémon you want: these send it or yours away, go on by themselves, or hurt it again every turn.
NOT_TO_WEAKEN = {"DRAGON_TAIL", "CIRCLE_THROW", "U_TURN", "VOLT_SWITCH", "FLIP_TURN", "OUTRAGE", "THRASH", "PETAL_DANCE", "RAGING_FURY",
                 "ROLLOUT", "ICE_BALL", "UPROAR", "WRAP", "BIND", "CLAMP", "FIRE_SPIN", "WHIRLPOOL", "SAND_TOMB", "INFESTATION",
                 "MAGMA_STORM", "SNAP_TRAP", "THUNDER_CAGE", "SALT_CURE",
                 # the fight can double their strength, which `damage` can't see: they passed for safe and knocked it out (TLS-062)
                 "PAYBACK", "REVENGE", "AVALANCHE", "ASSURANCE", "VENOSHOCK", "HEX", "BRINE", "FACADE", "ACROBATICS", "STOMPING_TANTRUM",
                 "TEMPER_FLARE", "LASH_OUT", "BOLT_BEAK", "FISHIOUS_REND", "WEATHER_BALL", "TERRAIN_PULSE", "RAGE_FIST", "LAST_RESPECTS"}


class ReadsPokemon:
    """Game's reading of Pokémon, in the party, in the PC and in battle."""

    # -- Pokémon --
    def mon(self, slot: bytes) -> dict | None:
        """One 100-byte party slot, decoded: see struct BoxPokemon and the four substructs in include/pokemon.h."""
        personality, ot_id = struct.unpack_from("<II", slot, 0)
        if not slot[19] & 2:
            return None
        words = [word ^ personality ^ ot_id for word in struct.unpack_from("<12I", slot, 32)]
        blocks = struct.pack("<12I", *words)
        growth = blocks[12 * BLOCK_ORDER[0][personality % 24]:][:12]
        attacks = blocks[12 * BLOCK_ORDER[1][personality % 24]:][:12]
        species = struct.unpack_from("<H", growth)[0] & 0x7FF
        moves = [m & 0x7FF for m in struct.unpack_from("<4H", attacks)]
        hp, max_hp = struct.unpack_from("<HH", slot, 86)
        name = gba.SPECIES_NAMES.get(species, f"species {species}")
        # "id" tells them apart while the party is reordered. Shedinja is a copy of its Ninjask (personality and trainer
        # id), so whether it is one is part of it (TLS-081). Not the species: a Mega is another, and the same Pokémon.
        return {"id": (personality, ot_id, name == "SHEDINJA"), "species": species, "name": name, "egg": bool(slot[19] & 4),
                "level": slot[84], "hp": hp, "max_hp": max_hp, "status": struct.unpack_from("<I", slot, 80)[0],
                "item": struct.unpack_from("<I", growth)[0] >> 16 & 0x3FF,
                "moves": [(m, attacks[8 + i] & 0x7F) for i, m in enumerate(moves) if m]}

    def party(self, enemy: bool = False) -> list[dict]:
        data = self.e.read(self.at["gParties"] + (600 if enemy else 0), 600)
        return [m for m in (self.mon(data[i * 100:(i + 1) * 100]) for i in range(6)) if m]

    def boxed(self, own: bool, but: set = frozenset()) -> list[tuple[int, int, str]]:
        """(box, place, name) of the Pokémon in the PC: those of your type (own), or all the others."""
        out, start, size = [], self.u32(self.at["gPokemonStoragePtr"]) + self.boxes_at, self.box_mon_size
        for box in range(14):
            data = self.e.read(start + box * 30 * size, 30 * size)
            for place in range(30):
                mon = self.mon(data[place * size:(place + 1) * size] + bytes(100 - size))
                if mon and not mon["egg"] and (box, place) not in but and own == (self.status.get("type") in self.e.types_of(mon["species"])):
                    out.append((box, place, mon["name"]))
        return out

    def to_send(self) -> list[tuple[int, int, str]]:
        """What the exchange aide takes from the PC, those already picked left out."""
        picks = self.e.read(self.at["sExchangeMons"], 2 * self.u8(self.at["sExchangeCount"]))
        return self.boxed(False, {(picks[i], picks[i + 1]) for i in range(0, len(picks), 2)})

    def exchanging(self) -> bool:
        """The PC is open for the exchange aide's three picks."""
        return "PokeStorage" in self.screen() and bool(self.u8(self.at["sExchangeWanted"]))

    def teachable(self, species: int) -> list[int]:
        """The moves a species can be taught (gSpeciesInfo's teachableLearnset, up to MOVE_UNAVAILABLE)."""
        table, size = self.at["gSpeciesInfo"] - gba.ROM_START, gba.SPECIES_INFO_SIZE
        # The field's place in an entry: where Bulbasaur's (species 1) points to its list.
        field = 4 * struct.unpack_from(f"<{size // 4}I", self.e.rom, table + size).index(self.at["sBulbasaurTeachableLearnset"])
        at = (struct.unpack_from("<I", self.e.rom, table + species * size + field)[0]
              or struct.unpack_from("<I", self.e.rom, table + field)[0]) - gba.ROM_START
        moves = []
        while (move := struct.unpack_from("<H", self.e.rom, at + 2 * len(moves))[0]) != 0xFFFF:
            moves.append(move)
        return moves

    def tm_learners(self, item: int) -> list[str] | None:
        """Who in the party can learn the TM, as the shop's screen decides it (CanMonotypeLearnTm, src/monotype/tm_facts.c):
        no Egg, the move is in the species' teachable list, not known already. None: the item is not a TM."""
        name = ITEM_NAMES.get(item, "")
        if not name.startswith("TM"):
            return None
        wanted = TM_MOVES[int(name[2:]) - 1].upper().replace(" ", "_")
        move = next(number for number, known in MOVE_NAMES.items() if known == wanted)
        return [m["name"] for _, m in self.team()
                if not m["egg"] and move not in [known for known, _ in m["moves"]] and move in self.teachable(m["species"])]

    def team(self) -> list[tuple[int, dict]]:
        """Your party with each Pokémon's number. In a battle the numbers stay those of its start: the game puts the one that
        is out first while its party screen is open, and "switch 3" then named someone else than `state` had (Dec 22)."""
        party = self.party()
        known = self.roster if self.fight and self.in_battle() and {m["id"] for m in party} <= set(self.roster) else [m["id"] for m in party]
        return sorted(((known.index(m["id"]) + 1, m) for m in party), key=lambda pair: pair[0])

    def own_battlers(self) -> range:
        """The battlers you choose for: 0, and 2 in a double battle of your own. In a tag battle 2 is your partner's."""
        return range(0, 1 if self.u32(self.at["gBattleTypeFlags"]) & 0x40 else self.u8(self.at["gBattlersCount"]), 2)  # BATTLE_TYPE_MULTI

    def chooser(self) -> int:
        """The battler of yours the game is asking: whose party screen is open, else whose menu waits."""
        if "PartyMenu" in self.screen():
            return self.u8(self.at["gBattlerInMenuId"])
        return next((b for b in self.own_battlers() if "Input" in self.controller(b)), 0)

    def number_out(self, battler: int) -> int:
        """The party number of the Pokémon a battler of yours is (or was, when it has fainted)."""
        return self.u8(self.at["gBattlerPartyIndexes"] + battler) + 1

    def bench(self) -> list[tuple[int, dict]]:
        """(number, Pokémon) of those the game will let in: not fainted, no Egg, not out already, and not the one your
        other Pokémon is switching to this turn (picked: what `battle` sent for it)."""
        taken = {self.number_out(b) for b in self.own_battlers()}
        if self.picked and self.picked[0] == self.u8(self.at["gBattleTurnCounter"]) and self.picked[1] != self.chooser():
            taken.add(self.picked[2])
        return [(number, m) for number, m in self.team() if m["hp"] and not m["egg"] and number not in taken]

    def move_text(self, move: int, pp: int) -> str:
        """Thunderbolt (ELECTRIC, special, power 90, PP 12/15): what the game's own move screens show."""
        at = self.at["gMovesInfo"] - gba.ROM_START + move * self.move_size
        word, word2 = struct.unpack_from("<II", self.e.rom, at + 8)
        kind, power = gba.TYPE_NAMES.get(word >> 16 & 31, "?"), word >> 23
        category = ("?", "physical", "special", "status")[word >> 21 & 3]  # enum DamageCategory
        accuracy = word2 & 0x7F
        return (f"{MOVE_NAMES.get(move, move)} ({kind}, {category}" + (f", power {power}" if power else "") +
                (f", accuracy {accuracy}" if accuracy else "") + f", PP {pp}/{self.e.rom[at + 14]})")

    def move_pp(self, move: int) -> int:
        """A move's full PP."""
        return self.e.rom[self.at["gMovesInfo"] - gba.ROM_START + move * self.move_size + 14]

    @staticmethod
    def status_text(status: int) -> str:
        return next((f" {name}" for mask, name in STATUS if status & mask), "")

    def mon_text(self, mon: dict, moves: bool = True) -> str:
        if mon["egg"]:
            return "an Egg"
        text = f"{mon['name']} Lv{mon['level']} HP {mon['hp']}/{mon['max_hp']}{self.status_text(mon['status'])} [{'/'.join(self.e.types_of(mon['species']))}]"
        if mon["item"]:
            text += f" holds {ITEM_NAMES.get(mon['item'], mon['item'])}"
        if moves:
            text += "".join(f"\n      {i}. {self.move_text(m, pp)}" for i, (m, pp) in enumerate(mon["moves"], 1))
        return text

    def brief(self, mons: list[dict]) -> str:
        return " ".join(f"{m['name']}:{m['level']}" for m in mons)

    # -- battle --
    def battler(self, index: int) -> dict:
        b = self.e.read(self.at["gBattleMons"] + index * self.battle_mon_size, self.battle_mon_size)
        species, = struct.unpack_from("<H", b, 0)
        return {"species": species, "name": gba.SPECIES_NAMES.get(species, f"species {species}"), "level": b[self.bm_level],
                "hp": struct.unpack_from("<H", b, self.bm_hp)[0], "max_hp": struct.unpack_from("<H", b, self.bm_max_hp)[0],
                "status": struct.unpack_from("<I", b, self.bm_status)[0],
                "types": [gba.TYPE_NAMES.get(t, "?") for t in dict.fromkeys(b[self.bm_types:self.bm_types + 2])],
                "moves": [(m, b[self.bm_pp + i]) for i, m in enumerate(struct.unpack_from("<4H", b, self.bm_moves)) if m]}

    def matchup(self, kind: int, types: list[str]) -> float:
        """A move type against a Pokémon's types, from the game's own table (x1 is 1.0)."""
        ids, table, result = {n: i for i, n in gba.TYPE_NAMES.items()}, self.at["gTypeEffectivenessTable"] - gba.ROM_START, 1.0
        for t in types:
            result *= struct.unpack_from("<I", self.e.rom, table + 4 * (kind * self.type_count + ids.get(t, 0)))[0] / 4096
        return result

    def move_value(self, move: int, own_types: list[str], foe_types: list[str] | None = None) -> float:
        """How much an attack should hurt: power x accuracy x 1.5 for its own type x the type match-up (when the foe is
        known). 0 for a status move. Moves that only work now and then, or cost the user the fight, count as weak."""
        at = self.at["gMovesInfo"] - gba.ROM_START + move * self.move_size
        word, word2 = struct.unpack_from("<II", self.e.rom, at + 8)
        kind, power, accuracy = word >> 16 & 31, word >> 23, word2 & 0x7F
        if (word >> 21 & 3) == 3:
            return 0.0
        value = float(power if power > 1 else 50)  # (power 1: decided in battle, like Low Kick or a fixed-damage move)
        if MOVE_NAMES.get(move) in RISKY:
            value = 5.0
        value *= (accuracy or 100) / 100 * (1.5 if gba.TYPE_NAMES.get(kind) in own_types else 1)
        return value * self.matchup(kind, foe_types) if foe_types is not None else value

    def damage(self, move: int, by: dict | None = None) -> float:
        """About the HP your attack takes off the foe, without a critical hit. 0 when that can't be told: a status
        move, several hits, a strength set in the fight, one that costs the user or is no good for catching.
        by: one of yours that is not out, as {"level", "types", "attack": (physical, special)}."""
        word, hits = struct.unpack_from("<I8xI", self.e.rom, self.at["gMovesInfo"] - gba.ROM_START + move * self.move_size + 8)
        kind, category, power = gba.TYPE_NAMES.get(word >> 16 & 31), word >> 21 & 3, word >> 23
        if category not in (1, 2) or power <= 1 or MOVE_NAMES.get(move) in RISKY | NOT_TO_WEAKEN or hits >> 8 & 1 or (hits >> 4 & 15) > 1:
            return 0.0
        me, foe = by or self.battler(0), self.battler(1)
        stat = 2 if category == 1 else 8  # BattlePokemon: attack and defense at 2, spAttack and spDefense at 8
        attack = by["attack"][category - 1] if by else struct.unpack("<H", self.e.read(self.at["gBattleMons"] + stat, 2))[0]
        _, defense = struct.unpack("<HH", self.e.read(self.at["gBattleMons"] + self.battle_mon_size + stat, 4))
        base = (2 * me["level"] // 5 + 2) * power * attack / max(1, defense) / 50 + 2
        return base * (1.5 if kind in me["types"] else 1) * self.matchup(word >> 16 & 31, foe["types"])

    def best_move(self, battler: int = 0) -> tuple[int, int]:
        """(the attack 1-4, the foe 1-2) with which this Pokémon of yours should hurt a foe most; (0, 0) if none can."""
        me, best, pick = self.battler(battler), 0.0, (0, 0)
        duds, turn, refused = getattr(self, "duds", set()), self.u8(self.at["gBattleTurnCounter"]), getattr(self, "refused", set())
        for target, index in ((1, 1), (2, 3)):
            foe = self.battler(index) if index < self.u8(self.at["gBattlersCount"]) else None
            if not foe or not foe["hp"]:
                continue
            for number, (move, pp) in enumerate(me["moves"], 1):
                score = self.move_value(move, me["types"], foe["types"]) if pp and (move, foe["species"]) not in duds and (turn, battler, move) not in refused else 0.0
                if score > best:
                    best, pick = score, (number, target)
        return pick

    def best_switch(self, skip: set = frozenset()) -> list[int]:
        """Party numbers that can come in, best first against the foe standing: its best attack's value, less if the foe's
        types hit it hard, scaled by the HP it has left."""
        count = self.u8(self.at["gBattlersCount"])
        foes = [f for f in (self.battler(i) for i in range(1, count, 2)) if f["hp"]]
        ids, ranked = {n: i for i, n in gba.TYPE_NAMES.items()}, []
        for number, mon in self.bench():
            if number in skip:
                continue
            types = self.e.types_of(mon["species"])
            attack = max((self.move_value(m, types, f["types"]) for m, pp in mon["moves"] if pp for f in foes), default=0.0) if foes else 1.0
            danger = max((self.matchup(ids.get(t, 0), types) for f in foes for t in f["types"]), default=1.0)
            ranked.append(((attack + 1) / max(danger, 0.25) * (mon["hp"] / mon["max_hp"]) ** 0.5, number))
        return [number for _, number in sorted(ranked, reverse=True)]

    def box_lines(self) -> list[str]:
        """The lines of an open script_menu.c choice box as the screen shows them, # where one cannot be read; [] if none is up.
        Read off the window, not from the list the box was made with: the PC's, the ferry's and the spray's boxes write their own."""
        data = self.e.read(self.at["gTasks"], 16 * self.task_size)
        for i in range(16):
            task = data[i * self.task_size:(i + 1) * self.task_size]
            if task[4] and self.functions.get(struct.unpack_from("<I", task)[0] & ~1, "") == "Task_HandleMultichoiceInput":
                window, = struct.unpack_from("<h", task, 8 + 2 * 6)  # tWindowId
                for at in self.menus:  # menu.c's sMenu: where the cursor goes, one place a line
                    left, top, _, _, last, of, _, _, step = struct.unpack("<BBbbbBBBB", self.e.read(at, 9))
                    if of == window and step:
                        return [self.window_line(window, left + 8, top + step * k) for k in range(last + 1)]
        return []

    def choices(self) -> list[str]:
        """The lines of the choice box a script has open (script_menu.c's multichoice), or [] (none, or not all readable)."""
        data = self.e.read(self.at["gTasks"], 16 * self.task_size)
        for i in range(16):
            task = data[i * self.task_size:(i + 1) * self.task_size]
            if task[4] and self.functions.get(struct.unpack_from("<I", task)[0] & ~1, "") == "Task_HandleScrollingMultichoiceInput":
                # A scrolling list (the exchange aide's): each line's text and number are in RAM.
                items, count = struct.unpack_from("<I", task, 8 + 2 * 3)[0], struct.unpack_from("<h", task, 8 + 2 * 5)[0]
                if not 0x02000000 <= items < 0x04000000 or not 0 < count <= 100:
                    return []
                names = [at for at, _ in struct.iter_unpack("<Ii", self.e.read(items, 8 * count))]
                return [decode((self.e.read(at, 60) if at < 0x08000000 else self.e.rom[at - gba.ROM_START:at - gba.ROM_START + 60]) + b"\xff") for at in names]
        lines = self.box_lines()
        return lines if all(line and "#" not in line for line in lines) else []

    def choice_cursor(self, count: int) -> int:
        """The line the open choice box's cursor is on (0 first): menu.c's sMenu, the one drawn in the box's window."""
        data = self.e.read(self.at["gTasks"], 16 * self.task_size)
        for i in range(16):
            task = data[i * self.task_size:(i + 1) * self.task_size]
            if task[4] and self.functions.get(struct.unpack_from("<I", task)[0] & ~1, "") == "Task_HandleScrollingMultichoiceInput":
                inner = struct.unpack_from("<h", task, 8)[0] * self.task_size + 8  # its list's own task: struct ListMenu, scrollOffset and selectedRow after the template
                return sum(struct.unpack_from("<HH", data, inner + 0x18))
            if task[4] and self.functions.get(struct.unpack_from("<I", task)[0] & ~1, "") == "Task_HandleMultichoiceInput":
                window, = struct.unpack_from("<h", task, 8 + 2 * 6)  # tWindowId
                for at in self.menus:
                    menu = self.e.read(at, 12)  # left, top, cursorPos, minCursorPos, maxCursorPos, windowId...
                    if menu[5] == window and menu[4] == count - 1:
                        return menu[2]
        return 0

    def controller(self, battler: int) -> str:
        return self.functions.get(self.u32(self.at["gBattlerControllerFuncs"] + 4 * battler) & ~1, "?")

    def held(self, battler: int) -> str:
        """Why the game won't let this Pokémon switch out: " trapped (Sand Tomb)" and the like, else "". Read off the bits
        of struct Volatiles (include/pokemon.h), which follow status1: wrapped, wrappedMove, escapePrevention, root."""
        first, second, _, fourth = struct.unpack("<4I", self.e.read(self.at["gBattleMons"] + battler * self.battle_mon_size + self.bm_status + 4, 16))
        if fourth >> 2 & 1:
            return " rooted (Ingrain)"
        if first >> 21 & 1:
            return f" trapped ({MOVE_NAMES.get(second & 0x3FF, 'a binding move').replace('_', ' ').title()})"
        return " trapped (can't switch or run)" if second >> 26 & 1 else ""

    def practice(self) -> bool:
        """Is this the mentor's practice fight (src/monotype/practice.c)? The guardian is borrowed for it."""
        return "gMonotypePracticeBattle" in self.at and bool(self.u8(self.at["gMonotypePracticeBattle"]))

    def mega_refusal(self, battler: int) -> str:
        """"" if the Pokémon that is out as this battler of yours can Mega Evolve this turn, else why not: what the game
        asks (CanMegaEvolve, src/battle_util.c): the Mega Ring, the stone of its species held, no Mega yet this battle."""
        if ITEM_IDS["MEGA_RING"] not in [item for item, _ in self.bag()["Key Items"]]:
            return "you have no MEGA RING yet (the second trial gives it)"
        party = self.party()
        # (a Mega that fainted is its old form again, so what was seen is kept for the battle)
        self.mega_used |= any(is_mega(m["name"]) for m in party)
        if self.mega_used:
            return "one Pokémon of yours has Mega Evolved in this battle already"
        if not any(pp for _, pp in self.battler(battler)["moves"]):  # Struggle: no move list opens, so no START
            return "no move has PP left"
        name, slot = self.battler(battler)["name"], self.u8(self.at["gBattlerPartyIndexes"] + battler)
        item = ITEM_NAMES.get(party[slot]["item"], "") if slot < len(party) else ""
        if name not in MEGA_STONES.get(item, ()):
            return f"{name} holds no Mega Stone of its own"
        return ""

    def battle_text(self, short: bool = False) -> str:
        """The battle as the screen shows it: your Pokémon in full, the foe's name, level, types and HP bar."""
        count = self.u8(self.at["gBattlersCount"])
        asking = next((b for b in range(0, count, 2) if "Input" in self.controller(b)), None)
        lines = [f"  Double battle. It is {self.battler(asking)['name']}'s turn to choose."] if count > 2 and asking is not None else []
        for index in range(count):
            b = self.battler(index)
            if not b["hp"] and index % 2:
                continue
            if not b["hp"] and count > 2 and index in self.own_battlers() and not self.bench():
                lines.append(f"  {b['name']} fainted and no one is left to send in: the battle goes on without it.")
                continue
            if index % 2:  # the foe: a player sees a bar, not a number
                lines.append(f"  Foe: {b['name']} Lv{b['level']} [{'/'.join(b['types'])}] HP about {max(1, round(100 * b['hp'] / max(1, b['max_hp'])))}%{self.status_text(b['status'])}")
            else:
                lines.append(f"  Yours: {b['name']} Lv{b['level']} [{'/'.join(b['types'])}] HP {b['hp']}/{b['max_hp']}{self.status_text(b['status'])}{self.held(index)}" +
                             (" (can Mega Evolve: fight N mega)" if b["hp"] and index in self.own_battlers() and (count == 2 or index == asking)
                              and not self.mega_refusal(index) else "") +
                             ("\n      " + ", ".join(f"{i}. {self.move_text(m, pp).split(' (')[0]} PP {pp}" for i, (m, pp) in enumerate(b["moves"], 1))  # every turn's reply: names only; `state` has the rest
                              if short else "".join(f"\n      {i}. {self.move_text(m, pp)}" for i, (m, pp) in enumerate(b["moves"], 1))))
        return "\n".join(lines)
