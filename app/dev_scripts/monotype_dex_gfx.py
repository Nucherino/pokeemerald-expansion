#!/usr/bin/env python3
"""Monotype: the POKéDEX's flat card look. Rebuilds the HGSS Pokédex tilesets and tilemaps from the originals
(read from git at BASE, so this can be rerun): the graph paper becomes one flat colour, black outlines become
grey, the reds become the accent slots 6-11 that src/pokedex_plus_hgss.c recolours with the player's type.
Run from the repo root: uv run --with pillow app/dev_scripts/monotype_dex_gfx.py [PREVIEW.png]"""
import os; os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))  # paths are from app/
import io, struct, subprocess, sys
from PIL import Image

BASE = "528c55fdcf"
G = "graphics/pokedex/hgss/"
# Row 0 of the palette. 1/2/3/15 are also the text colours (white, shadow of white text, shadow, dark text).
PAL = [(193, 33, 177), (255, 255, 255), (238, 240, 245), (208, 213, 224), (178, 184, 198), (140, 148, 168),
       (250, 180, 150), (240, 128, 48), (200, 100, 32), (160, 78, 24), (252, 226, 208), (200, 100, 32),
       (96, 192, 96), (72, 120, 216), (40, 48, 64), (40, 48, 64)]
GROUPS = {  # tileset: its tilemaps
    "tileset_menu_list.png": ["tilemap_list_screen.bin", "tilemap_list_screen_underlay.bin", "tilemap_start_menu.bin", "tilemap_start_menu_search_results.bin"],
    "tileset_menu1.png": ["tilemap_info_screen.bin", "tilemap_stats_screen.bin", "SelectBar.bin", "SelectBar_clear.bin"],
    "tileset_menu2.png": ["tilemap_evo_screen.bin", "tilemap_evo_screen_PE.bin", "tilemap_forms_screen.bin"],
    "tileset_menu3.png": ["tilemap_cry_screen.bin", "tilemap_size_screen.bin"],
}

def original(path):
    return subprocess.run(["git", "show", f"{BASE}:{G}{path}"], capture_output=True, check=True).stdout

def tiles_of(name):
    im = Image.open(io.BytesIO(original(name))); px = im.load()
    return [[[px[tx * 8 + x, ty * 8 + y] & 15 for x in range(8)] for y in range(8)] for ty in range(im.height // 8) for tx in range(im.width // 8)]

def render(tilemap, tiles):
    data = original(tilemap); entries = struct.unpack(f"<{len(data) // 2}H", data)
    rows = len(entries) // 32; grid = [[0] * 256 for _ in range(rows * 8)]
    for i, e in enumerate(entries):
        tile = tiles[e & 1023] if (e & 1023) < len(tiles) else tiles[0]
        for y in range(8):
            for x in range(8):
                grid[(i // 32) * 8 + y][(i % 32) * 8 + x] = tile[7 - y if e & 0x800 else y][7 - x if e & 0x400 else x]
    return grid

def flatten(grid, name):
    """Graph paper (white with grey lines) to the flat page colour 2; black outlines to grey 5."""
    h = len(grid); seen = [[False] * 256 for _ in range(h)]
    if "underlay" in name:  # under the list and the picture: white, the cursor's row a pale accent
        return [[10 if x < 112 and v in (3, 4, 5) else 1 for x, v in enumerate(row)] for row in grid]
    for y0 in range(h):
        for x0 in range(256):
            if seen[y0][x0] or grid[y0][x0] not in (1, 3, 4):
                continue
            stack, part = [(x0, y0)], []; seen[y0][x0] = True
            while stack:
                x, y = stack.pop(); part.append((x, y))
                for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                    if 0 <= nx < 256 and 0 <= ny < h and not seen[ny][nx] and grid[ny][nx] in (1, 3, 4):
                        seen[ny][nx] = True; stack.append((nx, ny))
            # a grid line (three grey pixels in a row, across or down) runs through it: page, not a card
            ruled = any(grid[y][x] == 4 and ((x + 2 < 256 and grid[y][x + 1] == 4 == grid[y][x + 2]) or (y + 2 < h and grid[y + 1][x] == 4 == grid[y + 2][x])) for x, y in part)
            if ruled:
                for x, y in part: grid[y][x] = 2
    for row in grid:
        for x, v in enumerate(row):
            if v in (14, 15): row[x] = 5
    changed = True
    while changed:  # stubs of grid lines left against a card's edge
        changed = False
        for y in range(h):
            for x in range(256):
                if grid[y][x] == 4 and any(0 <= nx < 256 and 0 <= ny < h and grid[ny][nx] == 2 for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1))):
                    grid[y][x] = 2; changed = True
    return grid

def stamp(grid, text, x, y, color, font="graphics/fonts/latin_small.png"):
    """Text in the game's own font (capitals and digits), ink only; returns the x after it."""
    im = Image.open(font); px = im.load()
    for ch in text:
        if ch == " ": x += 3; continue
        code = 0xBB + ord(ch) - 65 if ch.isalpha() else 0xA1 + int(ch)
        cx, cy = code % 16 * 16, code // 16 * 16
        ink = [(i, j) for j in range(16) for i in range(16) if px[cx + i, cy + j] == 1]
        for i, j in ink: grid[y + j - min(j for _, j in ink)][x + i] = color
        x += max(i for i, _ in ink) + 2
    return x

def card(grid, x0, y0, x1, y1, fill=1, edge=5):
    """A filled box with a one-pixel outline and cut corners (x1 and y1 are the last pixels inside)."""
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            corner = (x in (x0, x1)) + (y in (y0, y1))
            if corner == 2: continue
            near = (x in (x0 + 1, x1 - 1) and y in (y0, y1)) or (y in (y0 + 1, y1 - 1) and x in (x0, x1))
            grid[y][x] = edge if corner or (x in (x0 + 1, x1 - 1) and y in (y0 + 1, y1 - 1)) and not near else fill
    return grid

def list_page(dexnav=True):
    """Design A's list: a header bar, the list's card (the cursor's row marked), the detail card, the button hints
    (without R DEXNAV where R does nothing: no wild Pokémon on the map, search results).
    The game prints the header's text, the rows and the card's text over it (src/pokedex_plus_hgss.c)."""
    grid = [[2] * 256 for _ in range(160)]
    for y in range(16):
        for x in range(256): grid[y][x] = 8 if y == 15 else 7
    for y in range(148, 160):
        for x in range(256): grid[y][x] = 8 if y == 148 else 7
    card(grid, 8, 20, 113, 143); card(grid, 122, 20, 235, 143)
    card(grid, 10, 72, 111, 87, fill=10, edge=6)
    for y in range(24, 140): grid[y][117] = grid[y][118] = 3  # the scroll bar's track
    x = 6
    for key, label in (("A", "INFO"), ("R", "DEXNAV"), ("SELECT", "SEARCH"), ("START", "MENU")):
        if key == "R" and not dexnav: continue
        end = stamp([row[:] for row in grid], key, x + 2, 150, 1)  # measure
        card(grid, x, 150, end, 158, fill=1, edge=1)
        stamp(grid, key, x + 2, 151, 9)
        x = stamp(grid, label, end + 4, 151, 1) + 7
    assert x < 244, x
    return grid

def tidy(grid, name):
    """SIZE: one card for the two shapes and one for the line under them, on the page (it was a box on a card, over a
    grey slab). CRY: the page around the card without the graph paper's stubs."""
    if "size" in name:
        for y in range(16, 160): grid[y] = [2] * 256
        card(grid, 24, 20, 215, 100); card(grid, 8, 112, 231, 143)
    elif "cry" in name:
        for y in range(16, 96):
            for x in range(256):
                if not (6 <= x <= 233 and 18 <= y <= 93): grid[y][x] = 2
    return grid

def retile(screens):
    tiles, index, maps = [tuple([0] * 64)], {tuple([0] * 64): 0}, {}
    for name, grid in screens.items():
        out = []
        for ty in range(len(grid) // 8):
            for tx in range(32):
                tile = [grid[ty * 8 + y][tx * 8 + x] for y in range(8) for x in range(8)]
                found = None
                for flip in range(4):  # 1: mirrored left-right, 2: upside down
                    key = tuple(tile[(7 - y if flip & 2 else y) * 8 + (7 - x if flip & 1 else x)] for y in range(8) for x in range(8))
                    if key in index: found = index[key] | flip << 10; break
                if found is None:
                    index[tuple(tile)] = found = len(tiles); tiles.append(tuple(tile))
                out.append(found)
        maps[name] = struct.pack(f"<{len(out)}H", *out)
    return tiles, maps

def dexnav():
    """The DexNav in the same look: the striped blue becomes the flat page (slots 4 and 5), black outlines grey
    (slot 7), the top bar and the red headers the type's colour (slots 15, 2 and 9, set in src/dexnav.c)."""
    global G
    hgss, G = G, "graphics/dexnav/"
    grid = render("gui_tilemap.bin", tiles_of("gui_tiles.png"))
    for y, row in enumerate(grid):
        for x, v in enumerate(row):
            if v == 3: row[x] = 15 if y < 16 else 7
    tiles, maps = retile({"gui_tilemap.bin": grid})
    lines = original("gui.pal").decode().split("\n")
    eol = "\r" if lines[0].endswith("\r") else ""
    pal = [tuple(map(int, l.split())) for l in lines[3:19]]
    pal[4] = pal[5] = PAL[2]; pal[7] = PAL[5]; pal[2], pal[9], pal[15] = PAL[7], PAL[8], PAL[9]
    lines[3:19] = [f"{r} {g} {b}{eol}" for r, g, b in pal]
    open(G + "gui.pal", "w", newline="").write("\n".join(lines))
    im = Image.new("P", (128, -(-len(tiles) // 16) * 8)); im.putpalette([c for rgb in pal for c in rgb])
    for i, tile in enumerate(tiles):
        for k, v in enumerate(tile): im.putpixel((i % 16 * 8 + k % 8, i // 16 * 8 + k // 8), v)
    im.save(G + "gui_tiles.png", bits=4); open(G + "gui_tilemap.bin", "wb").write(maps["gui_tilemap.bin"])
    print("dexnav", len(tiles), "tiles")
    G = hgss

def region_map():
    """The Hoenn map (Town Map, Fly, PokéNav, the Pokédex's area page) in flat colours: one sea, one land, sand
    routes, two blues for water routes. Only the palette changes: the drawing and its tiles stay."""
    # Hoenn's map and the area page's copy of it, then the same pairs for Kanto and the Sevii Islands (colours match).
    for path in ["graphics/pokenav/region_map/map.pal", "graphics/pokedex/region_map.pal"] + [f"graphics/{folder}{name}.pal"
            for name in ("kanto", "sevii_123", "sevii_45", "sevii_67") for folder in ("pokenav/region_map/map_", "pokedex/region_map_")]:
        region_map_palette(path.replace("pokedex/region_map_sevii_", "pokedex/region_map_sevii"))

    # The Fly and Town Map frame: its striped light blue becomes the flat sea, its dark bar slate, its light bar the page.
    path = "graphics/pokenav/region_map/frame.png"
    im = Image.open(io.BytesIO(subprocess.run(["git", "show", f"{BASE}:{path}"], capture_output=True, check=True).stdout))
    pal = im.getpalette()
    for slot, rgb in ((1, (176, 216, 244)), (2, (176, 216, 244)), (3, (72, 84, 108)), (4, PAL[2])): pal[slot * 3:slot * 3 + 3] = rgb
    im.putpalette(pal); im.save(path, bits=4)

def region_map_palette(path):
    raw = subprocess.run(["git", "show", f"{BASE}:{path}"], capture_output=True, check=True).stdout.decode()
    lines = raw.split("\n"); eol = "\r" if lines[0].endswith("\r") else ""
    sea, water, deep, edge, land, coast, sand, road = (176, 216, 244), (120, 180, 236), (84, 144, 220), (56, 104, 188), (150, 208, 128), (104, 168, 100), (250, 236, 180), (232, 204, 128)
    flat = {(156, 213, 255): sea, (164, 180, 255): sea, (123, 180, 213): water, (74, 156, 230): water, (41, 131, 230): water,
            (65, 106, 205): deep, (0, 115, 172): deep, (32, 74, 197): deep, (57, 131, 197): deep, (0, 57, 139): edge, (24, 65, 197): edge,
            (213, 255, 123): land, (172, 238, 49): land, (98, 213, 0): land, (57, 172, 8): land, (0, 115, 0): coast,
            (238, 230, 172): sand, (238, 230, 115): sand, (238, 189, 57): sand, (246, 213, 82): sand, (255, 172, 16): sand, (230, 164, 0): road}
    for i in range(3, len(lines)):  # by colour: the two palettes keep the same colours in different slots
        rgb = tuple(map(int, lines[i].split()))
        if rgb in flat: lines[i] = "%d %d %d" % flat[rgb] + eol
    open(path, "w", newline="").write("\n".join(lines))

def search_menu():
    """The search screen, by palette alone: no graph paper (the grid lines take the paper's white), slate bars
    and grey outlines; the chosen button, label and box take the type's colour at run time
    (MonotypeDexSearchLoadColors). Row 0 is the chosen item, row 1 the others, row 3 the dimmed ones."""
    slate, grey, white, dim = (72, 84, 108), PAL[5], (255, 255, 255), (226, 230, 238)
    rows = {0: {2: white, 3: white, 4: white, 6: slate, 8: PAL[7], 9: PAL[9], 10: PAL[7], 11: PAL[9], 14: PAL[7]},
            1: {2: white, 3: white, 4: white, 6: slate, 8: PAL[9], 9: (96, 46, 14), 10: grey, 11: (98, 104, 124), 14: grey},
            3: {2: dim, 3: dim, 4: dim, 6: slate, 8: (150, 156, 170), 9: (120, 126, 140), 10: PAL[4], 11: (150, 156, 170), 14: PAL[4]}}
    rows[2] = rows[1]
    for name in ("palette_search_menu.pal", "palette_search_menu_dark.pal"):
        raw = original(name).decode(); lines = raw.split("\n"); eol = "\r" if lines[0].endswith("\r") else ""
        for row, slots in rows.items():
            for slot, rgb in slots.items():
                if 3 + row * 16 + slot < len(lines) and lines[3 + row * 16 + slot].strip(): lines[3 + row * 16 + slot] = "%d %d %d" % rgb + eol
        open(G + name, "w", newline="").write("\n".join(lines))

def main():
    search_menu()
    dexnav()
    region_map()
    flat = [c for rgb in PAL for c in rgb]; previews = []
    for tileset, tilemaps in GROUPS.items():
        old = tiles_of(tileset)
        screens = {name: tidy(flatten(render(name, old), name), name) for name in tilemaps}
        if "tilemap_list_screen.bin" in screens:  # everything is in the underlay; the frame's layer holds only text windows
            screens["tilemap_list_screen.bin"] = [[0] * 256 for _ in range(160)]
            screens["tilemap_list_screen_underlay.bin"] = list_page()
            screens["tilemap_list_screen_underlay_no_dexnav.bin"] = list_page(dexnav=False)  # last: the other maps keep their tiles
        tiles, maps = retile(screens)
        assert len(tiles) <= 512, (tileset, len(tiles))
        im = Image.new("P", (128, -(-len(tiles) // 16) * 8)); im.putpalette(flat)
        for i, tile in enumerate(tiles):
            for k, v in enumerate(tile): im.putpixel((i % 16 * 8 + k % 8, i // 16 * 8 + k // 8), v)
        for name in (tileset, tileset.replace(".png", "_DECA.png")):
            if name != "tileset_menu1_DECA.png" and (name == tileset or "list" in name): im.save(G + name, bits=4)
        for name, data in maps.items(): open(G + name, "wb").write(data)
        print(tileset, len(old), "->", len(tiles), "tiles")
        previews += [(name, grid) for name, grid in screens.items() if len(grid) > 24]
    for name in ("palette_default", "palette_national", "palette_search_results"):
        for suffix in ("", "_dark"):
            lines = original(f"{name}{suffix}.pal").decode().split("\r\n" if b"\r\n" in original(f"{name}{suffix}.pal") else "\n")
            lines[3:19] = [f"{r} {g} {b}" for r, g, b in PAL]
            open(f"{G}{name}{suffix}.pal", "w", newline="").write(("\r\n" if b"\r\n" in original(f"{name}{suffix}.pal") else "\n").join(lines))
    if len(sys.argv) > 1:
        sheet = Image.new("RGB", (512, 170 * -(-len(previews) // 2)), "white")
        for i, (name, grid) in enumerate(previews):
            for y in range(min(len(grid), 168)):
                for x in range(256): sheet.putpixel((i % 2 * 256 + x, i // 2 * 170 + y), PAL[grid[y][x]])
        sheet.save(sys.argv[1])

main()
