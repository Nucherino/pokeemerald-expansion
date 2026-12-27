#!/usr/bin/env python3
"""Monotype (UI-025): the START MEGA tab that stands on the Mega trigger in battle (src/monotype/mega_tab.c). It is made of
the L MOVE INFO tab: its frame, its white key box and its colour numbers, so both wear one palette.
Run from the repo root: uv run --with pillow app/dev_scripts/monotype_mega_tab_gfx.py"""
import os
from PIL import Image

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))  # paths are from app/

G = "graphics/battle_interface/"
# Colour numbers of the tab's palette: the key's white box, the grey of "L", a dark ink.
WHITE, GREY, INK = 7, 10, 11
# The letters of START and MEGA, five rows high.
TINY = {"S": [".##", "#..", ".#.", "..#", "##."], "T": ["###", ".#.", ".#.", ".#.", ".#."],
        "A": [".#.", "#.#", "###", "#.#", "#.#"], "R": ["##.", "#.#", "##.", "#.#", "#.#"],
        "M": ["#...#", "##.##", "#.#.#", "#...#", "#...#"], "E": ["###", "#..", "##.", "#..", "###"],
        "G": [".###", "#...", "#.##", "#..#", ".###"]}


def rect(image, box, colour, rounded=False):
    """Fill box = (left, top, right, bottom), right and bottom not included; rounded cuts the four corner pixels."""
    left, top, right, bottom = box
    for y in range(top, bottom):
        for x in range(left, right):
            if not (rounded and x in (left, right - 1) and y in (top, bottom - 1)):
                image.putpixel((x, y), colour)


def stamp(image, x, y, rows, colours):
    for j, line in enumerate(rows):
        for i, dot in enumerate(line):
            if dot in colours:
                image.putpixel((x + i, y + j), colours[dot])


def nine_slice(image, source, frame, box, corner=6):
    """Draw a copy of the window `frame` of `source` at `box`, its edges and middle stretched."""
    sl, st, sr, sb = frame
    left, top, right, bottom = box
    for y in range(top, bottom):
        sy = st + (y - top) if y - top < corner else sb - (bottom - y) if bottom - y <= corner else st + corner
        for x in range(left, right):
            sx = sl + (x - left) if x - left < corner else sr - (right - x) if right - x <= corner else sl + corner
            colour = source.getpixel((sx, sy))
            if colour != (0, 0, 0):  # outside the frame's round corners
                image.putpixel((x, y), colour)


def word(image, x, y, text, colour):
    """Capitals five rows high, as on the L MOVE INFO tab."""
    for letter in text:
        stamp(image, x, y, TINY[letter], {"#": colour})
        x += len(TINY[letter][0]) + 1


def main():
    source = Image.open(G + "move_info_window_l.png")
    tab = Image.new("P", (32, 32), 0)
    tab.putpalette(source.getpalette())
    nine_slice(tab, source, (0, 0, 31, 29), (0, 0, 28, 23))
    rect(tab, (2, 3, 26, 11), WHITE, rounded=True)
    rect(tab, (3, 10, 25, 11), GREY)
    rect(tab, (25, 4, 26, 10), GREY)
    word(tab, 4, 4, "START", GREY)
    word(tab, 5, 13, "MEGA", INK)
    tab.save(G + "mega_tab.png", bits=4)


if __name__ == "__main__":
    main()
