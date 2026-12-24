#!/usr/bin/env python3
"""Monotype: a more modern text font at the same size. The small letters grow one pixel taller (a bigger
x-height, as in the later games' fonts); every width stays, so no text moves. Capital I loses its wide serifs, and the four-pixel
capital X is the same on both sides (the narrow font's read like an N in "X Attack": user, Dec 24). Reads the original fonts from git
at BASE, so it can be rerun. Run from the repo root: uv run --with pillow app/dev_scripts/monotype_font.py [PREVIEW.png]"""
import os; os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))  # paths are from app/
import io, subprocess, sys
from PIL import Image

BASE = "528c55fdcf"
FONTS = ["normal", "short", "narrow", "small", "narrower", "short_narrow", "short_narrower", "small_narrow", "small_narrower"]
INK, SHADOW, PAPER = 1, 2, 3
LOWER = range(0xD5, 0xEF)  # a-z
WIDE = {0xC7: "M", 0xD1: "W", 0xE1: "m", 0xEB: "w"}
# Five pixels wide instead of four (user, Dec 24: "w" read as "u" and "M" as "H"); src/fonts.c gives them the sixth pixel. The
# "narrower" fonts keep Emerald's letters: the longest names are a pixel from the edge there (test/text.c).
WIDE_FONTS = ("narrow", "small", "short_narrow", "small_narrow")

def wide(letter, n):
    """The letter's ink over n rows, as rows of x positions."""
    if letter == "M": return [{0, 4} | ({1, 3} if y == 1 else {2} if y in (2, 3) else set()) for y in range(n)]
    if letter == "m": return [{0, 1, 3} if y == 0 else {0, 2, 4} for y in range(n)]
    return [{1, 3} if y == n - 1 else {0, 4} | ({2} if y >= n // 2 else set()) for y in range(n)]

def rows_of(px, code):
    return [[px[code % 16 * 16 + x, code // 16 * 16 + y] for x in range(16)] for y in range(16)]

def ink_rows(cell):
    return [y for y in range(16) if INK in cell[y]]

def taller(cell, top, bottom):
    """The x-height part moves up a row; a row of plain stems is doubled to fill the gap."""
    ink = [[v == INK for v in row] for row in cell]
    if any(ink[top - 2]) and not any(ink[top - 1]):  # the dot of a small i or j would touch its stem
        return cell
    pairs = [y for y in range(top, bottom) if ink[y] == ink[y + 1] and any(ink[y])]
    double = pairs[-1] if pairs else top + 1
    new = [row[:] for row in ink]
    new[top - 1] = [a or b for a, b in zip(ink[top - 1], ink[top])]  # an ascender's stem stays
    for y in range(top, double): new[y] = ink[y + 1]
    new[double] = ink[double]
    out = [row[:] for row in cell]
    for y in range(16):
        for x in range(16):
            if out[y][x] in (INK, SHADOW): out[y][x] = PAPER
    for y in range(16):
        for x in range(16):
            if new[y][x]:
                out[y][x] = INK
            elif out[y][x] == PAPER and ((x and new[y][x - 1]) or (y and new[y - 1][x]) or (x and y and new[y - 1][x - 1])):
                out[y][x] = SHADOW
    return out

def main():
    sheet = Image.new("RGB", (26 * 8 * 2, len(FONTS) * 32 * 2), "white")
    for n, font in enumerate(FONTS):
        path = f"graphics/fonts/latin_{font}.png"
        im = Image.open(io.BytesIO(subprocess.run(["git", "show", f"{BASE}:{path}"], capture_output=True, check=True).stdout))
        px = im.load()
        x_rows = ink_rows(rows_of(px, 0xEC))  # x
        top, bottom = x_rows[0], x_rows[-1]
        assert ink_rows(rows_of(px, 0xBB))[0] < top - 1, font  # room under the capitals' top
        for code in LOWER:
            # f and t keep Emerald's shape: raised with the rest, their crossbars sat right under the top (user, Dec 18).
            old = rows_of(px, code); new = old if code in (0xDA, 0xE8) else taller(old, top, bottom)
            for y in range(16):
                for x in range(16): px[code % 16 * 16 + x, code // 16 * 16 + y] = new[y][x]
            for k, cell in enumerate((old, new)):
                for y in range(16):
                    for x in range(8):
                        if cell[y][x] == INK:
                            for dx in range(2):
                                for dy in range(2): sheet.putpixel((((code - 0xD5) * 8 + x) * 2 + dx, (n * 32 + k * 16 + y) * 2 + dy), (40, 48, 64))
        # Capital I: serifs three pixels wide instead of five (the other capitals and the digits are plain already).
        cell = rows_of(px, 0xC3); rows = ink_rows(cell)
        for y in (rows[0], rows[-1]):
            xs = [x for x in range(16) if cell[y][x] == INK]
            if len(xs) >= 5:
                for x in (xs[0], xs[-1]): cell[y][x] = PAPER
        ink = [[v == INK for v in row] for row in cell]
        for y in range(16):
            for x in range(16):
                if cell[y][x] == SHADOW: cell[y][x] = PAPER
        for y in range(16):
            for x in range(16):
                if cell[y][x] == PAPER and ((x and ink[y][x - 1]) or (y and ink[y - 1][x]) or (x and y and ink[y - 1][x - 1])): cell[y][x] = SHADOW
                px[0xC3 % 16 * 16 + x, 0xC3 // 16 * 16 + y] = cell[y][x]
        for code, letter in WIDE.items() if font in WIDE_FONTS else ():
            cell = rows_of(px, code); rows = ink_rows(cell)
            if any(cell[y][4] == INK for y in rows): continue
            paper = cell[0][0]; ink = wide(letter, len(rows))
            on = lambda x, y: y in rows and x in ink[y - rows[0]]
            for y in range(16):
                for x in range(6):
                    cell[y][x] = INK if on(x, y) else SHADOW if on(x - 1, y) or on(x, y - 1) or on(x - 1, y - 1) else PAPER
                for x in range(6): px[code % 16 * 16 + x, code // 16 * 16 + y] = cell[y][x]
        # The small fonts' 4, closed at the top, read as a 9 (test players, Dec 24): open, as in the short fonts.
        if font.startswith("small"):
            cell = rows_of(px, 0xA5); y = ink_rows(cell)[0]; assert [v == INK for v in cell[y][:3]] == [False, True, True], font
            for x, v in enumerate((INK, SHADOW, INK)): px[0xA5 % 16 * 16 + x, 0xA5 // 16 * 16 + y] = v
            below = px[0xA5 % 16 * 16 + 1, 0xA5 // 16 * 16 + y + 1]; assert below in (SHADOW, PAPER), font
        # Capital X where it is four pixels wide: two stems that meet in the middle, not one that crosses over.
        cell = rows_of(px, 0xD2); rows = ink_rows(cell)
        xs = sorted({x for y in rows for x in range(16) if cell[y][x] == INK})
        if len(xs) == 4:
            third = len(rows) // 3
            for y in range(16):
                for x in range(16):
                    if cell[y][x] in (INK, SHADOW): cell[y][x] = PAPER
            ink = [[y in rows and x in (xs[1:3] if third <= rows.index(y) < len(rows) - third else (xs[0], xs[3])) for x in range(16)] for y in range(16)]
            for y in range(16):
                for x in range(16):
                    if ink[y][x]: cell[y][x] = INK
                    elif cell[y][x] == PAPER and ((x and ink[y][x - 1]) or (y and ink[y - 1][x]) or (x and y and ink[y - 1][x - 1])): cell[y][x] = SHADOW
                    px[0xD2 % 16 * 16 + x, 0xD2 // 16 * 16 + y] = cell[y][x]
        if font == "small_narrow":  # the battle HP numbers: "/" as tall as the digits, off the bar above (user, Dec 18)
            cell = rows_of(px, 0xBA); top_row = ink_rows(cell)[0]
            assert top_row < ink_rows(rows_of(px, 0xA2))[0], "the slash is no taller than the digits"
            cell[top_row] = [PAPER if v == INK else v for v in cell[top_row]]
            ink = [[v == INK for v in row] for row in cell]
            for y in range(16):
                for x in range(16):
                    if cell[y][x] == SHADOW: cell[y][x] = PAPER
                    if cell[y][x] == PAPER and ((x and ink[y][x - 1]) or (y and ink[y - 1][x]) or (x and y and ink[y - 1][x - 1])): cell[y][x] = SHADOW
                    px[0xBA % 16 * 16 + x, 0xBA // 16 * 16 + y] = cell[y][x]
        im.save(path, bits=8)
    if len(sys.argv) > 1: sheet.save(sys.argv[1])

main()
