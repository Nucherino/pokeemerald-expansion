# Style rules for screens, from the base game

For the reviewer of a new screen, window, battle panel, card or icon. The standard is the base game (Emerald with the
expansion). Numbers are measured from the base's files in `app/graphics/`. "By eye" marks a judgement.
Paths below are under `app/graphics/`.

## Read this first: two looks

The hack has redrawn some screens in its own look (`docs/DESIGN.md`, "Look": white cards on a flat page, the type's
colour as accent). These rules are the base's and do not describe that look. A new element that stands on a redrawn
screen would fail rules 6 to 8. The owner decided which holds (Jan 2, 2027;
`docs/DESIGN.md`, "Look"): a new screen follows the base's look, and an addition to a redrawn screen matches that
screen.

## Left out as a standard

Redrawn by a script in `app/dev_scripts/`, so not used for any number below:

- `trainer_card/` (label and Badge slots), `pokedex/hgss/`, `dexnav/`, `pokenav/options/`, `pokenav/region_map/`
  colours and `pokedex/region_map*` colours, `party_menu/bg.png`, `summary_screen/tiles.png`.
- `text_window/1.png`, `message_box.png`, `signpost.png`.
- `battle_interface/`: `textbox.png`, `hpbar*.png`, `expbar.png`, `healthbox_singles_player.png`, `text.pal`,
  `textbox_0.pal`, `monotype_*`, `mega_tab.png`.
- `types/type_chips*.png`, `trainer_card/badge_slots.png`, and the lower case letters and wide M and W of the fonts.
- The Bag's `menu.png` was only given extra tiles from tile 64 on. The first 64 are the base's.

## The rules

1. **On the grid.** The screen is 240x160, 30 by 20 tiles of 8x8. Windows, panel edges and background art start and
   end on tiles. Text rows are 16 px apart, so text windows are mostly an even number of tiles high: of 520 window
   templates in the base's code, 204 are 2 tiles high and 129 are 4.
   `bag/menu.bin`, `shop/menu.bin`, `naming_screen/background.bin`

2. **Sixteen colours a bank, slot 0 clear.** Each tile uses one bank of 16. One background layer uses 1 to 3 banks and
   3 to 32 colours in all (17 layers rendered; 3 is the PC's faint page, 32 the Frontier Pass). An icon or a badge
   has one bank of its own. A half-clear or blended edge does not exist.
   `frontier_pass/bg.png`, `pokemon_storage/scrolling_bg.png`

3. **A window frame is nine tiles.** 24x24 px: four 8x8 corners, four edges that repeat every 8 px, one fill. The
   border is 3 to 8 px deep, mostly 7 or 8 (20 files: `2.png` to `20.png` and `std.png`). The fill is white or near
   white (248 or 255). In 16 of 20 a pale grey line lies between border and fill. Ornament sits in the corners; the
   edges stay a plain run or a small repeat. A frame uses 2 to 15 colours besides the clear one, mostly 7 to 10.
   `text_window/4.png`, `text_window/9.png`, `text_window/std.png`

4. **Two text colour pairs.** On a light ground: dark grey (98,98,98) with a pale grey shadow (213,213,205). On a
   dark ground or a header bar: white with a dark grey shadow. The shadow is 1 px, right of, below and diagonal to the
   letter. Red, green and blue text keeps the same shape, with its own light tint as shadow. Printed text has no
   outline.
   `text_window/text_pal1.pal`, `fonts/latin_normal.png`

5. **The game's fonts at the game's places.** Normal: capitals 9 rows, 16 px a line. Narrow and narrower: the same
   height, for long names. Small: capitals 7 rows, 12 px, for numbers, levels and corners. A message is 2 lines in a
   27x4 tile window at tile (2,15). A menu has the cursor at x 0, the words at x 8, 16 px a row. A description box is
   3 lines at most in 48 px. Nothing is lettered by hand where a font does the job.
   `fonts/latin_narrow.png`, `app/src/menu.c`, `app/src/item_menu.c`

6. **A panel is a flat card with a built edge.** A flat fill, white, cream or one pale tint. Around it a 1 to 2 px
   darker edge (dark grey or a dark shade of the screen's colour), then often a 1 px lighter or mid line inside.
   Corners are cut in a pixel staircase of 2 to 5 px. Depth comes from these two to four steps, never from a smooth
   gradient. By eye.
   `shop/menu.png`, `naming_screen/menu.png`, `frontier_pass/bg.png`

7. **The ground is quiet pattern, not a picture.** Behind the panels: thin stripes, a fine grid, or a faint repeating
   Ball, in two tones of one family. The two tones differ by 10 to 66 in brightness (of 255), mostly under 35 (9
   screens). The PC's page is almost invisible (10), Easy Chat's grid soft (14), the Pokédex's stripes strong (60).
   Text sits on a panel, not on the pattern. A few pages are flat (the shop).
   `naming_screen/background.bin`, `easy_chat/window.png`, `pokemon_storage/scrolling_bg.png`

8. **One ground colour per screen, picked for the screen.** There is no single scheme. Bag: blue with purple (boy),
   red (girl), green (Pyramid). Shop: purple. Pokédex: green (Hoenn), greyer green (National). Frontier Pass: blue.
   Naming and Easy Chat: pale cream. Panels stay white or cream. A header may add one or two more colours. Cursors,
   scroll arrows and selection boxes are red-orange (255,82,0) with a dark red-brown shade (131,32,0).
   `interface/arrow_cursor.png`, `interface/outline_cursor.png`, `bag/menu_female.pal`

9. **An item icon: 24x24, one dark outline all round.** The outline is near black, mostly (49,49,49), 1 px, on every
   side (598 of 619 files have a dark neutral as the main edge colour; this differs from the rule for people). Light
   from the upper left: 2 to 3 steps a colour and a few white glints (upper left lighter in 67%, darker in 10%). 2 to
   15 colours, median 10. The object is centred at (12,12), median size 20x19, often tilted. No ground, no cast
   shadow, no words.
   `items/icons/potion.png`, `items/icons/rare_candy.png`, `items/icons/fire_stone.png`

10. **A Pokémon icon: 32x32, two frames, the same kind of outline.** 32x64 file. Outline (65,65,65) in 1021 of 1027.
    3 to 13 colours, median 9. Median size 22x22; the largest fill the frame.
    `pokemon/treecko/icon.png`, `pokemon/wailord/icon.png`

11. **Labels are badges, not plain words.** A type: 32x16, drawn 32x14, one flat colour, a 1 px lighter top line, a
    1 px darker bottom line, clipped corners, white capitals 8 rows high with a grey shadow, six letters at most
    ("ELECTR"). All 26 files agree. A status is a smaller pill with three or four letters in its own
    colour. A header's key hint is a small A or B button picture before the word.
    `types/fire.png`, `interface/status_icons.png`, `fonts/keypad_icons.png`

12. **States and counts have fixed signs.** A count is "×12". Nothing there is "-", "--", "---" or "NONE". An empty
    slot is a sunken grey shape of the thing that goes there. Pages are a row of small dots, the current one white or
    bright. An HP bar has two tones per colour (green, then yellow, then red) after an orange "HP" label. A chosen
    thing changes its frame or colour and does not grow (by eye).
    `frontier_pass/bg.png`, `battle_interface/ball_display.png`, `bag/menu.bin`

## Battle panels

Health boxes are cream (255,255,222) with a dark olive edge (32,57,0), a tan inner band and clipped corners. A flat
dark teal shape (82,106,90) shows on one side below. Health boxes and the triggers beside them are the one place
with a cast shadow. Pop-ups and tabs are
two flat bands or one pale grey key with dark letters.
`battle_interface/healthbox_singles_opponent.png`, `battle_interface/ability_pop_up.png`,
`battle_interface/move_info_window_l.png`

## Common faults in new work

- A modern card: no edge line, large soft corners, a blurred or drop shadow, a gradient fill.
- More than 16 colours in a bank, from smoothing or a paint tool.
- A black ring or a two-tone outline on an item icon. Use the one dark grey of rule 9.
- An icon that touches its canvas for no reason, sits off centre, or stands on a floor shadow.
- A pattern so strong that it fights the text, or text laid straight on it.
- Text without its shadow, with the shadow on the wrong side, or off the 16 px rows.
- A second selection colour, or a cursor that is not the game's.
- A new shade for a type that already has its badge colour.
- Small lettering drawn by hand that cannot be read at 1x.
- A screen filled edge to edge with boxes, so nothing has room (by eye).

## Theme

All by eye.

- A screen is a thing a young Trainer holds or visits: a bag, a card, a letter, a diploma, a pocket device, a shop
  counter, a PC box.
- Bright and friendly. Pale grounds and clear colours. Dark screens are rare and belong to machines.
- Decoration comes from the world: the Poké Ball, waves, leaves, brick, wood, marble, a Pokémon drawn cute (mail,
  the diploma). PC wallpapers are places (forest, city, beach, cave, snow) made into a simple repeat.
- One picture has one subject: one Pokémon, one item, one bag. The rest is room for words.
- Words are short. Labels are capitals.
- Avoids: realism, photographs, heavy ornament behind text, grim or violent pictures, real-world brands, people in
  menus beyond small heads on a map or a card.

## What the reviewer should be given

Pictures:

- The candidate as the game would show it: 240x160 at 1x and at 3x, with the longest text that can appear.
- Beside it, one or two base screens of the same kind at the same zoom. The repository holds no screenshots of base
  screens, so render them from tiles, tilemap and palette: list or shop (`shop/menu.*`, `bag/menu.*`), entry
  (`naming_screen/`), card or pass (`frontier_pass/`), page of text (`diploma/`, `mail/*/`), choice
  (`starter_choose/`).
- A window: the candidate beside `text_window/` frames, each drawn as one 12x6 tile box, at 3x.
- An icon: at 1x and 6x on the panel colour it will sit on, between three base icons of the same kind.
- A battle panel: at 4x beside the health box or pop-up named above.

Numbers:

- Size, and whether it is a multiple of 8.
- Colours per bank, what slot 0 is, how many banks the screen uses.
- For an icon: drawn box and its centre, colour count, the outline's colour.
- For a screen: window places and sizes in tiles, lines of text, the brightness step of the background pattern.
- The text colour pairs and fonts used.

## Not measured

- No whole base screen as the game shows it. The emulator was not used, and the stored screenshots
  (`agents/runs/`, `agents/saved_runs/`) are of the hack. Rendered tile layers leave out sprites, windows and text,
  and colours the code sets at run time.
- The base's message box, signpost, battle text box, party screen, summary labels, Trainer Card and HP and EXP bars:
  redrawn here, and the history is shallow, so the originals could not be read.
- Whether a file is the base's by `git log --diff-filter=A`: the clone is shallow and shows every file as added in
  its oldest commit. Base or not was decided from the redraw scripts.
- Share of text against picture on a screen.
- Screen animation: cursor bounce, scrolling speed, palette blink, how a window opens.
- PC wallpapers were looked at but not counted: the simple render got some of their colours wrong.
- Minigames, contests, title and credits screens: not covered (one slot machine layer is in the count of rule 2).
- The expansion's own newer pieces (name box, gimmick triggers, move info tabs) were looked at only briefly.
