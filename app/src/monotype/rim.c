#include "global.h"
#include "battle.h"
#include "battle_anim.h"
#include "battle_controllers.h"
#include "constants/rgb.h"
#include "event_data.h"
#include "monotype.h"
#include "palette.h"

// A one-pixel rim in the team type's colour round the player's own Pokémon in battle.
// It is drawn into the loaded picture, in one colour of the Pokémon's own palette, not as extra sprites: it costs
// no sprite, palette slot or time per frame, and moves, scales, hides, fades and flashes with the sprite.
// Where the picture reaches the left, right or top edge of its 64x64 frame there is no pixel outside to take, so
// the edge pixel itself turns into the rim.

#include "data/rim_colors.h"

#define RIM_TILES     (MON_PIC_WIDTH / 8) // tiles a side
#define RIM_WORDS     (MON_PIC_SIZE / 4)  // a word is one row of one tile: 8 pixels, the leftmost in the low nibble
#define RIM_WORD(x, y) ((((y) / 8) * RIM_TILES + (x)) * 8 + (y) % 8)

u16 GetMonotypeRimColor(enum BattlerId battler)
{
    u32 type = VarGet(VAR_MONOTYPE);

    // Wally's catching lesson is his Pokémon, not the player's; a partner trainer's are not the player's either.
    if (!MONOTYPE_TEAM_RIM || IsContest() || type >= NUMBER_OF_MON_TYPES
     || (gBattleTypeFlags & BATTLE_TYPE_CATCH_TUTORIAL)
     || GetBattlerTrainer(battler) != B_TRAINER_PLAYER)
        return RGB_BLACK;
    return sRimColors[type];
}

// The same colour by type, for whoever has no rim (mega_anim.c).
u16 GetMonotypeRimColorOfType(u32 type)
{
    return type < NUMBER_OF_MON_TYPES ? sRimColors[type] : RGB_BLACK;
}

// One bit (the lowest of its nibble) for each of the word's pixels that is not transparent.
static inline u32 OpaquePixels(u32 word)
{
    word |= word >> 1;
    word |= word >> 2;
    return word & 0x11111111;
}

static u32 ColorDistance(u32 a, u32 b)
{
    s32 r = (s32)(a & 31) - (s32)(b & 31);
    s32 g = (s32)((a >> 5) & 31) - (s32)((b >> 5) & 31);
    s32 bl = (s32)((a >> 10) & 31) - (s32)((b >> 10) & 31);

    return r * r + g * g + bl * bl;
}

// A colour of the palette that the picture does not use. Nearly every back picture has one; the rest give up the
// shade that is closest to another one (weighted by how many pixels have it).
static u32 TakeColor(u32 *pixels, const u16 *palette)
{
    u16 count[16] = {0};
    u32 i, a, b, best = UINT32_MAX, from = 1, to = 2;

    for (i = 0; i < RIM_WORDS; i++)
    {
        for (u32 word = pixels[i]; word != 0; word >>= 4)
            count[word & 0xF]++;
    }
    for (a = 15; a != 0; a--)
    {
        if (count[a] == 0)
            return a;
    }
    for (a = 1; a < 16; a++)
    {
        for (b = 1; b < 16; b++)
        {
            u32 cost = ColorDistance(palette[a], palette[b]) * count[a];

            if (a != b && cost < best)
                best = cost, from = a, to = b;
        }
    }
    for (i = 0; i < RIM_WORDS; i++)
    {
        for (u32 shift = 0; shift < 32; shift += 4)
        {
            if (((pixels[i] >> shift) & 0xF) == from)
                pixels[i] ^= (from ^ to) << shift;
        }
    }
    return from;
}

// Every transparent pixel beside (not diagonally) an opaque one gets the colour. Works a row at a time, eight
// pixels in one word; the rows above and below are read before this pass changes them.
static void DrawRim(u32 *pixels, u32 color)
{
    u32 above[RIM_TILES] = {0}, row[RIM_TILES], below[RIM_TILES];
    u32 x, y;

    for (x = 0; x < RIM_TILES; x++)
        row[x] = OpaquePixels(pixels[RIM_WORD(x, 0)]);

    for (y = 0; y < MON_PIC_HEIGHT; y++)
    {
        for (x = 0; x < RIM_TILES; x++)
            below[x] = y + 1 < MON_PIC_HEIGHT ? OpaquePixels(pixels[RIM_WORD(x, y + 1)]) : 0;

        for (x = 0; x < RIM_TILES; x++)
        {
            u32 opaque = row[x];
            u32 left = (opaque << 4) | (x > 0 ? row[x - 1] >> 28 : 0);
            u32 right = (opaque >> 4) | (x + 1 < RIM_TILES ? row[x + 1] << 28 : 0);
            u32 rim = (left | right | above[x] | below[x]) & ~opaque;
            u32 edge = 0; // the frame's own edge (not the bottom: the text box is there)

            if (y == 0)
                edge = opaque;
            if (x == 0)
                edge |= opaque & 0x00000001;
            if (x == RIM_TILES - 1)
                edge |= opaque & 0x10000000;

            pixels[RIM_WORD(x, y)] = (pixels[RIM_WORD(x, y)] & ~(edge * 0xF)) | ((rim | edge) * color);
        }

        for (x = 0; x < RIM_TILES; x++)
        {
            above[x] = row[x];
            row[x] = below[x];
        }
    }
}

bool32 MonotypeAddRim(enum BattlerId battler, void *pic)
{
    u16 color = GetMonotypeRimColor(battler);
    u32 index;

    if (color == RGB_BLACK)
    {
        MonotypeAuraStart(battler, 0, RGB_BLACK, pic);
        return FALSE;
    }

    index = TakeColor(pic, &gPlttBufferUnfaded[OBJ_PLTT_ID(battler)]);
    DrawRim(pic, index);
    LoadPalette(&color, OBJ_PLTT_ID(battler) + index, PLTT_SIZEOF(1));
    LoadPalette(&color, BG_PLTT_ID(8) + BG_PLTT_ID(battler) + index, PLTT_SIZEOF(1));
    MonotypeAuraStart(battler, index, color, pic); // what the Badges add (aura.c)
    return TRUE;
}
