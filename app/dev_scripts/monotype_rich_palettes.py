#!/usr/bin/env python3
"""Monotype: richer colours for every Pokemon, by one rule (the owner's pick).

Deeper shadows, brighter highlights, fuller colour, a cooler shade for greys, and the black line becomes a very dark
tone of the body colour. The .pal files in graphics/pokemon stay as they are: the build runs this script instead of
gbagfx (graphics_file_rules.mk), so the richer palettes exist only in build/assets and are never committed.

    python3 app/dev_scripts/monotype_rich_palettes.py --check     every palette against the guard rails
    python3 dev_scripts/monotype_rich_palettes.py --build DIR     every palette into DIR, as the build does (from app/)
    python3 dev_scripts/monotype_rich_palettes.py IN.pal OUT.gbapal   one palette (make, if one is missing)

A shade never ends paler than today: where brighter or deeper would cost it strength (the strongest yellows, a
colour at the screen's limit), its lightness moves less or not at all.

Guard rails: a shade that would break one goes back to today's colour (--check counts them).
  * No colour is paler: its saturation (chroma over lightness, OKLab, as the screen shows it) stays at least 96% of
    today's, less 0.004 for the screen's steps.
  * Two colours that differ on the screen today still differ.
  * The darkest colour stays the darkest, the lightest the lightest, and a tinted line no lighter than a clearly
    lighter shade.
  * Index 0 (transparent) and whites are not touched.
  * A blue never turns violet, a grey never lilac, a brown or khaki grey never blue, and no coloured shade moves
    more than 20 degrees of hue.

The overworld followers and the icons have palettes of their own and keep today's colours.
Standard library only: the build needs it.
"""
import math
import os
import re
import struct
import sys
import zlib
from functools import lru_cache
from pathlib import Path

APP = Path(__file__).resolve().parent.parent
GFX = APP / "graphics/pokemon"
# The battle palettes (front, back, summary, Pokedex). The same list as the patterns in graphics_file_rules.mk;
# --check fails if the two disagree. The GBA-style *_gba.pal files belong to a setting the hack has off.
BATTLE_PALETTE = re.compile(r"graphics/pokemon/(.+/)?(normal|shiny|normalf|shinyf)\.pal|graphics/pokemon/alcremie/(\w+)/\3_\w+\.pal")
NOT_POKEMON = ("egg", "question_mark")  # the Egg and the "?" placeholder keep their colours
HUE_LIMIT = 20                          # degrees a clearly coloured shade may move
STRENGTH, ROUNDING = 0.96, 0.004        # the least of today's saturation a colour keeps, and the screen's steps


# --- files ------------------------------------------------------------------
def read_pal(path):
    lines = path.read_text().split("\n")
    count = int(lines[2])
    return [tuple(int(v) for v in line.split()) for line in lines[3:3 + count]]


def gbapal(colors):
    return b"".join(struct.pack("<H", r >> 3 | g >> 3 << 5 | b >> 3 << 10) for r, g, b in colors)


@lru_cache(maxsize=None)
def pixels(path):
    """The colour indices of an indexed, non-interlaced PNG, row by row."""
    data = path.read_bytes()
    width, height, depth, kind, _, _, interlace = struct.unpack(">IIBBBBB", data[16:29])
    if kind != 3 or interlace or depth not in (4, 8):
        sys.exit(f"{path}: not a 4 or 8 bit indexed PNG without interlace")
    packed, at = b"", 8
    while at < len(data):
        size, name = struct.unpack(">I4s", data[at:at + 8])
        if name == b"IDAT":
            packed += data[at + 8:at + 8 + size]
        at += size + 12
    raw, stride = zlib.decompress(packed), (width * depth + 7) // 8
    rows, above = [], bytes(stride)
    for y in range(height):
        start = y * (stride + 1)
        method, row = raw[start], bytearray(raw[start + 1:start + 1 + stride])
        if method:
            for x in range(stride):
                a, b, c = (row[x - 1] if x else 0), above[x], (above[x - 1] if x else 0)
                if method == 1:
                    add = a
                elif method == 2:
                    add = b
                elif method == 3:
                    add = (a + b) // 2
                else:
                    p = a + b - c
                    add = min((a, b, c), key=lambda v: abs(p - v))
                row[x] = (row[x] + add) & 255
        above = row
        if depth == 4:
            rows.append([v for byte in row for v in (byte >> 4, byte & 15)][:width])
        else:
            rows.append(list(row))
    return rows


def picture(folder, names):
    """The first of the names in the folder or above it: many forms use their species' pictures."""
    while True:
        for name in names:
            if (folder / name).exists():
                return folder / name
        if folder == GFX:
            return None
        folder = folder.parent


def usage(path):
    """How often each index is drawn in the first frame of the front and back pictures, and every index any frame draws."""
    female = path.stem in ("normalf", "shinyf")
    count, used = [0] * 16, set()
    for names in (("anim_front.png", "front.png"), ("back.png",)):
        if female:
            names = tuple(n.replace(".png", "f.png") for n in names) + names
        found = picture(path.parent, names)
        if found is None:
            sys.exit(f"{path}: no {names[-1]} beside or above it")
        rows = pixels(found)
        for row in rows[:64]:
            for i in row[:64]:
                if i < 16:
                    count[i] += 1
        used.update(i for row in rows for i in row)
        other = found.with_name(found.stem + "f.png")  # the female pictures share the palette
        if not female and other.exists():
            used.update(i for row in pixels(other) for i in row)
    count[0] = 0
    return count, {i for i in used if 0 < i < 16}


# --- colour -----------------------------------------------------------------
def screen(c):
    """What the screen shows for a palette entry: 5 bits a channel."""
    return tuple((v >> 3) << 3 | (v >> 3) >> 2 for v in c)


def _lin(v):
    v /= 255
    return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4


def _srgb(v):
    v = max(0.0, min(1.0, v))
    return 255 * (12.92 * v if v <= 0.0031308 else 1.055 * v ** (1 / 2.4) - 0.055)


@lru_cache(maxsize=None)
def lch(c):
    """Lightness, chroma and hue (OKLab)."""
    r, g, b = (_lin(v) for v in c)
    l = (0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b) ** (1 / 3)
    m = (0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b) ** (1 / 3)
    s = (0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b) ** (1 / 3)
    lightness = 0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s
    a = 1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s
    bb = 0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s
    return lightness, math.hypot(a, bb), math.degrees(math.atan2(bb, a)) % 360


def rgb(L, C, h):
    for _ in range(40):  # too vivid for the screen: less chroma, same lightness and hue
        a, b = C * math.cos(math.radians(h)), C * math.sin(math.radians(h))
        l = (L + 0.3963377774 * a + 0.2158037573 * b) ** 3
        m = (L - 0.1055613458 * a - 0.0638541728 * b) ** 3
        s = (L - 0.0894841775 * a - 1.2914855480 * b) ** 3
        out = (4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
               -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
               -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s)
        if all(-0.002 <= v <= 1.002 for v in out):
            break
        C *= 0.95
    return tuple(min(248, int(round(_srgb(v) / 8)) * 8) for v in out)


def toward(h, target, by):
    d = (target - h + 180) % 360 - 180
    return (h + max(-by, min(by, d))) % 360


def apart(a, b):
    return abs((a - b + 180) % 360 - 180)


def saturation(c):
    L, C, _ = lch(screen(c))
    return C / max(L, 0.05)


def paler(old, new):
    return screen(new) != screen(old) and saturation(new) < STRENGTH * saturation(old) - ROUNDING


def is_white(c):
    L, C, _ = lch(screen(c))
    return L >= 0.92 and C < 0.045


def is_line(c):
    L, C, _ = lch(c)
    return L < 0.30 and C < 0.07


def is_warm_grey(c):
    L, C, h = lch(c)
    return 0.012 <= C < 0.045 and (h < 110 or h >= 340)


def turns_violet(old, new):
    """A blue (more green than red) that no longer is one."""
    r, g, b = screen(old)
    R, G, B = screen(new)
    return b > g > r and B > R and R > max(0, G - min(8, g - r))


def turns_lilac(old, new):
    """A grey that is not lilac today and would be."""
    r, g, b = screen(old)
    R, G, B = screen(new)
    return lch(old)[1] < 0.045 and not is_warm_grey(old) and B > G and R >= G > 0 and not (b > g and r >= g)


def keep_hue(old, new):
    """Rounding to 5 bits and the screen's limits push blue to violet: take red out until it is blue again."""
    if turns_violet(old, new) or turns_lilac(old, new):
        r, g, _ = screen(old)
        step = min(8, max(0, g - r)) if turns_violet(old, new) else 8
        return (max(0, new[1] - step) // 8 * 8, new[1], new[2])
    return new


# --- the rule ---------------------------------------------------------------
def body_hue(pal, count):
    """The hue most of the sprite's coloured pixels have, and how much of the sprite is coloured at all."""
    coloured = [(lch(pal[i]), count[i]) for i in range(1, 16) if count[i]]
    total = sum(w for (L, C, h), w in coloured if L > 0.3)
    bins = [(c, w) for c, w in coloured if c[1] > 0.06 and c[0] > 0.3]
    if not bins:
        return None, 0
    best = max((h for (L, C, h), w in bins), key=lambda x: sum(w for (L, C, h), w in bins if apart(h, x) < 30))
    near = [(c, w) for c, w in bins if apart(c[2], best) < 30]
    s = sum(w * math.sin(math.radians(c[2])) for c, w in near)
    k = sum(w * math.cos(math.radians(c[2])) for c, w in near)
    return math.degrees(math.atan2(s, k)) % 360, sum(w for c, w in bins) / max(1, total)


def shade(color, body, share):
    L, C, h = lch(color)
    if is_white(color):                                    # eyes, teeth, bellies, glints
        return color
    if is_line(color):                                     # the black line: a very dark tone of the body
        if body is not None and share > 0.4:
            line = rgb(max(0.21, L + 0.03), 0.065, body)
            return color if paler(color, line) else line
        return color
    light = L                                              # the lightness the shade goes to
    if C < 0.045:                                          # greys: a cooler, deeper shade
        if L < 0.92:
            light = L - 0.04 * min(1, (0.92 - L) / 0.15)
            if is_warm_grey(color):                        # brown and khaki keep their hue
                pass
            elif C >= 0.012:                               # a cool grey: never past blue
                C, h = max(C, 0.022), min(h, 255)
            else:                                          # a plain grey, the pale ones only a little
                C, h = (0.016 if light > 0.72 else 0.022), 255
    elif L < 0.56:                                         # shadow: deeper, fuller, a little to violet
        light, C, h = L - 0.055, C * 1.18, toward(h, 278, 6)
    elif L < 0.72:                                         # middle
        light, C = L - 0.01, C * 1.14
    else:                                                  # light: brighter, a little warm
        light, C, h = min(0.94, L + 0.035), C * 1.10, toward(h, 95, 7)
    for part in (1, 0.6, 0.3, 0):                          # less brighter or deeper, until it is no paler
        new = keep_hue(color, rgb(L + part * (light - L), C, h))
        if not paler(color, new):
            return new
    return color


def keep_apart(new, old, order):
    """No two shades may become one: nudge the later one lighter or darker until it is its own."""
    taken = {}
    for i in order:
        L, C, h = lch(new[i])
        for step in (0, 1, -1, 2, -2, 3, -3, 4, -4):
            c = new[i] if step == 0 else keep_hue(old[i], rgb(min(0.97, max(0.1, L + 0.028 * step)), C, h))
            if (not step or not paler(old[i], c)) and taken.get(screen(c), screen(old[i])) == screen(old[i]):
                break
        else:
            c = new[i]                                      # no room for it: broken() puts one of the two back
        new[i] = c
        taken[screen(c)] = screen(old[i])


def hue_moved(old, new):
    """A clearly coloured shade that is another hue now (a pale blue at the screen's limit goes to cyan)."""
    C, h = lch(old)[1:]
    return not is_line(old) and C >= 0.06 and apart(lch(screen(new))[2], lch(screen(old))[2]) > HUE_LIMIT


def broken(old, new, used):
    """The entries to put back: the ones that are paler or whose hue moved, and one side of each pair of shades that
    merged or swapped their order."""
    was = {i: lch(screen(old[i]))[0] for i in used}
    now = {i: lch(screen(new[i]))[0] for i in used}
    darkest, lightest = min(was.values()), max(was.values())
    back = {i for i in used if new[i] != old[i] and (paler(old[i], new[i]) or hue_moved(old[i], new[i]))}
    for a in used:          # a: the shade that has to stay below b
        for b in used:
            if a == b:
                continue
            merged = screen(new[a]) == screen(new[b]) and screen(old[a]) != screen(old[b])
            swapped = was[a] < was[b] and now[a] > now[b] and (
                was[a] == darkest or was[b] == lightest or (is_line(old[a]) and was[b] - was[a] > 0.03))
            if merged or swapped:
                changed = [i for i in (a, b) if new[i] != old[i]]
                line = [i for i in changed if is_line(old[i])]
                back.update(line or changed)
    return back


def richer(pal, count, used):
    """A palette -> (the richer one, the entries the guard rails put back)."""
    size = len(pal)
    pal = pal + [(0, 0, 0)] * (16 - size)
    body, share = body_hue(pal, count)
    new = [pal[0]] + [shade(c, body, share) for c in pal[1:]]
    used = sorted(i for i in used if i < size)
    keep_apart(new, pal, [i for i in used if count[i]] + [i for i in used if not count[i]])
    reverted = set()
    while back := broken(pal, new, used):
        for i in back:
            new[i] = pal[i]
        reverted |= back
    return new[:size], reverted


def is_richened(path):
    rel = path.resolve().relative_to(APP).as_posix()
    return bool(BATTLE_PALETTE.fullmatch(rel)) and path.parent.name not in NOT_POKEMON and path.parent.parent.name not in NOT_POKEMON


def convert(source, target):
    pal = read_pal(source)
    if is_richened(source):
        pal = richer(pal, *usage(source.resolve()))[0]
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(gbapal(pal))


def game_palettes():
    """Every Pokemon palette the game includes, from app/."""
    source = (APP / "src/data/graphics/pokemon.h").read_text()
    return sorted(set(re.findall(r'INCGFX_U16\("(graphics/pokemon/[^"]+\.pal)", *"\.gbapal"\)', source)))


def build(assets):
    for rel in game_palettes():
        if BATTLE_PALETTE.fullmatch(rel):
            convert(APP / rel, assets / (rel + ".gbapal"))


# --- the check --------------------------------------------------------------
def rails(old, new, used):
    """The names of the guard rails one palette breaks."""
    bad = set()
    if new[0] != old[0]:
        bad.add("index 0 changed")
    used = [i for i in used if i < len(old)]
    was = {i: lch(screen(old[i]))[0] for i in used}
    now = {i: lch(screen(new[i]))[0] for i in used}
    if any(screen(new[a]) == screen(new[b]) and screen(old[a]) != screen(old[b]) for a in used for b in used):
        bad.add("two shades merged")
    if used and (any(now[i] > min(now.values()) for i in used if was[i] == min(was.values()))
                 or any(now[i] < max(now.values()) for i in used if was[i] == max(was.values()))):
        bad.add("darkest or lightest changed places")
    if any(is_line(old[a]) and was[b] - was[a] > 0.03 and now[a] > now[b] for a in used for b in used):
        bad.add("line lighter than a lighter shade")
    for i in range(1, len(old)):
        o, n = screen(old[i]), screen(new[i])
        if is_white(old[i]) and n != o:
            bad.add("white tinted")
        if i in used and paler(old[i], new[i]):
            bad.add("colour paler")
        if is_line(old[i]) or i not in used:
            continue
        if turns_violet(old[i], new[i]):
            bad.add("blue turned violet")
        if turns_lilac(old[i], new[i]):
            bad.add("grey turned lilac")
        _, C, h = lch(n)
        if is_warm_grey(old[i]) and C > 0.012 and 180 < h < 320:
            bad.add("warm grey turned blue")
        if hue_moved(old[i], new[i]):
            bad.add("hue moved")
    return bad


def makefile_patterns():
    text = (APP / "graphics_file_rules.mk").read_text()
    names = re.search(r"^RICH_PAL_NAMES := (.+)$", text, re.M)[1].split()
    sweets = re.search(r"^RICH_PAL_SWEETS := (.+)$", text, re.M)[1].split()
    return re.compile("graphics/pokemon/(?:(.+/)?(%s)\\.pal|alcremie/(%s)/\\3_\\w+\\.pal)" % ("|".join(names), "|".join(sweets)))


def check():
    paths = game_palettes()
    wired = makefile_patterns()
    failures, changed, same, left, reverted, stale, built = [], 0, [], [], [], [], 0
    for rel in paths:
        path = APP / rel
        if bool(BATTLE_PALETTE.fullmatch(rel)) != bool(wired.fullmatch(rel)):
            failures.append(f"{rel}: graphics_file_rules.mk and the script disagree about it")
        if not BATTLE_PALETTE.fullmatch(rel):
            continue
        old = read_pal(path)
        if is_richened(path):
            count, used = usage(path)
            new, back = richer(old, count, used)
            failures += [f"{rel}: {rail}" for rail in sorted(rails(old, new, used))]
            if gbapal(new) == gbapal(old):
                same.append(rel)
            else:
                changed += 1
            if back:
                reverted.append((rel, len(back)))
        else:
            new = old
            left.append(rel)
        out = APP / "build/assets" / (rel + ".gbapal")
        if out.exists():
            built += 1
            if out.read_bytes() != gbapal(new):
                stale.append(rel)
    print(f"{changed} palettes richer, {len(same)} the rule leaves as they are, {len(left)} not Pokemon (Egg, '?')")
    for rel in same:
        print(f"  unchanged: {rel}")
    print(f"put back to today's colour by the guard rails: {sum(n for _, n in reverted)} colours in {len(reverted)} palettes")
    if stale:
        failures += [f"{rel}: the built palette is not the script's (make)" for rel in stale]
    print(f"{built} built palettes compared")
    for line in failures[:40]:
        print("FAIL", line)
    print(f"guard rails: {len(failures)} failures")
    return 1 if failures or not changed else 0


if __name__ == "__main__":
    if sys.argv[1:] == ["--check"]:
        sys.exit(check())
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    if sys.argv[1] == "--build":
        build(Path(sys.argv[2]))
        sys.exit()
    convert(Path(os.path.abspath(sys.argv[1])), Path(sys.argv[2]))
