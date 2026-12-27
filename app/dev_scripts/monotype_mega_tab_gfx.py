#!/usr/bin/env python3
"""Monotype (UI-025): the START MEGA tab that stands on the Mega trigger in battle (src/monotype/mega_tab.c). It is made of
the L MOVE INFO tab: its frame, its white key box and its colour numbers, so both wear one palette.
Run from the repo root: uv run --with pillow app/dev_scripts/monotype_mega_tab_gfx.py"""
import os
from PIL import Image
from monotype_ui_options import TINY, nine_slice, rect, stamp  # the option the owner picked was drawn with these

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))  # paths are from app/

G = "graphics/battle_interface/"
# Colour numbers of the tab's palette: the key's white box, the grey of "L", a dark ink.
WHITE, GREY, INK = 7, 10, 11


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
