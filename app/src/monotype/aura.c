#include "global.h"
#include "battle.h"
#include "battle_anim.h"
#include "battle_gfx_sfx_util.h"
#include "battle_main.h"
#include "battle_util.h"
#include "event_data.h"
#include "monotype.h"
#include "palette.h"
#include "sprite.h"
#include "string_util.h"
#include "trig.h"
#include "constants/rgb.h"

// The player's own Pokémon in battle look stronger with the Badges (UI-027, the owner's pick):
//  0-2  the rim of rim.c, as it is;
//  3-5  the rim flashes white and gold when the Pokémon is sent out, then breathes between the type's colour and a
//       lighter one. Only that one colour of the Pokémon's palette changes;
//  6-8  behind the Pokémon the type's own effect as well: Fire, Ghost, Electric and Dark follow the outline, the other
//       types have small pictures round its upper half (Rock has a second row of them down the sides).
//
// The effect is drawn into a canvas, one for each own Pokémon, behind the sprite: two hardware sprites, 96 tiles, and
// one palette for both. None of it is held while an animation runs: LaunchBattleAnimation takes it away before the
// animation loads anything, and it grows again afterwards. It also gives way when sprites or palettes run short.

#include "data/aura_gfx.h"

#define CANVAS_WIDTH   96
#define CANVAS_HEIGHT  64
#define CANVAS_COLUMNS (CANVAS_WIDTH / 8)
#define CANVAS_TILES   (CANVAS_WIDTH * CANVAS_HEIGHT / 64)
#define ROW_WORDS      (CANVAS_WIDTH / 32)
#define CANVAS_TOP     48                    // on the screen: under a single foe's health box, down to the message box
#define CANVAS_LEFT    ((CANVAS_WIDTH - MON_PIC_WIDTH) / 2) // the picture's left edge in the canvas

#define AURA_TILE_TAG    MONOTYPE_AURA_TAG // and the next one: a canvas for each own Pokémon
#define AURA_PALETTE_TAG MONOTYPE_AURA_TAG

#define AURA_POINTS      48  // places along the upper outline
#define AURA_EDGES       4   // upper edges remembered per column of the picture
#define AURA_FULL        256
#define AURA_GROWTH      8   // a frame, out of AURA_FULL
#define AURA_WAIT        60  // frames until it tries again, after it gave way
#define CLOCK_END        4800 // frames: every movement's length goes into it

#define GLOW_FRAMES      120 // one breath of the rim

// What must stay free for the others.
#define SPARE_PALETTES   1
#define SPARE_SPRITES    6
#define SPARE_TILES      64

#define PX(pixels)  ((s32)((pixels) * 16)) // places are in 16ths of a pixel

// The canvas is drawn as one layer of bits per ink, the lighter ink over the darker, and turned into tiles at the end:
// a row of a shape is then one or two words, whatever its width.
enum { INK_LIGHT, INK_MIDDLE, INK_DARK, INK_COUNT, LAYER_FRONT = INK_COUNT, LAYER_COUNT }; // LAYER_FRONT: where discs may not go

struct AuraPoint
{
    s8 x, y;   // in the Pokémon's picture
    s8 nx, ny; // the way out; 127 is one pixel
};

struct Aura
{
    u8 stage;
    u8 type;
    u8 rimIndex;
    bool8 sentOut;    // it is coming out of its ball: the flash is due
    u8 flash;         // frames into the flash; 0: none
    bool8 hasOutline;
    bool8 held;       // has its sprite, tiles and palette
    bool8 drawn;      // there is a picture in the tiles
    u8 spriteId;
    u8 wait;
    u16 growth;
    u16 rest;         // the rim's own colour
    u16 shown;        // the rim's colour now
    struct AuraPoint points[AURA_POINTS];
    u32 solid[MON_PIC_HEIGHT][2];        // the Pokémon's shape, a bit for each pixel
    u8 edges[MON_PIC_WIDTH][AURA_EDGES]; // per column: the rows, plus one, where the Pokémon begins under nothing
};

STATIC_ASSERT(sizeof(u32[LAYER_COUNT][CANVAS_HEIGHT][ROW_WORDS]) == CANVAS_TILES * TILE_SIZE_4BPP, CanvasIsATileSheet);

static EWRAM_DATA struct Aura sAuras[MAX_BATTLERS_COUNT / 2] = {0}; // left, right
static EWRAM_DATA u32 sCanvas[LAYER_COUNT][CANVAS_HEIGHT][ROW_WORDS] = {0};
static EWRAM_DATA u16 sClock = 0;
static EWRAM_DATA u16 sDrawTime = 0; // the clock when the picture was begun
static EWRAM_DATA u8 sPending = 0; // whose picture is on the canvas and not in its tiles yet: 1 left, 2 right
static EWRAM_DATA bool8 sHalfDrawn = FALSE; // and half of it is still to come
#if TESTING
EWRAM_DATA u64 gMonotypeAuraPictures = 0; // the pieces change shape as they move: the tests see which were drawn
#endif

static void SpriteCB_Aura(struct Sprite *sprite)
{
}

static const struct Subsprite sSubsprites_Aura[] =
{
    {
        .x = -CANVAS_WIDTH / 2,
        .y = -CANVAS_HEIGHT / 2,
        .shape = SPRITE_SHAPE(64x64),
        .size = SPRITE_SIZE(64x64),
        .tileOffset = 0,
        .priority = 2,
    },
    {
        .x = -CANVAS_WIDTH / 2 + 64,
        .y = -CANVAS_HEIGHT / 2,
        .shape = SPRITE_SHAPE(32x64),
        .size = SPRITE_SIZE(32x64),
        .tileOffset = 64,
        .priority = 2,
    },
};

static const struct SubspriteTable sSubspriteTable_Aura[] = {{ARRAY_COUNT(sSubsprites_Aura), sSubsprites_Aura}};

static const struct OamData sOamData_Aura =
{
    .shape = SPRITE_SHAPE(64x64),
    .size = SPRITE_SIZE(64x64),
    .priority = 2,
};

static const struct SpriteTemplate sSpriteTemplate_Aura =
{
    .tileTag = AURA_TILE_TAG,
    .paletteTag = AURA_PALETTE_TAG,
    .oam = &sOamData_Aura,
    .callback = SpriteCB_Aura,
};

#define AURA_SUBPRIORITY 35 // behind both own Pokémon (30 and 20), before the foes' (40 and 50)

enum MonotypeAuraStage GetMonotypeAuraStage(void)
{
    u32 i, badges = 0;

    for (i = 0; i < NUM_BADGES; i++)
        badges += FlagGet(FLAG_BADGE01_GET + i);
    return badges >= 6 ? MONOTYPE_AURA_MASTER : badges >= 3 ? MONOTYPE_AURA_EXPERT : MONOTYPE_AURA_ROOKIE;
}

enum MonotypeAuraEffect GetMonotypeAuraEffect(u32 type)
{
    switch (type)
    {
    case TYPE_FIRE:
        return MONOTYPE_AURA_FLAMES;
    case TYPE_GHOST:
        return MONOTYPE_AURA_VEIL;
    case TYPE_ELECTRIC:
        return MONOTYPE_AURA_SPARKS;
    case TYPE_DARK:
        return MONOTYPE_AURA_SMOKE;
    default:
        return MONOTYPE_AURA_BITS;
    }
}

// "Fire Master". Returns the string's end.
u8 *BufferMonotypeAuraTitle(u8 *dest, u32 type, enum MonotypeAuraStage stage)
{
    static const u8 *const sNames[] =
    {
        [MONOTYPE_AURA_ROOKIE] = COMPOUND_STRING(" Rookie"),
        [MONOTYPE_AURA_EXPERT] = COMPOUND_STRING(" Expert"),
        [MONOTYPE_AURA_MASTER] = COMPOUND_STRING(" Master"),
    };

    return StringCopy(StringCopy(dest, gTypesInfo[type].name), sNames[stage]);
}

// The canvas.

// What runs many times for one picture: fast in the build with the debug menu as well.
#define HOT __attribute__((optimize("-O2")))

static inline void Put(s32 x, s32 y, u32 ink)
{
    if ((u32)x < CANVAS_WIDTH && (u32)y < CANVAS_HEIGHT)
        sCanvas[ink][y][x / 32] |= 1u << (x % 32);
}

// One of the small pictures covers what is there; everything else lets the lighter ink win.
static inline void PutOver(s32 x, s32 y, u32 ink)
{
    if ((u32)x < CANVAS_WIDTH && (u32)y < CANVAS_HEIGHT)
    {
        u32 word = x / 32, bit = 1u << (x % 32);

        sCanvas[INK_LIGHT][y][word] &= ~bit;
        sCanvas[INK_MIDDLE][y][word] &= ~bit;
        sCanvas[INK_DARK][y][word] &= ~bit;
        sCanvas[ink][y][word] |= bit;
    }
}

static inline void PutSpan(s32 from, u32 width, s32 y, u32 ink)
{
    u32 bits, word, shift;

    if ((u32)y >= CANVAS_HEIGHT || from >= CANVAS_WIDTH || (s32)(from + width) <= 0)
        return;
    if (from < 0)
        width += from, from = 0;
    word = from / 32;
    shift = from % 32;
    bits = (1u << width) - 1;
    sCanvas[ink][y][word] |= (bits << shift) & ~sCanvas[LAYER_FRONT][y][word];
    if (shift + width > 32 && word + 1 < ROW_WORDS)
        sCanvas[ink][y][word + 1] |= (bits >> (32 - shift)) & ~sCanvas[LAYER_FRONT][y][word + 1];
}

HOT static void PutDisc(s32 x, s32 y, u32 radius, u32 ink)
{
    const s8 *disc = sDiscs[min(radius, RADII - 1)];
    s32 dy;

    PutSpan(x - disc[0], disc[0] * 2 + 1, y, ink);
    for (dy = 1; dy < 8 && disc[dy] >= 0; dy++)
    {
        PutSpan(x - disc[dy], disc[dy] * 2 + 1, y - dy, ink);
        PutSpan(x - disc[dy], disc[dy] * 2 + 1, y + dy, ink);
    }
}

HOT static void PutLine(s32 x, s32 y, s32 toX, s32 toY, u32 ink)
{
    s32 steps = max(max(abs(toX - x), abs(toY - y)) / PX(1), 1);
    s32 dx = (toX - x) * 16 / steps, dy = (toY - y) * 16 / steps, i;

    x = x * 16 + 128;
    y = y * 16 + 128;
    for (i = 0; i <= steps; i++, x += dx, y += dy)
        Put(x >> 8, y >> 8, ink);
}

// A dark line round whatever is on the canvas. `keep`: what is there stays in front of the discs drawn from now on.
HOT static void PutEdge(bool32 keep)
{
    u32 above[ROW_WORDS] = {0}, row[ROW_WORDS], below[ROW_WORDS];
    u32 x, y;

    for (x = 0; x < ROW_WORDS; x++)
        row[x] = sCanvas[INK_LIGHT][0][x] | sCanvas[INK_MIDDLE][0][x];
    for (y = 0; y < CANVAS_HEIGHT; y++)
    {
        for (x = 0; x < ROW_WORDS; x++)
            below[x] = y + 1 < CANVAS_HEIGHT ? sCanvas[INK_LIGHT][y + 1][x] | sCanvas[INK_MIDDLE][y + 1][x] : 0;
        for (x = 0; x < ROW_WORDS; x++)
        {
            u32 edge = (row[x] << 1) | (row[x] >> 1) | above[x] | below[x];

            if (x > 0)
                edge |= row[x - 1] >> 31;
            if (x + 1 < ROW_WORDS)
                edge |= row[x + 1] << 31;
            sCanvas[INK_DARK][y][x] |= edge & ~row[x];
            if (keep)
                sCanvas[LAYER_FRONT][y][x] = row[x];
        }
        for (x = 0; x < ROW_WORDS; x++)
        {
            above[x] = row[x];
            row[x] = below[x];
        }
    }
}

// Eight bits to the lowest bits of a tile row's eight pixels.
#define SPREAD_4(n)  (((n) & 1) | ((n) & 2) << 3 | ((n) & 4) << 6 | ((n) & 8) << 9)
#define SPREAD_ROW(n) SPREAD_4(n), SPREAD_4(n + 1), SPREAD_4(n + 2), SPREAD_4(n + 3)
static const u16 sSpread[16] = {SPREAD_ROW(0), SPREAD_ROW(4), SPREAD_ROW(8), SPREAD_ROW(12)};

static inline u32 Spread(u32 bits)
{
    return sSpread[bits & 0xF] | (u32)sSpread[(bits >> 4) & 0xF] << 16;
}

// The layers into the sprite's tiles: the first eight columns are the left half's, the other four the right half's.
HOT static void CopyCanvasToTiles(u32 *tiles)
{
    u32 x, y, column;

    CpuFastFill(0, tiles, CANVAS_TILES * TILE_SIZE_4BPP);
    for (y = 0; y < CANVAS_HEIGHT; y++)
    {
        for (x = 0; x < ROW_WORDS; x++)
        {
            u32 light = sCanvas[INK_LIGHT][y][x];
            u32 middle = sCanvas[INK_MIDDLE][y][x] & ~light;
            u32 dark = sCanvas[INK_DARK][y][x] & ~(light | middle);

            for (column = x * 4; (light | middle | dark) != 0; column++, light >>= 8, middle >>= 8, dark >>= 8)
            {
                if (((light | middle | dark) & 0xFF) == 0)
                    continue;
                tiles[(column < 8 ? (y / 8) * 8 + column : 64 + (y / 8) * 4 + column - 8) * 8 + y % 8]
                    = Spread(light) | Spread(middle) * 2 | Spread(dark) * 3;
            }
        }
    }
}

// One of the small pictures, its middle at x, y. Later ones go over earlier ones.
static void PutPicture(const struct Aura *aura, enum AuraPictureId id, s32 x, s32 y, bool32 mirrored)
{
    const struct AuraPicture *picture = &sAuraPictures[id];
    s32 left = (x - picture->width * 8 + 8) >> 4;
    s32 top = (y - picture->height * 8 + 8) >> 4;
    s32 screen = gSprites[aura->spriteId].x - CANVAS_WIDTH / 2; // the canvas' left edge there
    u32 i, j;

#if TESTING
    gMonotypeAuraPictures |= 1ull << id;
#endif
    left = max(left, max(0, -screen));
    left = min(left, CANVAS_WIDTH - picture->width);
    top = max(top, 0);
    for (j = 0; j < picture->height; j++)
    {
        u32 row = picture->rows[j];

        for (i = 0; row != 0; i++, row >>= 2)
        {
            if (row & 3)
                PutOver(left + (mirrored ? picture->width - 1 - i : i), top + j, (row & 3) - 1);
        }
    }
}

// The outline.

static inline bool32 IsSolid(const struct Aura *aura, s32 x, s32 y)
{
    return (u32)x < MON_PIC_WIDTH && (u32)y < MON_PIC_HEIGHT && (aura->solid[y][x / 32] >> (x % 32)) & 1;
}

// Makes a vector 127 long.
static void Normalize(s32 *x, s32 *y)
{
    s32 length = Sqrt(*x * *x + *y * *y);

    if (length != 0)
    {
        *x = *x * 127 / length;
        *y = *y * 127 / length;
    }
}

#define RAYS 61

// AURA_POINTS places along the upper outline, from the left over the top to the right, with the way out at each:
// what a ray from the Pokémon's middle meets last, then spread evenly by the distance walked along them.
// `bottom`: the first row of the picture that the message box hides.
HOT static bool32 FindOutline(struct Aura *aura, const u32 *pic, s32 bottom)
{
    struct AuraPoint found[RAYS];
    u16 walked[RAYS];
    s32 left = MON_PIC_WIDTH, right = -1, top = -1, x, y, i, count = 0, nearest = 0;

    memset(aura->solid, 0, sizeof(aura->solid));
    memset(aura->edges, 0, sizeof(aura->edges));
    bottom = min(bottom, MON_PIC_HEIGHT);
    for (y = 0; y < bottom; y++)
    {
        for (x = 0; x < MON_PIC_WIDTH; x++)
        {
            if ((pic[((y / 8) * 8 + x / 8) * 8 + y % 8] >> ((x % 8) * 4)) & 0xF)
                aura->solid[y][x / 32] |= 1u << (x % 32);
        }
    }
    for (y = 0; y < bottom; y++)
    {
        for (x = 0; x < MON_PIC_WIDTH; x++)
        {
            if (!IsSolid(aura, x, y))
                continue;
            if (top < 0)
                top = y;
            left = min(left, x);
            right = max(right, x);
            if (!IsSolid(aura, x, y - 1))
            {
                for (i = 0; i < AURA_EDGES && aura->edges[x][i] != 0; i++)
                    ;
                if (i < AURA_EDGES)
                    aura->edges[x][i] = y + 1;
            }
        }
    }
    if (top < 0)
        return FALSE;

    s32 middleX = (left + right) << 11, middleY = max(top + 40, bottom - 12) << 12; // 12 bits of fraction

    for (i = 0; i < RAYS; i++)
    {
        u32 angle = 176 - i * 172 / (RAYS - 1);
        s32 dx = Cos2(angle), dy = -Sin2(angle), r, a, b;

        for (r = 80; r >= 0; r--)
        {
            x = (middleX + dx * r + 2048) >> 12;
            y = (middleY + dy * r + 2048) >> 12;
            if (IsSolid(aura, x, y))
                break;
        }
        if (r < 0 || y > bottom - 6)
            continue;

        // The way out: toward the empty places near by, and partly along the ray.
        s32 nx = 0, ny = 0;
        for (a = -6; a <= 6; a += 2)
        {
            for (b = -6; b <= 6; b += 2)
            {
                if (a * a + b * b <= 36 && y + b < bottom && !IsSolid(aura, x + a, y + b))
                    nx += a, ny += b;
            }
        }
        dx >>= 5; // 127 long, as good as
        dy >>= 5;
        if (nx * nx + ny * ny > 4)
            Normalize(&nx, &ny);
        else
            nx = dx, ny = dy;
        nx = nx * 3 + dx * 2;
        ny = ny * 3 + dy * 2;
        Normalize(&nx, &ny);

        if (count == 0)
        {
            walked[0] = 0;
        }
        else
        {
            a = x - found[count - 1].x;
            b = y - found[count - 1].y;
            walked[count] = walked[count - 1] + min(Sqrt((a * a + b * b) << 8), PX(12));
        }
        found[count++] = (struct AuraPoint){x, y, nx, ny};
    }
    if (count < 2)
        return FALSE;

    for (i = 0; i < AURA_POINTS; i++)
    {
        s32 want = walked[count - 1] * i / (AURA_POINTS - 1);

        while (nearest + 1 < count && abs(walked[nearest + 1] - want) <= abs(walked[nearest] - want))
            nearest++;
        aura->points[i] = found[nearest];
    }
    return TRUE;
}

// The movements. `size`: how large the effect stands, out of AURA_FULL. `down`: the picture's top row on the canvas.

static inline s32 Wave(s32 angle) // -256 to 256; a turn is 256
{
    return gSineTable[angle & 0xFF];
}

static inline s32 Scale(s32 amount, s32 part) // part is out of 256
{
    return (amount * part) >> 8;
}

HOT static void DrawFire(const struct Aura *aura, s32 down, u32 size, u32 time)
{
    u32 phase = (time / 8) % 4;
    u32 breath = 128 - Wave(time * 256 / GLOW_FRAMES + 64) / 2;
    s32 height = max((6 * 256 + 7 * breath + 128) * size >> 16, 2);
    s32 x, y, i, k;

    // a second line round the rim
    for (y = 0; y < MON_PIC_HEIGHT; y++)
    {
        u32 left = aura->solid[y][0], right = aura->solid[y][1];
        u32 row[ROW_WORDS] = {left << CANVAS_LEFT, left >> (32 - CANVAS_LEFT) | right << CANVAS_LEFT, right >> (32 - CANVAS_LEFT)};

        for (x = 0; x < ROW_WORDS; x++)
        {
            if ((u32)(y + down) < CANVAS_HEIGHT)
                sCanvas[INK_MIDDLE][y + down][x] = row[x] << 1 | row[x] >> 1 | (x > 0 ? row[x - 1] >> 31 : 0)
                                                 | (x + 1 < ROW_WORDS ? row[x + 1] << 31 : 0);
            if ((u32)(y + down - 1) < CANVAS_HEIGHT)
                sCanvas[INK_LIGHT][y + down - 1][x] = row[x];
        }
    }

    for (x = 0; x < MON_PIC_WIDTH; x++)
    {
        for (i = 0; i < AURA_EDGES && aura->edges[x][i] != 0; i++)
        {
            // under the health box the flames are lower, not cut off
            s32 room = max(down + aura->edges[x][i] - 2, 0);
            s32 length = min((min(height, room) * sFlameLengths[phase][x % FLAME_PERIOD] + 128) >> 8, FLAME_LONGEST - 1);

            for (k = 2; k < length + 2; k++)
            {
                s32 atX = CANVAS_LEFT + x + sFlameSway[phase][k], atY = down + aura->edges[x][i] - 1 - k;
                s32 part = (k - 1) * 20;
                u32 ink = part <= length * 6 ? INK_LIGHT : part <= length * 13 ? INK_MIDDLE : INK_DARK;

                Put(atX, atY, ink);
                if (part <= length * 10)
                    Put(atX + 1, atY, ink + 1);
            }
        }
    }
}

// In two frames, half in each: together they take longer than a frame has.
HOT static void DrawGhost(const struct Aura *aura, s32 down, u32 size, u32 time, bool32 secondHalf)
{
    static const u8 sTails[] = {3, 11, 19, 27, 36, 44};
    static const s8 sEyes[][2] = {{-1, -1}, {-1, 0}, {1, -1}, {1, 0}};
    static EWRAM_DATA s8 sFaces[2][2] = {0};
    s32 turn = time * 256 / 240;
    s32 i, k, n, pass, faceCount = 0;

    // The tails: each leaves the outline, bends upward, and its end waves to and fro.
    for (n = 0; n < ARRAY_COUNT(sTails) && !secondHalf; n++)
    {
        const struct AuraPoint *point = &aura->points[sTails[n]];
        s32 length = (n % 2 ? 10 : 13) * size, side = point->nx >= 0 ? 1 : -1; // length: 8 bits of fraction
        s32 rise = Scale(length, 141 + abs(point->ny)), room = max(down + point->y - 3, 2) << 8;
        s32 step, u, x = 0, y = 0;

        if (rise > room) // under the health box: shorter, not cut off
            length = length * 16 / (rise * 16 / room);
        step = 65536 / max(length, 1); // a pixel at a time

        for (u = 0; u <= 256; u += step)
        {
            s32 wave = Scale(Scale(PX(2.6), u), Wave(u * 204 / 256 - turn * 2 + n * 69)) * side;
            s32 reach = (length * u) >> 12; // the length so far, in 16ths

            x = PX(CANVAS_LEFT + point->x) + ((point->nx * Scale(reach, 205) - point->ny * wave) >> 7) + side * Scale(Scale(PX(2), u), u);
            y = PX(down + point->y) + ((point->ny * (reach >> 1) + point->nx * wave) >> 7) - Scale(reach, 141);
            PutDisc((x + 8) >> 4, (y + 8) >> 4, (2662 - Scale(2662, u) + 563) >> 8, u < 192 ? INK_MIDDLE : INK_LIGHT);
        }
        if (n == 1 || n == 4)
        {
            sFaces[faceCount][0] = (x + 8) >> 4;
            sFaces[faceCount++][1] = (y + 8) >> 4;
        }
    }
    faceCount = size > AURA_FULL * 55 / 100 ? ARRAY_COUNT(sFaces) : 0; // no room for them on a low one
    if (!secondHalf)
    {
        for (i = 0; i < faceCount; i++)
            PutDisc(sFaces[i][0], sFaces[i][1], 13, INK_LIGHT);
        PutEdge(TRUE);
        return;
    }

    // The veil, behind them: its light, its body, its dark edge.
    for (pass = INK_LIGHT; pass <= INK_DARK; pass++)
    {
        for (k = 0; k < AURA_POINTS; k += pass == INK_LIGHT ? 1 : 2)
        {
            const struct AuraPoint *point = &aura->points[k];
            s32 width = (205 + Scale(109, Wave(k * 20 - turn))) * (154 + Scale(102, size)) >> 12; // quarters of a pixel

            if (pass == INK_MIDDLE)
                width -= 4;
            else if (pass == INK_LIGHT)
                width = 4;
            if (width > 0)
                PutDisc(CANVAS_LEFT + point->x, down + point->y, width, pass);
        }
    }
    for (i = 0; i < faceCount; i++)
    {
        for (k = 0; k < ARRAY_COUNT(sEyes); k++)
            PutOver(sFaces[i][0] + sEyes[k][0], sFaces[i][1] + sEyes[k][1], INK_DARK);
    }
}

// Electric: lightning strikes the Pokémon (ANI-033, the owner's pick).

struct Place
{
    s32 x, y; // on the canvas, in 16ths of a pixel
};

// The same jumble every time for the same number: the bolts are crooked, and the tests can count on them.
static inline u32 Noise(u32 n)
{
    n = (n + 1) * 0x9E3779B1u;
    n ^= n >> 15;
    n *= 0x2C1B3C6Du;
    return n >> 16;
}

// `out` from the outline at the `k`th of its points, inside the canvas.
static struct Place PlaceAt(const struct Aura *aura, u32 k, s32 down, s32 out)
{
    const struct AuraPoint *point = &aura->points[k];
    struct Place place = {PX(CANVAS_LEFT + point->x) + (point->nx * out >> 7), PX(down + point->y) + (point->ny * out >> 7)};

    place.x = min(max(place.x, PX(3)), PX(CANVAS_WIDTH - 4));
    place.y = max(place.y, PX(2));
    return place;
}

// A white line in a yellow one three pixels thick, in one pass: five lines would take five times as long.
HOT static void PutThick(struct Place from, struct Place to)
{
    s32 steps = max(max(abs(to.x - from.x), abs(to.y - from.y)) / PX(1), 1);
    s32 dx = (to.x - from.x) * 16 / steps, dy = (to.y - from.y) * 16 / steps, i;
    s32 x = from.x * 16 + 128, y = from.y * 16 + 128;

    for (i = 0; i <= steps; i++, x += dx, y += dy)
    {
        s32 atX = x >> 8, atY = y >> 8;

        PutSpan(atX - 1, 3, atY, INK_MIDDLE);
        Put(atX, atY - 1, INK_MIDDLE);
        Put(atX, atY + 1, INK_MIDDLE);
        Put(atX, atY, INK_LIGHT);
    }
}

// A crooked line from a to b in `pieces`, of which the first `shown` are drawn; `jag`: how far to the side it goes.
HOT static void PutBolt(struct Place a, struct Place b, s32 jag, u32 seed, u32 pieces, u32 shown, bool32 thick)
{
    s32 dx = b.x - a.x, dy = b.y - a.y, length = max(Sqrt(dx * dx + dy * dy), 1);
    struct Place last = a;
    u32 k;

    for (k = 1; k <= shown; k++)
    {
        s32 t = k * 256 / pieces;
        s32 side = k == pieces ? 0 : (k % 2 ? jag : -jag) / 2 + jag * ((s32)(Noise(seed + k) & 7) - 3) / 4;
        struct Place next = {a.x + (dx * t >> 8) - dy * side / length, max(a.y + (dy * t >> 8) + dx * side / length, PX(1))};

        if (thick)
            PutThick(last, next);
        else
            PutLine(last.x, last.y, next.x, next.y, INK_MIDDLE);
        last = next;
    }
}

// A star of light: straight rays and, shorter, slanting ones.
static void PutStar(struct Place p, s32 ray)
{
    s32 slant = ray * 5 / 8;

    PutLine(p.x - slant, p.y - slant, p.x + slant, p.y + slant, INK_MIDDLE);
    PutLine(p.x - slant, p.y + slant, p.x + slant, p.y - slant, INK_MIDDLE);
    PutLine(p.x - ray, p.y, p.x + ray, p.y, INK_LIGHT);
    PutLine(p.x, p.y - ray, p.x, p.y + ray, INK_LIGHT);
}

#define STRIKE_FRAMES 40 // one and a half bolts a second

// A forked bolt comes down on the outline; where it lands a burst, and the charge runs off along the outline both ways.
// Static rises all the while. In two frames, half in each, as Ghost's: the bolt, then everything else.
HOT static void DrawElectric(const struct Aura *aura, s32 down, u32 size, u32 time, bool32 secondHalf)
{
    static const u8 sTargets[] = {9, 37, 18, 44, 3, 29}; // of the AURA_POINTS, in turn: left, right, over the top
    u32 p = time % STRIKE_FRAMES, n = time / STRIKE_FRAMES % ARRAY_COUNT(sTargets), target = sTargets[n], k;
    struct Place hit = PlaceAt(aura, target, down, PX(4));
    struct Place from = {hit.x + (aura->points[target].nx * PX(22) >> 7) + ((s32)(Noise(n) % 13) - 6) * PX(1), PX(1)};

    from.x = min(max(from.x, PX(5)), PX(CANVAS_WIDTH - 7));
    if (!secondHalf)
    {
        u32 seed = n * 64 + (p < 12 ? 1 : p / 6); // it lands, holds, then writhes

        if (p < 6) // the leader feels its way down
        {
            PutBolt(from, hit, PX(6), n * 64 + 1, 5, 3, FALSE);
        }
        else if (p < 24)
        {
            PutBolt(from, hit, PX(6), seed, 5, 5, TRUE);
            if (p < 18) // twice side by side: a broad white core
                PutBolt((struct Place){from.x + PX(1), from.y}, (struct Place){hit.x + PX(1), hit.y}, PX(6), seed, 5, 5, TRUE);
        }
        return;
    }
    if (p >= 6 && p < 24)
    {
        struct Place fork = {(from.x + hit.x) / 2, (from.y + hit.y) / 2};
        struct Place end = {fork.x + (aura->points[target].nx < 0 ? -PX(15) : PX(15)), fork.y + PX(9)};
        s32 burst = Scale(p < 12 ? PX(12) : PX(8), 128 + size / 2);

        PutBolt(fork, end, PX(4), n * 64 + 33, 4, 4, p < 18);
        PutStar(hit, burst);
        PutDisc(hit.x >> 4, hit.y >> 4, p < 12 ? 22 : 13, INK_MIDDLE);
        PutDisc(hit.x >> 4, hit.y >> 4, p < 12 ? 14 : 8, INK_LIGHT);
    }
    if (p >= 12 && p < 34) // the charge runs off both ways
    {
        s32 run = (p - 12) / 2 + 2, way;

        for (way = -1; way <= 1; way += 2)
        {
            s32 head = target + way * run, tail = head - way * (p < 24 ? 5 : 3);

            if (head >= 0 && head < AURA_POINTS && tail >= 0 && tail < AURA_POINTS)
            {
                struct Place front = PlaceAt(aura, head, down, PX(3)), middle = PlaceAt(aura, (head + tail) / 2, down, PX(2));

                PutThick(PlaceAt(aura, tail, down, PX(2)), middle);
                PutThick(middle, front);
                PutStar(front, PX(3));
            }
        }
    }
    for (k = 0; k < 7; k++) // static rising
    {
        u32 q = (time + k * 17) % STRIKE_FRAMES;
        struct Place s = PlaceAt(aura, 3 + k * 7, down, PX(4));

        s.y = max(s.y - (s32)q * 6, PX(2));
        if (q < 8 || q > 30)
        {
            PutDisc(s.x >> 4, s.y >> 4, 3, INK_MIDDLE);
        }
        else
        {
            PutLine(s.x - PX(2), s.y, s.x + PX(2), s.y, INK_MIDDLE);
            PutLine(s.x, s.y - PX(2), s.x, s.y + PX(2), INK_LIGHT);
        }
    }
    PutEdge(FALSE);
}

// Dark: a band of black smoke hugging the whole outline, about as deep as Fire's flames are tall, its bumps lit from
// above, and a few small clouds rising off it.
HOT static void DrawSmoke(const struct Aura *aura, s32 down, u32 size, u32 full, u32 time)
{
    s32 turn = time * 256 / 120, k;
    u32 thick = Scale(128 + full / 2, size); // in a double battle not so much smaller: the puffs stay one bank
    u32 x, y;

    for (k = 0; k < AURA_POINTS; k++)
    {
        const struct AuraPoint *point = &aura->points[k];
        s32 radius = Scale(9 + Scale(9, abs(Wave(k * 32 - turn / 2))), thick); // quarters of a pixel
        s32 atY = max(down + point->y + (point->ny * 2 >> 7) - 1, radius / 4 + 1); // under the health box: lower, not cut off

        PutDisc(CANVAS_LEFT + point->x + (point->nx * 2 >> 7), atY, radius, INK_MIDDLE);
    }
    for (y = 2; y < CANVAS_HEIGHT; y++) // the light on top: what has nothing two pixels above it
    {
        for (x = 0; x < ROW_WORDS; x++)
            sCanvas[INK_LIGHT][y][x] = sCanvas[INK_MIDDLE][y][x] & ~sCanvas[INK_MIDDLE][y - 2][x];
    }
    PutEdge(FALSE);
    for (k = 0; k < 4 && aura->growth == AURA_FULL; k++)
    {
        const struct AuraPoint *point = &aura->points[6 + k * 12];
        s32 p = (turn / 2 + k * 110) & 0xFF, out = PX(4) + Scale(PX(5), p);

        PutPicture(aura, p > 190 ? AURA_CLOUD_SMALL : AURA_CLOUD + (time + k * 23) / 30 % 2, // they curl on the way
                   PX(CANVAS_LEFT + point->x) + (point->nx * out >> 7) + Scale(PX(2), Wave(p * 2 + k * 43)),
                   PX(down + point->y) + (point->ny * out >> 7) - Scale(PX(4), p), k % 2);
    }
}

// How many small pictures a type has round its Pokémon, and how far from the outline.
static const u8 sBits[NUMBER_OF_MON_TYPES][2] =
{
    [TYPE_NORMAL]   = {7, PX(5)},
    [TYPE_FIGHTING] = {7, PX(4)},
    [TYPE_FLYING]   = {6, PX(6)},
    [TYPE_POISON]   = {7, PX(5)},
    [TYPE_GROUND]   = {7, PX(4)},
    [TYPE_ROCK]     = {7, PX(4)},
    [TYPE_BUG]      = {4, PX(8)},
    [TYPE_STEEL]    = {5, PX(6)},
    [TYPE_WATER]    = {7, PX(4)},
    [TYPE_GRASS]    = {6, PX(5)},
    [TYPE_PSYCHIC]  = {6, PX(4)},
    [TYPE_ICE]      = {6, PX(6)},
    [TYPE_DRAGON]   = {7, PX(5)},
    [TYPE_FAIRY]    = {8, PX(4)},
};

// One small picture, the `i`th, at its place on the outline.
static void DrawBit(const struct Aura *aura, const struct AuraPoint *point, s32 down, u32 size, u32 time, u32 i)
{
    static const u8 sStones[] = {AURA_STONE_LARGE, AURA_STONE_SMALL, AURA_STONE, AURA_STONE_SMALL, AURA_STONE_LARGE, AURA_STONE, AURA_STONE};
    static const u8 sNuts[] = {AURA_NUT, AURA_NUT, AURA_NUT, AURA_NUT_GLEAM, AURA_NUT_GLEAM, AURA_NUT, AURA_NUT_TURNED, AURA_NUT_TURNED};
    static const u8 sScales[] = {AURA_SCALE, AURA_SCALE_TILTED, AURA_SCALE_EDGE, AURA_SCALE_TILTED};
    s32 slow = time * 256 / 240, fast = time * 256 / 120; // a turn, 256, in four seconds and in two
    s32 out = sBits[aura->type][1], x = 0, y = 0, p;
    bool32 mirrored = FALSE;
    enum AuraPictureId picture;

    switch (aura->type)
    {
    case TYPE_NORMAL:
        p = (slow + i * 74) & 0xFF;
        picture = p < 64 || p > 205 ? AURA_ORB_SMALL : p > 115 && p < 154 ? AURA_ORB_BRIGHT : AURA_ORB_FULL;
        y = -Scale(PX(3), Wave(p / 2));
        break;
    case TYPE_FIGHTING:
        p = (fast + i * 95) & 0xFF;
        picture = p < 38 || p > 218 ? AURA_HEAT_SMALL : AURA_HEAT_LEFT + (time / 15 + i) % 2;
        y = PX(4) - Scale(PX(9), p);
        break;
    case TYPE_FLYING:
        p = (fast + i * 95) & 0xFF;
        picture = p < 38 || p > 218 ? AURA_WIND_SMALL : AURA_WIND_CURL + i % 2;
        if (picture != AURA_WIND_SMALL && (time + i * 13) / 30 % 2) // and ripples
            picture += AURA_WIND_CURL_RIPPLE - AURA_WIND_CURL;
        x = PX(8) - Scale(PX(16), p); // the air blows past, toward the back
        y = Scale(PX(1.5), Wave(fast + i * 64));
        break;
    case TYPE_POISON:
        if (-point->ny * 100 > abs(point->nx) * 225)
            picture = AURA_STING_UP;
        else if (-point->ny * 100 > abs(point->nx) * 45)
            picture = AURA_STING_DIAGONAL;
        else
            picture = AURA_STING_SIDE;
        mirrored = point->nx > 0;
        out += Scale(PX(1.5), Wave(fast + i * 33));
        break;
    case TYPE_GROUND:
        p = (fast + i * 110) & 0xFF;
        picture = p < 51 ? AURA_DUST_SMALL : p < 179 ? AURA_DUST_CLOUD : AURA_DUST_THIN;
        out += Scale(PX(2), p);
        y = PX(6) - Scale(PX(10), p);
        mirrored = i % 2;
        break;
    case TYPE_ROCK:
        picture = sStones[i % ARRAY_COUNT(sStones)];
        if ((time + i * 17) / 30 % 2) // they tumble
            picture += AURA_STONE_LARGE_TURNED - AURA_STONE_LARGE;
        if (i % 2 == 0)
            out += PX(2);
        y = Scale(PX(3), Wave(slow + i * 95));
        mirrored = i > 3;
        break;
    case TYPE_BUG:
        p = slow + i * 59;
        if (i % 2 == 0)
            p = -p;
        picture = (time / 12 + i) % 2 ? AURA_BUTTERFLY_SHUT : AURA_BUTTERFLY_OPEN;
        x = Scale(PX(2.5), Wave(p + 64));
        y = Scale(PX(2.5), Wave(p));
        break;
    case TYPE_STEEL:
        picture = sNuts[(time / 15 + i * 3) % ARRAY_COUNT(sNuts)];
        y = Scale(PX(1.5), Wave(slow + i * 51));
        break;
    case TYPE_WATER:
        p = (fast + i * 110) & 0xFF;
        picture = i % 2 || p < 31 || p > 220 ? AURA_DROP_SMALL : AURA_DROP;
        if ((time + i * 17) / 24 % 2) // they wobble
            picture += AURA_DROP_WOBBLE - AURA_DROP;
        y = PX(5) - Scale(PX(11), p);
        break;
    case TYPE_GRASS:
        p = (slow + i * 95) & 0xFF;
        picture = AURA_LEAF_UP + (time / 20 + i) % 3;
        x = Scale(PX(3), Wave(p * 2));
        y = Scale(PX(12), p) - PX(5);
        mirrored = point->nx > 0;
        break;
    case TYPE_PSYCHIC:
        p = (fast + i * 105) & 0xFF;
        picture = p < 90 ? AURA_RING_SMALL : p < 192 ? AURA_RING : AURA_RING_WIDE;
        out += Scale(PX(3), p);
        y = -Scale(PX(2), p);
        break;
    case TYPE_ICE:
        picture = i % 3 == 1 ? AURA_FLAKE_SMALL : AURA_FLAKE_STAR + (time / 30 + i) % 2;
        x = Scale(PX(1.5), Wave(slow + i * 77));
        y = Scale(PX(2.5), Wave(slow + i * 54));
        break;
    case TYPE_DRAGON:
        p = (slow + i * 74) & 0xFF;
        picture = sScales[(time / 20 + i) % ARRAY_COUNT(sScales)];
        mirrored = (time / 20 + i) % ARRAY_COUNT(sScales) == 3;
        y = PX(4) - Scale(PX(9), p);
        break;
    case TYPE_FAIRY:
    default:
        if (i % 2)
            out += PX(2);
        if (i == 2 || i == 5)
        {
            picture = AURA_HEART;
            y = PX(3) - Scale(PX(7), (slow + i * 79) & 0xFF);
            break;
        }
        p = (fast + i * 95) & 0xFF;
        if (p > 205)
            return;
        picture = p < 46 || p > 154 ? AURA_STAR_SMALL : AURA_STAR;
        break;
    }

    out = Scale(out, 128 + size / 2);
    PutPicture(aura, picture, PX(CANVAS_LEFT + point->x) + (point->nx * out >> 7) + x,
               PX(down + point->y) + (point->ny * out >> 7) + y, mirrored);
    if (aura->type == TYPE_POISON) // venom drips: from the tip outward, and falls
    {
        p = (fast + i * 73) & 0xFF;
        if (p < 160)
        {
            out += PX(4) + Scale(PX(5), p);
            PutPicture(aura, AURA_VENOM, PX(CANVAS_LEFT + point->x) + (point->nx * out >> 7),
                       PX(down + point->y) + (point->ny * out >> 7) + Scale(PX(7), Scale(p, p)), FALSE);
        }
    }
}

// The outermost pixel of a row of the Pokemon's picture, as a place for a small picture.
static bool32 FindSide(const struct Aura *aura, s32 row, bool32 right, struct AuraPoint *point)
{
    s32 i;

    for (i = 0; i < MON_PIC_WIDTH; i++)
    {
        s32 x = right ? MON_PIC_WIDTH - 1 - i : i;

        if (IsSolid(aura, x, row))
        {
            *point = (struct AuraPoint){x, row, right ? 127 : -127, 0};
            return TRUE;
        }
    }
    return FALSE;
}

// Rock: as many stones again, left and right in turn, over the lower half of what is seen of the Pokemon.
static void DrawLowerBits(const struct Aura *aura, s32 down, u32 full, u32 count)
{
    s32 bottom = min(CANVAS_HEIGHT - down, MON_PIC_HEIGHT), top = bottom, levels = (count + 1) / 2;
    u32 i;

    for (i = 0; i < AURA_POINTS; i++)
        top = min(top, aura->points[i].y);
    for (i = 0; i < count; i++)
    {
        s32 middle = (top + bottom) / 2;
        s32 row = middle + (bottom - middle) * (s32)(i / 2 * 2 + 1) / (levels * 2) + (i % 2) * 2;
        struct AuraPoint point;

        if (i * AURA_FULL < aura->growth * count && FindSide(aura, row, i % 2, &point))
            DrawBit(aura, &point, down, full, sClock + 60, i + 1); // a second on, and the next size of stone
    }
}

// The sprite, its tiles and the palette.

static bool32 IsHeld(const struct Aura *aura)
{
    const struct Sprite *sprite = &gSprites[aura->spriteId];

    return aura->held && sprite->inUse && sprite->callback == SpriteCB_Aura && sprite->data[0] == aura - sAuras;
}

static void LetGo(struct Aura *aura)
{
    u32 side = aura - sAuras;

    if (IsHeld(aura))
        DestroySprite(&gSprites[aura->spriteId]);
    if (aura->held)
    {
        FreeSpriteTilesByTag(AURA_TILE_TAG + side);
        if (!sAuras[side ^ 1].held)
            FreeSpritePaletteByTag(AURA_PALETTE_TAG);
    }
    if (sPending == side + 1)
        sPending = sHalfDrawn = 0;
    aura->held = FALSE;
    aura->drawn = FALSE;
    aura->growth = 0;
}

static u32 CountFreePalettes(void)
{
    u32 i, count = 0;

    for (i = gReservedSpritePaletteCount; i < 16; i++)
        count += GetSpritePaletteTagByPaletteNum(i) == TAG_NONE;
    return count;
}

static u32 CountFreeSprites(void)
{
    u32 i, count = 0;

    for (i = 0; i < MAX_SPRITES; i++)
        count += !gSprites[i].inUse;
    return count;
}

static bool32 TakeHold(struct Aura *aura)
{
    u32 side = aura - sAuras;
    struct SpriteTemplate template = sSpriteTemplate_Aura;
    struct SpriteSheet sheet = {sCanvas, CANVAS_TILES * TILE_SIZE_4BPP, AURA_TILE_TAG + side};
    bool32 hasPalette = IndexOfSpritePaletteTag(AURA_PALETTE_TAG) != 0xFF;

    if (gPaletteFade.active
     || (!hasPalette && CountFreePalettes() <= SPARE_PALETTES)
     || CountFreeSprites() <= SPARE_SPRITES + 1
     || !CanAllocSpriteTiles(CANVAS_TILES))
        return FALSE;

    if (!hasPalette)
    {
        u16 colors[16] = {0};
        struct SpritePalette palette = {colors, AURA_PALETTE_TAG};

        CpuCopy16(sAuraColors[aura->type], &colors[1], sizeof(sAuraColors[0]));
        LoadSpritePalette(&palette);
    }
    LoadSpriteSheet(&sheet); // for the room only (a tile sheet is as large as the canvas): nobody sees them before they are drawn
    template.tileTag = sheet.tag;
    aura->held = TRUE;
    // The spare tiles need not be beside the canvas: in a tag battle the free ones are in pieces.
    if (!CanAllocSpriteTiles(SPARE_TILES))
    {
        LetGo(aura);
        aura->wait = AURA_WAIT;
        return FALSE;
    }
    aura->spriteId = CreateSprite(&template, 0, 0, AURA_SUBPRIORITY);
    if (aura->spriteId == MAX_SPRITES)
    {
        aura->spriteId = 0;
        LetGo(aura);
        return FALSE;
    }
    gSprites[aura->spriteId].data[0] = side;
    gSprites[aura->spriteId].invisible = TRUE;
    SetSubspriteTables(&gSprites[aura->spriteId], sSubspriteTable_Aura);
    return TRUE;
}

// Before an animation loads its pictures, and when the battle ends: nothing of it stays.
void MonotypeAuraLetGo(void)
{
    u32 i;

    for (i = 0; i < ARRAY_COUNT(sAuras); i++)
        LetGo(&sAuras[i]);
}

void MonotypeAuraEnd(void)
{
    MonotypeAuraLetGo();
    memset(sAuras, 0, sizeof(sAuras));
}

// Called by MonotypeAddRim, for every picture that gets a rim or none.
void MonotypeAuraStart(enum BattlerId battler, u32 rimIndex, u16 color, const void *pic)
{
    struct Aura *aura = &sAuras[GetBattlerPosition(battler) / 2];
    bool32 flashing = aura->sentOut;

    if (!IsOnPlayerSide(battler))
        return;
    LetGo(aura);
    memset(aura, 0, sizeof(*aura));
    if (color == RGB_BLACK)
        return;
    aura->stage = GetMonotypeAuraStage();
    aura->type = VarGet(VAR_MONOTYPE);
    aura->rimIndex = rimIndex;
    aura->sentOut = flashing;
    aura->rest = aura->shown = color;
    if (aura->stage == MONOTYPE_AURA_MASTER)
        aura->hasOutline = FindOutline(aura, pic, CANVAS_TOP + CANVAS_HEIGHT + MON_PIC_HEIGHT / 2 - GetBattlerSpriteDefault_Y(battler));
}

// Every frame.

static u32 MixRgb(u32 from, u32 to, s32 part) // part is out of 256
{
    s32 r = GET_R(from), g = GET_G(from), b = GET_B(from);

    r += ((s32)GET_R(to) - r) * part / 256;
    g += ((s32)GET_G(to) - g) * part / 256;
    b += ((s32)GET_B(to) - b) * part / 256;
    return RGB(r, g, b);
}

#define FLASH_WHITE RGB(31, 31, 27)
#define FLASH_GOLD  RGB(31, 28, 4)

// The flash at the send-out: white, gold, white, gold, and back to the type's colour. Frames.
static const u8 sFlashTimes[] = {0, 21, 33, 42, 57, 78, 126};
static const u16 sFlashColors[] = {FLASH_WHITE, FLASH_WHITE, FLASH_GOLD, FLASH_WHITE, FLASH_WHITE, FLASH_GOLD, RGB_BLACK};

static u16 GetRimColorNow(struct Aura *aura)
{
    if (aura->flash != 0)
    {
        u32 i, t = aura->flash++;

        for (i = 1; i < ARRAY_COUNT(sFlashTimes) && t >= sFlashTimes[i]; i++)
            ;
        if (i < ARRAY_COUNT(sFlashTimes))
        {
            u32 to = i == ARRAY_COUNT(sFlashTimes) - 1 ? aura->rest : sFlashColors[i];
            return MixRgb(sFlashColors[i - 1], to, (t - sFlashTimes[i - 1]) * 256 / (sFlashTimes[i] - sFlashTimes[i - 1]));
        }
        aura->flash = 0;
    }

    // Fire's rim goes to gold with its flames, the others halfway to white.
    s32 breath = 128 - Wave(sClock * 256 / GLOW_FRAMES + 64) / 2;
    if (aura->type == TYPE_FIRE && aura->stage == MONOTYPE_AURA_MASTER)
        return MixRgb(aura->rest, FLASH_GOLD, breath);
    return MixRgb(aura->rest, FLASH_WHITE, breath * 45 / 100);
}

// Only while the colour is as it was left: a fade, a flash or a status' tint of the Pokémon has the palette to itself.
static void Glow(struct Aura *aura, enum BattlerId battler)
{
    u32 obj = OBJ_PLTT_ID(battler) + aura->rimIndex, bg = BG_PLTT_ID(8) + BG_PLTT_ID(battler) + aura->rimIndex;
    u16 color;

    if (gPaletteFade.active || gPlttBufferUnfaded[obj] != aura->shown || gPlttBufferFaded[obj] != aura->shown)
        return;
    if (aura->sentOut)
    {
        aura->sentOut = FALSE;
        aura->flash = 1;
    }
    color = GetRimColorNow(aura);
    if (gPlttBufferUnfaded[bg] == aura->shown) // the copy that moves put on the background
        gPlttBufferUnfaded[bg] = gPlttBufferFaded[bg] = color;
    gPlttBufferUnfaded[obj] = gPlttBufferFaded[obj] = color;
    aura->shown = color;
}

static void DrawAura(struct Aura *aura, enum BattlerId battler)
{
    // Doubles: lower, as the left Pokémon stands partly under a health box and the right one beside its partner; and
    // fewer small pictures.
    static const u16 sSizes[] = {115, 154};
    u32 side = aura - sAuras;
    u32 full = IsDoubleBattle() ? sSizes[side] : AURA_FULL;
    u32 size = Scale(full, aura->growth);
    s32 down = gSprites[gBattlerSpriteIds[battler]].y - MON_PIC_HEIGHT / 2 - CANVAS_TOP;
    u32 i, count;

    if (!sHalfDrawn)
    {
        CpuFastFill(0, sCanvas, sizeof(sCanvas));
        sDrawTime = sClock;
    }
    switch (GetMonotypeAuraEffect(aura->type))
    {
    case MONOTYPE_AURA_FLAMES:
        DrawFire(aura, down, size, sClock);
        break;
    case MONOTYPE_AURA_VEIL:
        DrawGhost(aura, down, size, sDrawTime, sHalfDrawn);
        sHalfDrawn = !sHalfDrawn;
        break;
    case MONOTYPE_AURA_SPARKS:
        DrawElectric(aura, down, size, sDrawTime, sHalfDrawn);
        sHalfDrawn = !sHalfDrawn;
        break;
    case MONOTYPE_AURA_SMOKE:
        DrawSmoke(aura, down, aura->growth, full, sClock);
        break;
    case MONOTYPE_AURA_BITS:
        count = sBits[aura->type][0];
        if (full != AURA_FULL)
            count = max(count * 2 / 3, 3);
        if (aura->type == TYPE_ROCK)
            DrawLowerBits(aura, down, full, count);
        for (i = 0; i < count; i++)
        {
            const struct AuraPoint *point = &aura->points[(i * (AURA_POINTS - 1) * 2 + count - 1) / ((count - 1) * 2)];

            if (i * AURA_FULL < aura->growth * count) // they come one after the other
                DrawBit(aura, point, down, full, sClock, i);
        }
        break;
    }
    sPending = side + 1;
}

static u32 GetDrawInterval(u32 type)
{
    switch (GetMonotypeAuraEffect(type))
    {
    case MONOTYPE_AURA_FLAMES:
        return 8;
    case MONOTYPE_AURA_VEIL:
        return 8;
    case MONOTYPE_AURA_SPARKS:
        return 6;
    case MONOTYPE_AURA_SMOKE:
        return 8;
    case MONOTYPE_AURA_BITS:
    default:
        return 5;
    }
}

// The Pokémon stands there, whole and in its own shape: not in its ball, underground, behind a doll or falling.
static bool32 IsStanding(enum BattlerId battler, const struct Sprite *sprite)
{
    return sprite->inUse
        && sprite->images == gMonSpritesGfxPtr->frameImages[GetBattlerPosition(battler)]
        && sprite->data[0] == battler
        && !sprite->invisible
        && !gBattleSpritesDataPtr->battlerData[battler].behindSubstitute
        && (sprite->callback == SpriteCallbackDummy || sprite->callback == SpriteCallbackDummy_2);
}

static void UpdateAura(struct Aura *aura, enum BattlerId battler, bool32 busy)
{
    const struct Sprite *mon = &gSprites[gBattlerSpriteIds[battler]];
    bool32 standing = IsStanding(battler, mon);
    u32 interval, side = aura - sAuras;

    if (mon->inUse && mon->callback == SpriteCB_PlayerMonFromBall && mon->data[0] == battler)
        aura->sentOut = TRUE;
    if (standing && !busy)
        Glow(aura, battler);

    if (!aura->hasOutline)
        return;
    if (aura->held && !IsHeld(aura)) // the sprites were all reset (a menu)
        LetGo(aura);
    if (aura->held && (CountFreePalettes() == 0 || CountFreeSprites() < SPARE_SPRITES))
    {
        LetGo(aura);
        aura->wait = AURA_WAIT;
    }
    if (aura->wait != 0)
    {
        aura->wait--;
        return;
    }
    if (!aura->held && (busy || !standing || !TakeHold(aura)))
        return;

    struct Sprite *sprite = &gSprites[aura->spriteId];
    sprite->x = mon->x;
    sprite->y = CANVAS_TOP + CANVAS_HEIGHT / 2;
    sprite->x2 = mon->x2;
    sprite->y2 = mon->y2;
    sprite->oam.priority = mon->oam.priority;
    sprite->invisible = !standing || !aura->drawn;
    if (!standing)
    {
        aura->growth = 0;
        aura->drawn = FALSE;
        if (sPending == side + 1)
            sPending = sHalfDrawn = 0;
        return;
    }
    if (!sHalfDrawn) // both halves of a picture are of one size
        aura->growth = min(aura->growth + AURA_GROWTH, AURA_FULL);
    interval = GetDrawInterval(aura->type);
    if ((sPending == 0 && sClock % interval == (side == 0 ? 0 : interval / 2)) // never both in one frame
     || (sHalfDrawn && sPending == side + 1))
        DrawAura(aura, battler);
}

// From the battle's main loop, after the sprites have moved and before they are sent to the screen.
void MonotypeAuraUpdate(void)
{
    enum BattlerId battler;
    bool32 busy = gAnimScriptActive;

    if (!MONOTYPE_TEAM_RIM || gMonSpritesGfxPtr == NULL || gBattleSpritesDataPtr == NULL)
        return;
    sClock = (sClock + 1) % CLOCK_END;
    if (sPending != 0 && !sHalfDrawn) // the picture drawn last frame, while the beam is still above it
    {
        struct Aura *aura = &sAuras[sPending - 1];

        if (IsHeld(aura))
        {
            CopyCanvasToTiles((u32 *)(OBJ_VRAM0 + gSprites[aura->spriteId].oam.tileNum * TILE_SIZE_4BPP));
            aura->drawn = TRUE;
        }
        sPending = 0;
    }
    for (battler = 0; battler < gBattlersCount; battler++)
        busy |= gBattleSpritesDataPtr->healthBoxesData[battler].specialAnimActive;
    for (battler = 0; battler < gBattlersCount; battler++)
    {
        struct Aura *aura = &sAuras[GetBattlerPosition(battler) / 2];

        if (IsOnPlayerSide(battler) && aura->stage != MONOTYPE_AURA_ROOKIE && gBattlerSpriteIds[battler] < MAX_SPRITES)
            UpdateAura(aura, battler, busy);
    }
}
