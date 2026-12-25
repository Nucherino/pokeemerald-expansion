// The colour of the rim round the player's own Pokémon in battle, by the team's type (rim.c): a light, saturated tone
// of the type, brighter than its chip, so that it shows as a glow beside the sprite's black outline and on the grass,
// cave and water backgrounds. Judged by eye on screenshots.
// A type without a row (no type chosen) has no rim.
// Written by hand.

#define RIM_RGB(r, g, b) RGB((r) >> 3, (g) >> 3, (b) >> 3)

static const u16 sRimColors[NUMBER_OF_MON_TYPES] =
{
    [TYPE_NORMAL]   = RIM_RGB(248, 200, 112),
    [TYPE_FIGHTING] = RIM_RGB(248, 72, 48),
    [TYPE_FLYING]   = RIM_RGB(128, 168, 248),
    [TYPE_POISON]   = RIM_RGB(232, 88, 248),
    [TYPE_GROUND]   = RIM_RGB(232, 168, 32),
    [TYPE_ROCK]     = RIM_RGB(248, 208, 72),
    [TYPE_BUG]      = RIM_RGB(160, 224, 0),
    [TYPE_GHOST]    = RIM_RGB(208, 128, 248),
    [TYPE_STEEL]    = RIM_RGB(112, 208, 240),
    [TYPE_FIRE]     = RIM_RGB(248, 152, 16),
    [TYPE_WATER]    = RIM_RGB(40, 176, 248),
    [TYPE_GRASS]    = RIM_RGB(112, 224, 32),
    [TYPE_ELECTRIC] = RIM_RGB(248, 224, 0),
    [TYPE_PSYCHIC]  = RIM_RGB(248, 80, 152),
    [TYPE_ICE]      = RIM_RGB(64, 224, 248),
    [TYPE_DRAGON]   = RIM_RGB(128, 96, 248),
    [TYPE_DARK]     = RIM_RGB(160, 144, 232),
    [TYPE_FAIRY]    = RIM_RGB(248, 128, 208),
};
