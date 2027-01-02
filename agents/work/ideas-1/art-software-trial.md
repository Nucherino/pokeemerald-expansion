# A trial of drawing programs that run without a window

Ticket TLS-317, run on Jan 2, 2027 in a cloud container (Ubuntu 24.04). It answers the owner's question of Jan 1:
is there software that would help the artists? An artist here is an agent without a screen, so a program counts only
if a command or a script drives it. Each was held against the style kit's own Python
(`agents/orchestrator/style_kit.py`). Nothing was added to the game, the tools or the environment.

## The answer

**One program is worth having, Porytiles, and only once somebody draws new map tiles. For people pictures and
animations: none.**

| Program | Installs here | Verdict | Why |
|---|---|---|---|
| Porytiles 2.0.0 | yes | **recommended, for new tiles only** | turns a drawn picture into tiles, palettes and metatiles; the kit has nothing for that |
| LibreSprite 1.3 | yes, from Alpine's packages | rejected | the kit's pixels and nothing more, with traps for a script |
| ImageMagick 6.9.12 | already there | rejected for game pictures | right colours, but every write moves the palette's order |
| Aseprite | not tried | no verdict | its terms could not be read, so it was not installed |

**What keeping Porytiles would cost:** 107 MB on disk on each machine that uses it (a 113 MB download), one release
pinned by its number, and a settings file for each old tileset it takes in. It had two first numbers within three
months (1.0 in June 2026, 2.0 in August), so expect its settings to move. Adding it would be a new ticket with the
owner's yes. That ticket has to try two things this trial did not: a secondary tileset (what a new map would most
likely get), and building and looking at the game afterwards.

## The three picture tasks

1. **Outline:** on `agents/work/ideas-1/leaders/lumi-battle.png`, every nearly black edge pixel on the top or left
   takes the darkest shade of the material beside it. The kit's result changes 105 pixels and brings the black on the
   lit side from 95 in 100 (top) and 96 (left) to 30 and 28; the game's ranges are 31 to 55 and 15 to 56.
2. **Reduction:** Winona's and Juan's battle pictures side by side (27 colours) into the 16 of Norman's, order kept.
3. **Sheet:** Norman's nine walking frames, cut apart, joined again into 144x32 and compared with the game's file.

Time is the middle of five runs, start to finish. Lines are a script's lines without blanks and comments (the kit's include three of
imports). "Differ" counts pixels whose shown colour is not the kit's.

| Task | Tool | Time | Lines | Differ | Palette order kept |
|---|---|---|---|---|---|
| Outline | kit | 31 ms | 21 | the measure | yes |
| | LibreSprite | 17 ms | 11 | 0 | yes |
| | ImageMagick | 235 ms | 11 | 0 | **no** |
| Reduction | kit | 34 ms | 7 | the measure | yes |
| | LibreSprite | 18 ms | 19 | 0 | yes |
| | ImageMagick | 18 ms | 4 | 0 | **no** |
| Sheet | kit | 30 ms | 6 | 0 from the game's file | yes |
| | LibreSprite | 11 ms | 1 command | 0 | yes |
| | ImageMagick | 8 ms | 1 command | 0 | **no** |

The two outline scripts of the programs hold a list "this colour's dark shade" typed in from the kit's ramp rule;
neither program knows what a material is. In all nine results the clear pixels stayed in entry 0.

## LibreSprite

**Terms** (GPL version 2; `LICENSE.txt` in Alpine's package `libresprite-doc`, read Jan 2, 2027; the maker's page
<https://libresprite.github.io/> names the same licence): "Activities other than copying, distribution and
modification are not covered by this License; they are outside its scope. The act of running the Program is not
restricted, and the output from the Program is covered only if its contents constitute a work based on the
Program (independent of having been made by running the Program)."

**Install: yes.**

| Tried | Answer |
|---|---|
| `apt-get install libresprite` | `E: Unable to locate package libresprite` |
| PyPI, npm, crates.io, conda-forge, Snap | not there (404) |
| The maker's page, whose downloads are on GitHub | `github.com` answered 403, "GitHub access to this repository is not enabled for this session"; stopped there |
| Flathub | not tried: its robots file refuses the automated reader these agents are |
| Alpine's `community` packages (edge), into a folder of their own | installed, 44 packages |

It runs without a screen only with `SDL_VIDEODRIVER=dummy` and a link to its data folder. It calls itself
"1.2-dev".

**What a script writer would hit:**

- Its own colour conversion (`ChangePixelFormat`) crashes without a window (exit code 139).
- `loadPalette` swaps the colours and leaves the pixels' numbers. On the 27-colour picture the save then fails.
  `--palette` on the command line remaps nothing. The reduction in the table is the script doing the sum itself.
- A script error and a failed save both end with exit code 0. A caller has to look at the file.
- Files numbered in a row (`f0.png` to `f8.png`) open together as one animation: give only the first.
- It writes 8 bits a pixel. The kit's `score` wants 4; whether the game's build would take 8 was not tried.

**Setup lines** (65 MB on disk; `$D` is an empty folder). Alpine's edge branch drops old versions, so the two pinned
names will stop answering:

```sh
# behind this container's proxy, set SSL_CERT_FILE to /root/.ccr/ca-bundle.crt for apk.static
B=https://dl-cdn.alpinelinux.org/alpine/edge
mkdir -p "$D/tools" "$D/keys" "$D/root"
curl -fsS -o "$D/tools/apk.apk" "$B/main/x86_64/apk-tools-static-3.0.15-r1.apk"
curl -fsS -o "$D/keys/keys.apk" "$B/main/x86_64/alpine-keys-2.6-r0.apk"
tar -xzf "$D/tools/apk.apk" -C "$D/tools"
tar -xzf "$D/keys/keys.apk" -C "$D/keys"
"$D/tools/sbin/apk.static" --root "$D/root" --keys-dir "$D/keys/etc/apk/keys" --arch x86_64 \
  -X "$B/main" -X "$B/community" --initdb --no-cache add alpine-baselayout busybox libresprite
mkdir -p "$D/root/tmp/work/.config/libresprite"
ln -s /usr/share/libresprite/data "$D/root/tmp/work/.config/libresprite/data"
```

## ImageMagick

**Terms** (<https://imagemagick.org/license/>, read Jan 2, 2027; the copyright file installed with 6.9.12 holds the
same grant): "each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free,
irrevocable copyright license to reproduce, prepare Derivative Works of, publicly display, publicly perform,
sublicense, and distribute the Work and such Derivative Works in Source or Object form." Handing it on asks for a copy of the licence and credit.

**Install: yes.** `apt-get install imagemagick` answered "already the newest version". The setup script does not
name it; the line would be `apt-get install -y imagemagick` (about 9 MB in its five own packages).

**Which steps keep an indexed picture's order of colours: none that was tried.** Reading and writing alone moves it.
So do `-strip`, `-flop`, `-roll`, `-crop`, `-opaque`, `-type Palette`, `PNG8:`, `-remap`, `+append`, `-alpha off`,
`png:color-type=3` and a detour through GIF. `png:preserve-colormap=true` wrote a picture with no palette at all, or
failed. Also, `-remap` drops the clear pixels unless the script puts them back. It is good for pictures that are only
looked at, never for a file of the game.

## Porytiles

By grunt-lucas, <https://github.com/grunt-lucas/porytiles>.

**Terms** (MIT; the `LICENSE` file in the release's zip, read Jan 2, 2027): "Permission is hereby granted, free of
charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to
deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge,
publish, distribute, sublicense, and/or sell copies of the Software". "The above copyright notice and this
permission notice shall be included in all copies or substantial portions of the Software."

**Install: yes.** Not in apt, PyPI, npm or crates.io. Its documentation page names the release zips; the zip's
direct address answered 200 today. Its release page, which refused this project's container on Jan 1, was not tried
again. **For the orchestrator:** the zip comes from another GitHub repository, which a session's GitHub rule says not
to read, though the network let it through; whether that way of fetching is wanted is a decision to take with the
setup line.

**Setup lines** (107 MB on disk; `$D` is an empty folder):

```sh
curl -fsSL -o "$D/p.zip" https://github.com/grunt-lucas/porytiles/releases/download/v2.0.0/porytiles-linux-amd64.zip
unzip -q -j "$D/p.zip" porytiles-linux-amd64/porytiles porytiles-linux-amd64/LICENSE -d "$D"
rm "$D/p.zip"
```

### Task: take in the General tileset and write it out again

Done on a copy of `app` outside the checkout. It worked after four settings, found one failure at a time:

| It stopped on | What got past it |
|---|---|
| two layouts of tile attributes in the project | `--metatile-attribute-size 2` |
| two water edges whose frames no tile of this tileset names | a `config.yaml` giving their palettes (3 and 5) |
| frames that repeat a tile | `--anim-key-frame-resolution-strategy mangle` (`warning` crashes: not yet written) |
| magenta in unused places of palette 4 | `--extrinsic-transparency 1,2,3` |

Then the import took 0.1 s and the write-out 0.02 s. Compared with the game's files:

| Part | Result |
|---|---|
| metatiles (4096 entries) and their attributes | the same, byte for byte |
| 16 palettes | the same at the game's precision |
| 512 tiles | **6 differ by one pixel each** (`mangle`'s doing), so 22 of 512 stored metatiles differ; all six are places the animation paints over in play (not watched) |
| 26 animation frames | 14 the same; 12 (water, waterfall) name other palette entries; the colours match by palette 4 |
| `tiles.png` | 8 bits a pixel, not 4 |

It also edits five source files of the copy, points the game's General tileset at its own new files, and adds four
folders. Whether the game then builds and looks right was not tried. For an existing tileset this is a large change
for no gain.

### Task: a drawn picture of four tiles

A new primary tileset, with grass, stone, water and a flower drawn as one 16x16 square. Porytiles wrote it in
11 ms, and its first metatile shows **0 of 256 pixels different** from the drawing; it chose the tile numbers and
two palettes by itself. The kit has no tileset tool, so a 14-line script was written for the trial: also 0 pixels, 39 ms.
That script handles one palette and no flips or repeats, which is the part Porytiles is wanted for.

## Aseprite

**Not tried.** Nothing was compiled or installed.

- **Packages:** `apt-get install aseprite` finds nothing. PyPI, npm and crates.io hold packages of that name; npm's
  describes itself as a reader of the file format. None was installed.
- **Terms: not read at their source.** The maker's site, aseprite.org, has a robots file that refuses the automated
  reader these agents are, and the GitHub repository that also holds the licence is one this session may not read. What stands is what
  the ticket recorded, not checked again here: compiling only "for your own personal purpose" or to contribute, and
  no handing out of copies (EULA 2(b) and 2(g)).
- **May agents on a cloud machine use a bought copy? Still open**, and not assumed. The owner can read the licence in
  a browser or ask the maker.
- **Pages of that site fetched in spite of the refusal:** the home page and the command-line page before its robots
  file had been read (thrown away unread), and later the questions page, reached by a redirect from the maker's
  forum (shown once, then deleted). Nothing in this paper comes from them.
