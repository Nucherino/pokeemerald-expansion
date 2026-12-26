#include "global.h"
#include "battle.h"
#include "battle_anim.h"
#include "battle_util.h"
#include "decompress.h"
#include "malloc.h"
#include "palette.h"
#include "sound.h"
#include "task.h"
#include "trig.h"
#include "constants/abilities.h"
#include "constants/battle_anim.h"
#include "constants/items.h"
#include "constants/monotype_anim.h"
#include "constants/rgb.h"
#include "constants/songs.h"

// The hack's own battle animation tasks and sprites, called from data/battle_anim_scripts.s.

extern const struct SpriteTemplate gMoonSpriteTemplate;
extern const struct SpriteTemplate gBasicHitSplatSpriteTemplate;

// Takes the moon away. A moon sprite stays until its data[0] is set, and the base only sets it in
// AnimTask_MoonlightEndFade, which also paints the whole field one colour. Moonblast wants the moon gone without that.
void AnimTask_MonotypeEndMoon(u8 taskId)
{
    u32 i;

    for (i = 0; i < MAX_SPRITES; i++)
    {
        if (gSprites[i].inUse && gSprites[i].template == &gMoonSpriteTemplate)
            gSprites[i].data[0] = 1;
    }
    DestroyAnimVisualTask(taskId);
}

// Rock Slide, Rock Tomb and Bite. All three draw with the game's own sprites; nothing here is new art.

static void AnimMonotypeSlideRock(struct Sprite *sprite);
static void AnimMonotypeBoulder(struct Sprite *sprite);
static void AnimMonotypeRockShard(struct Sprite *sprite);
static void AnimMonotypeTombSlab(struct Sprite *sprite);
static void AnimMonotypeJaw(struct Sprite *sprite);

// Rocks go in front of the Pokémon but behind the text box.
#define ROCK_OAM_PRIORITY 1
// Your own Pokémon's feet are behind the text box: what lands on it stops this high, so that it is seen whole.
#define BOULDER_LOWEST_Y  84
#define SLAB_LOWEST_FOOT  108

static const struct SpriteTemplate sSlideRockSpriteTemplate =
{
    .tileTag = ANIM_TAG_ROCKS,
    .paletteTag = ANIM_TAG_ROCKS,
    .oam = &gOamData_AffineNormal_ObjNormal_32x32,
    .anims = sAnims_BasicRock,
    .affineAnims = gAffineAnims_BasicRock,
    .callback = AnimMonotypeSlideRock,
};

static const struct SpriteTemplate sRockShardSpriteTemplate =
{
    .tileTag = ANIM_TAG_ROCKS,
    .paletteTag = ANIM_TAG_ROCKS,
    .oam = &gOamData_AffineOff_ObjNormal_32x32,
    .anims = sAnims_BasicRock,
    .callback = AnimMonotypeRockShard,
};

const struct SpriteTemplate gMonotypeBoulderSpriteTemplate =
{
    .tileTag = ANIM_TAG_REALLY_BIG_ROCK,
    .paletteTag = ANIM_TAG_REALLY_BIG_ROCK,
    .oam = &gOamData_AffineOff_ObjNormal_64x64,
    .callback = AnimMonotypeBoulder,
};

// The stone pillar's four pictures: whole, chipped, broken, rubble. AnimTask_MonotypeLoadTombSlabs loads them.
static const union AnimCmd sAnim_Slab_Whole[] = {ANIMCMD_FRAME(0, 1), ANIMCMD_END};
static const union AnimCmd sAnim_Slab_Chipped[] = {ANIMCMD_FRAME(32, 1), ANIMCMD_END};
static const union AnimCmd sAnim_Slab_Broken[] = {ANIMCMD_FRAME(64, 1), ANIMCMD_END};
static const union AnimCmd sAnim_Slab_Rubble[] = {ANIMCMD_FRAME(96, 1), ANIMCMD_END};

static const union AnimCmd *const sAnims_Slab[] =
{
    sAnim_Slab_Whole,
    sAnim_Slab_Chipped,
    sAnim_Slab_Broken,
    sAnim_Slab_Rubble,
};

const struct SpriteTemplate gMonotypeTombSlabSpriteTemplate =
{
    .tileTag = ANIM_TAG_STONE_PILLAR,
    .paletteTag = ANIM_TAG_STONE_PILLAR,
    .oam = &gOamData_AffineOff_ObjNormal_32x64,
    .anims = sAnims_Slab,
    .callback = AnimMonotypeTombSlab,
};

const struct SpriteTemplate gMonotypeJawSpriteTemplate =
{
    .tileTag = ANIM_TAG_SHARP_TEETH,
    .paletteTag = ANIM_TAG_SHARP_TEETH,
    .oam = &gOamData_AffineNormal_ObjNormal_64x64,
    .affineAnims = gAffineAnims_Bite,
    .callback = AnimMonotypeJaw,
};

// The big rock's picture is olive. These are the small rocks' browns in its colour order (dark to light), so that
// the boulder matches what falls around it.
static const u16 sBoulderPalette[16] =
{
    RGB_BLACK, RGB(4, 0, 1), RGB(4, 0, 1), RGB(9, 3, 1), RGB(9, 3, 1), RGB(15, 6, 1), RGB(15, 6, 1), RGB(18, 10, 3),
    RGB(18, 10, 3), RGB(21, 14, 5), RGB(21, 14, 5), RGB(25, 18, 7), RGB(25, 18, 7), RGB(26, 21, 10), RGB(28, 24, 14), RGB(29, 27, 18),
};

// The small rocks' picture in grays, for the walls' rubble. The palette is the animation's own and goes with it.
static const u16 sGrayRockPalette[16] =
{
    RGB_BLACK, RGB(19, 19, 16), RGB(17, 17, 14), RGB(15, 15, 12), RGB(13, 13, 11), RGB(11, 11, 9), RGB(9, 9, 8), RGB(7, 7, 6),
    RGB(5, 5, 5), RGB(3, 3, 4), RGB(1, 1, 1), RGB(19, 19, 16), RGB(9, 9, 8), RGB_BLACK, RGB_BLACK, RGB_BLACK,
};

// ANIM_TARGET, or ANIM_DEF_PARTNER for a move that hits both foes. FALSE when nobody stands there.
static bool32 GetRockTarget(u32 animBattler, enum BattlerId *battler)
{
    if (animBattler == ANIM_TARGET)
    {
        *battler = gBattleAnimTarget;
        return TRUE;
    }
    *battler = GetPartnerBattler(gBattleAnimTarget);
    return !IsContest() && IsDoubleBattle() && *battler != gBattleAnimAttacker && IsBattlerSpriteVisible(*battler);
}

// A sprite that has nothing to do leaves on the next frame.
static void DropAnimSprite(struct Sprite *sprite)
{
    sprite->invisible = TRUE;
    sprite->callback = DestroyAnimSprite;
}

static void PlaySoundOnTarget(u16 song)
{
    PlaySE12WithPanning(song, BattleAnimAdjustPanning(SOUND_PAN_TARGET));
}

// +1 when the foes are on the screen's left of the user, -1 when they are on its right.
static s32 DirectionToAttacker(void)
{
    return IsOnPlayerSide(gBattleAnimAttacker) ? -1 : 1;
}

// A sprite made from C counts as part of the animation, so that waitforvisualfinish waits for it.
static struct Sprite *CreateRockSprite(const struct SpriteTemplate *template, s32 x, s32 y, u32 subpriority)
{
    u32 spriteId;

    if (!TryLoadSpriteAssets(template))
        return NULL;
    spriteId = CreateSprite(template, x, y, subpriority);
    if (spriteId == MAX_SPRITES)
        return NULL;
    gAnimVisualTaskCount++;
    gSprites[spriteId].oam.priority = ROCK_OAM_PRIORITY;
    return &gSprites[spriteId];
}

static void CreateHitSplat(s32 x, s32 y, u32 size)
{
    struct Sprite *splat = CreateRockSprite(&gBasicHitSplatSpriteTemplate, x, y, 2);

    if (splat == NULL)
        return;
    StartSpriteAffineAnim(splat, size);
    splat->callback = RunStoredCallbackWhenAffineAnimEnds;
    StoreSpriteCallbackInData6(splat, DestroyAnimSprite);
}

#define sTimer      data[0]
#define sLife       data[1]
#define sVelocityX  data[2] // 16ths of a pixel
#define sVelocityY  data[3]
#define sPosX       data[4]
#define sPosY       data[5]

static struct Sprite *CreateRockShard(s32 x, s32 y, s32 velocityX, s32 velocityY, u32 size)
{
    struct Sprite *sprite = CreateRockSprite(&sRockShardSpriteTemplate, x, y, 3);

    if (sprite == NULL)
        return NULL;
    StartSpriteAnim(sprite, size);
    sprite->sLife = 18;
    sprite->sVelocityX = velocityX;
    sprite->sVelocityY = velocityY;
    sprite->sPosX = x * 16;
    sprite->sPosY = y * 16;
    return sprite;
}

static void AnimMonotypeRockShard(struct Sprite *sprite)
{
    sprite->sVelocityY += 7;
    sprite->sPosX += sprite->sVelocityX;
    sprite->sPosY += sprite->sVelocityY;
    sprite->x = sprite->sPosX / 16;
    sprite->y = sprite->sPosY / 16;
    sprite->sTimer++;
    if (sprite->sTimer > sprite->sLife - 6)
        sprite->invisible = sprite->sTimer & 1;
    if (sprite->sTimer >= sprite->sLife)
        DestroyAnimSprite(sprite);
}

#undef sTimer
#undef sLife
#undef sVelocityX
#undef sVelocityY
#undef sPosX
#undef sPosY

#define sTimer      data[0]
#define sDuration   data[1]
#define sStartX     data[2]
#define sStartY     data[3]
#define sEndX       data[4]
#define sEndY       data[5]
#define sSplat      data[6]
#define sLanded     data[7]

#define SLIDE_FALL_FRAMES   13
#define SLIDE_BOUNCE_FRAMES 11

// One rock of the slide: comes down the slope from above, speeds up, hits, hops off.
static void AnimMonotypeSlideRock(struct Sprite *sprite)
{
    s32 t = ++sprite->sTimer;

    if (!sprite->sLanded)
    {
        s32 duration = sprite->sDuration;

        sprite->invisible = FALSE;
        sprite->x = sprite->sStartX + (sprite->sEndX - sprite->sStartX) * t / duration;
        sprite->y = sprite->sStartY + (sprite->sEndY - sprite->sStartY) * t * t / (duration * duration);
        if (t < duration)
            return;
        sprite->sLanded = TRUE;
        sprite->sTimer = 0;
        if (sprite->sSplat)
            CreateHitSplat(sprite->x, sprite->y, 1);
        return;
    }

    // Off to the side the slide was heading, in a small arc.
    sprite->x2 = (sprite->sEndX > sprite->sStartX ? 3 : -3) * t;
    sprite->y2 = (t * t - 8 * t) / 2;
    if (t > SLIDE_BOUNCE_FRAMES - 4)
        sprite->invisible = t & 1;
    if (t >= SLIDE_BOUNCE_FRAMES)
        DestroyAnimSprite(sprite);
}

static void CreateSlideRock(enum BattlerId battler, s32 x, s32 y, u32 size, bool32 splat)
{
    s32 endX = GetBattlerSpriteCoord(battler, BATTLER_COORD_X_2) + x;
    s32 endY = GetBattlerSpriteCoord(battler, BATTLER_COORD_Y_PIC_OFFSET) + y;
    s32 startX = endX + DirectionToAttacker() * 56;
    struct Sprite *sprite = CreateRockSprite(&sSlideRockSpriteTemplate, startX, -20, 3);

    if (sprite == NULL)
        return;
    sprite->invisible = TRUE;
    StartSpriteAnim(sprite, size);
    StartSpriteAffineAnim(sprite, IsOnPlayerSide(gBattleAnimAttacker) ? 1 : 0);
    sprite->sDuration = SLIDE_FALL_FRAMES;
    sprite->sStartX = startX;
    sprite->sStartY = -20;
    sprite->sEndX = endX;
    sprite->sEndY = endY;
    sprite->sSplat = splat;
}

#undef sTimer
#undef sDuration
#undef sStartX
#undef sStartY
#undef sEndX
#undef sEndY
#undef sSplat
#undef sLanded

// The slide: three waves, each thicker than the last. Times in frames; x and y from the middle of the foe.
static const struct
{
    u8 time;
    s8 x;
    s8 y;
    u8 size;
    bool8 splat;
} sSlide[] =
{
    { 0, -18,  16, 1, FALSE},
    { 3,  20,   8, 2, FALSE},
    { 6,   0,  22, 0, TRUE },

    {13,  22,  18, 0, FALSE},
    {15, -24,   4, 2, FALSE},
    {17,   8,  -6, 1, TRUE },
    {19, -10,  24, 0, FALSE},

    {26, -22,  20, 0, FALSE},
    {27,  24,   6, 1, FALSE},
    {29,   2,   2, 0, TRUE },
    {31,  16,  24, 0, FALSE},
    {32, -14, -10, 2, FALSE},
};

// Both foes are showered when the move hits both; the script shakes them.
void AnimTask_MonotypeRockSlide(u8 taskId)
{
    u32 i, side;
    u32 time = gTasks[taskId].data[0]++;

    for (i = 0; i < ARRAY_COUNT(sSlide); i++)
    {
        if (sSlide[i].time != time)
            continue;
        for (side = 0; side < 2; side++)
        {
            enum BattlerId battler;

            if (GetRockTarget(side == 0 ? ANIM_TARGET : ANIM_DEF_PARTNER, &battler))
                CreateSlideRock(battler, sSlide[i].x, sSlide[i].y, sSlide[i].size, sSlide[i].splat);
        }
        PlaySoundOnTarget(SE_M_ROCK_THROW);
    }
    if (time >= sSlide[ARRAY_COUNT(sSlide) - 1].time)
        DestroyAnimVisualTask(taskId);
}

#define sTimer      data[0]
#define sFall       data[1]
#define sHold       data[2]
#define sStartY     data[3]
#define sEndY       data[4]
#define sState      data[5]

// A great rock that drops on a foe, lies there and breaks apart.
// args: battler, y from the middle of the foe, frames to fall, frames it lies there
static void AnimMonotypeBoulder(struct Sprite *sprite)
{
    s32 t;

    if (sprite->sState == 0)
    {
        enum BattlerId battler;

        if (!GetRockTarget(gBattleAnimArgs[0], &battler))
        {
            DropAnimSprite(sprite);
            return;
        }
        sprite->x = GetBattlerSpriteCoord(battler, BATTLER_COORD_X_2);
        sprite->sEndY = min(GetBattlerSpriteCoord(battler, BATTLER_COORD_Y_PIC_OFFSET) + gBattleAnimArgs[1], BOULDER_LOWEST_Y);
        sprite->sFall = gBattleAnimArgs[2];
        sprite->sHold = gBattleAnimArgs[3];
        sprite->sStartY = -34;
        sprite->y = sprite->sStartY;
        sprite->subpriority = 3;
        sprite->oam.priority = ROCK_OAM_PRIORITY;
        sprite->invisible = TRUE;
        sprite->sState = 1;
        return;
    }

    if (sprite->sState == 1)
    {
        // Loaded a frame late, after the palette itself.
        LoadPalette(sBoulderPalette, OBJ_PLTT_ID(sprite->oam.paletteNum), PLTT_SIZE_4BPP);
        sprite->sState = 2;
    }

    t = ++sprite->sTimer;
    sprite->invisible = FALSE;
    if (sprite->sState == 2)
    {
        sprite->y = sprite->sStartY + (sprite->sEndY - sprite->sStartY) * t * t / (sprite->sFall * sprite->sFall);
        if (t >= sprite->sFall)
        {
            sprite->sState = 3;
            sprite->sTimer = 0;
        }
    }
    else if (sprite->sState == 3)
    {
        sprite->y2 = t < 10 ? ((t & 2) ? -3 : 2) : 0;
        if (t >= sprite->sHold)
        {
            static const s8 sShards[][5] = // x, y, velocity x, velocity y (16ths), size
            {
                {-16,   8, -48, -40, 1},
                { 16,   8,  48, -44, 2},
                { -8, -12, -28, -72, 2},
                { 10, -10,  30, -68, 1},
                {-18,  -4, -60, -20, 3},
                { 18,  -2,  60, -24, 3},
                {  0,   0,   6, -80, 0},
            };
            u32 i;

            for (i = 0; i < ARRAY_COUNT(sShards); i++)
                CreateRockShard(sprite->x + sShards[i][0], sprite->y + sShards[i][1], sShards[i][2], sShards[i][3], sShards[i][4]);
            PlaySoundOnTarget(SE_M_ROCK_THROW);
            DestroyAnimSprite(sprite);
        }
    }
}

#undef sTimer
#undef sFall
#undef sHold
#undef sStartY
#undef sEndY
#undef sState

#define sTimer      data[0]
#define sSide       data[1] // -1 left, +1 right
#define sCenterX    data[2]
#define sSlamAt     data[3]
#define sBreakAt    data[4]
#define sState      data[5]

#define SLAB_RISE_STEP      3
#define SLAB_SLAM_FRAMES    5
#define SLAB_OPEN           38 // pixels from the foe's middle to the slab's, when it stands
#define SLAB_SHUT           17 // and when the tomb is shut

#define SLAB_FRAMES         4
#define SLAB_SOURCE_COLUMN  6 // the stone's left edge in the 64 pixel wide picture; it is 32 wide

// The pillar's pictures are 64x64, mostly empty. Cut to 32x64 they take half the sprite memory: whole, they did not
// fit beside four Pokémon in a double battle. Loaded under the pillar's own tag, so the animation frees them.
void AnimTask_MonotypeLoadTombSlabs(u8 taskId)
{
    const struct CompressedSpriteSheet *whole = &gBattleAnimTable[GET_TRUE_SPRITE_INDEX(ANIM_TAG_STONE_PILLAR)].pic;
    struct SpriteSheet narrow = {.size = SLAB_FRAMES * 32 * TILE_SIZE_4BPP, .tag = ANIM_TAG_STONE_PILLAR};
    u8 *from = Alloc(GetDecompressedDataSize(whole->data));
    u8 *to = Alloc(narrow.size);

    if (from != NULL && to != NULL && !IsGfxLoaded(ANIM_TAG_STONE_PILLAR) && StoreGfxTag(ANIM_TAG_STONE_PILLAR))
    {
        u32 frame, y, pair;

        DecompressDataWithHeaderWram(whole->data, from);
        for (frame = 0; frame < SLAB_FRAMES; frame++)
        {
            for (y = 0; y < 64; y++)
            {
                // Two pixels a byte, and the column is even, so bytes are copied whole. Tiles are 8x8, eight of
                // them a row in the source and four in the cut.
                for (pair = 0; pair < 16; pair++)
                {
                    u32 x = SLAB_SOURCE_COLUMN + pair * 2;

                    to[(frame * 32 + y / 8 * 4 + pair / 4) * TILE_SIZE_4BPP + y % 8 * 4 + pair % 4]
                        = from[(frame * 64 + y / 8 * 8 + x / 8) * TILE_SIZE_4BPP + y % 8 * 4 + x % 8 / 2];
                }
            }
        }
        narrow.data = to;
        LoadSpriteSheet(&narrow);
    }
    TRY_FREE_AND_SET_NULL(from);
    TRY_FREE_AND_SET_NULL(to);
    DestroyAnimVisualTask(taskId);
}

// One wall of the tomb. It breaks out of the ground, shuts on the foe and crumbles.
// args: side (-1 left, 1 right), frame it starts to shut, frame it starts to crumble
static void AnimMonotypeTombSlab(struct Sprite *sprite)
{
    s32 t, distance;

    if (sprite->sState == 0)
    {
        sprite->sSide = gBattleAnimArgs[0];
        sprite->sSlamAt = gBattleAnimArgs[1];
        sprite->sBreakAt = gBattleAnimArgs[2];
        sprite->hFlip = sprite->sSide > 0; // the right wall is the left one mirrored
        sprite->sCenterX = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
        // The pillar's foot is at the bottom of its picture: put it at the foe's feet.
        sprite->y = min(GetBattlerSpriteCoordAttr(gBattleAnimTarget, BATTLER_COORD_ATTR_BOTTOM) + 4, SLAB_LOWEST_FOOT) - 32;
        sprite->x = sprite->sCenterX + sprite->sSide * SLAB_OPEN;
        sprite->subpriority = 3;
        sprite->oam.priority = ROCK_OAM_PRIORITY;
        StartSpriteAnim(sprite, 3);
        sprite->sState = 1;
        return;
    }

    t = sprite->sTimer++;
    distance = SLAB_OPEN;
    sprite->x2 = 0;
    if (t < 4 * SLAB_RISE_STEP)
    {
        // Rubble, broken, chipped, whole: the crumbling played backwards is a pillar breaking out of the ground.
        StartSpriteAnim(sprite, 3 - t / SLAB_RISE_STEP);
    }
    else if (t < sprite->sSlamAt)
    {
        StartSpriteAnim(sprite, 0);
        sprite->x2 = (t & 2) ? 1 : -1;
    }
    else if (t < sprite->sSlamAt + SLAB_SLAM_FRAMES)
    {
        s32 step = t - sprite->sSlamAt + 1;

        distance = SLAB_OPEN - (SLAB_OPEN - SLAB_SHUT) * step * step / (SLAB_SLAM_FRAMES * SLAB_SLAM_FRAMES);
        if (step == SLAB_SLAM_FRAMES && sprite->sSide < 0)
        {
            // The walls meet. One of them makes the hit, above the walls so that it is seen.
            s32 x = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);

            CreateHitSplat(x, sprite->y - 20, 1);
            CreateHitSplat(x, sprite->y + 12, 2);
        }
    }
    else if (t < sprite->sBreakAt)
    {
        s32 since = t - sprite->sSlamAt - SLAB_SLAM_FRAMES;

        distance = SLAB_SHUT;
        if (since < 8)
            distance += (since & 2) ? 2 : 0; // the walls jar
    }
    else
    {
        s32 step = (t - sprite->sBreakAt) / 4;

        distance = SLAB_SHUT + (t - sprite->sBreakAt) / 2;
        if (step >= 3)
        {
            sprite->invisible = t & 1;
            step = 3;
        }
        else
        {
            step++;
        }
        StartSpriteAnim(sprite, step);
        if (t == sprite->sBreakAt)
        {
            s32 x = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2) + sprite->sSide * SLAB_SHUT;

            struct Sprite *shard = CreateRockShard(x, sprite->y - 20, sprite->sSide * 40, -56, 2);

            CreateRockShard(x, sprite->y - 4, sprite->sSide * 56, -36, 3);
            CreateRockShard(x, sprite->y + 10, sprite->sSide * 28, -28, 3);
            if (shard != NULL)
                LoadPalette(sGrayRockPalette, OBJ_PLTT_ID(shard->oam.paletteNum), PLTT_SIZE_4BPP);
        }
        if (t >= sprite->sBreakAt + 18)
        {
            DestroyAnimSprite(sprite);
            return;
        }
    }
    sprite->x = sprite->sCenterX + sprite->sSide * distance;
}

#undef sTimer
#undef sSide
#undef sCenterX
#undef sSlamAt
#undef sBreakAt
#undef sState

#define sTimer      data[0]
#define sSide       data[1] // -1 the upper jaw, +1 the lower
#define sState      data[2]

#define JAW_GAPE_FRAMES     3
#define JAW_SNAP_FRAMES     4
#define JAW_GRIP_FRAMES     8
#define JAW_OPEN_FRAMES     5
#define JAW_GAPE            36
#define JAW_SHUT            10

// One jaw of the bite: hangs wide open, snaps shut, grips and lets go.
// args: side (-1 upper, 1 lower)
static void AnimMonotypeJaw(struct Sprite *sprite)
{
    s32 t, gap;

    if (sprite->sState == 0)
    {
        sprite->sSide = gBattleAnimArgs[0];
        sprite->x = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
        sprite->y = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET);
        sprite->y2 = sprite->sSide * JAW_GAPE;
        sprite->oam.priority = ROCK_OAM_PRIORITY;
        StartSpriteAffineAnim(sprite, sprite->sSide < 0 ? 0 : 4);
        sprite->sState = 1;
        return;
    }

    t = sprite->sTimer++;
    if (t < JAW_GAPE_FRAMES)
    {
        gap = JAW_GAPE + t; // drawing back
    }
    else if (t < JAW_GAPE_FRAMES + JAW_SNAP_FRAMES)
    {
        s32 step = t - JAW_GAPE_FRAMES + 1;

        gap = JAW_GAPE + JAW_GAPE_FRAMES - (JAW_GAPE + JAW_GAPE_FRAMES - JAW_SHUT) * step * step / (JAW_SNAP_FRAMES * JAW_SNAP_FRAMES);
    }
    else if (t < JAW_GAPE_FRAMES + JAW_SNAP_FRAMES + JAW_GRIP_FRAMES)
    {
        gap = JAW_SHUT;
        sprite->x2 = (t & 2) ? 3 : -3; // worrying it, together with the foe
    }
    else
    {
        s32 step = t - JAW_GAPE_FRAMES - JAW_SNAP_FRAMES - JAW_GRIP_FRAMES + 1;

        gap = JAW_SHUT + 4 * step;
        sprite->x2 = 0;
        if (step > 2)
            sprite->invisible = step & 1;
        if (step >= JAW_OPEN_FRAMES)
        {
            DestroySpriteAndMatrix(sprite);
            return;
        }
    }
    sprite->y2 = sprite->sSide * gap;
}

#undef sTimer
#undef sSide
#undef sState

static const union AffineAnimCmd sAffineAnim_Squeeze[] = // thinner and taller
{
    AFFINEANIMCMD_FRAME(28, -8, 0, 4),
    AFFINEANIMCMD_FRAME(0, 0, 0, 6),
    AFFINEANIMCMD_FRAME(-28, 8, 0, 4),
    AFFINEANIMCMD_END,
};

static const union AffineAnimCmd sAffineAnim_Flatten[] = // wider and shorter
{
    AFFINEANIMCMD_FRAME(-16, 40, 0, 3),
    AFFINEANIMCMD_FRAME(0, 0, 0, 14),
    AFFINEANIMCMD_FRAME(8, -20, 0, 6),
    AFFINEANIMCMD_END,
};

static void AnimTask_MonotypeSquashStep(u8 taskId)
{
    if (!RunAffineAnimFromTaskData(&gTasks[taskId]))
        DestroyAnimVisualTask(taskId);
}

// Presses a foe out of shape for a moment. args: battler (ANIM_TARGET or ANIM_DEF_PARTNER), 0 squeeze from the
// sides or 1 flatten from above
void AnimTask_MonotypeSquashMon(u8 taskId)
{
    enum BattlerId battler;

    if (!GetRockTarget(gBattleAnimArgs[0], &battler) || GetAnimBattlerSpriteId(gBattleAnimArgs[0]) == SPRITE_NONE)
    {
        DestroyAnimVisualTask(taskId);
        return;
    }
    PrepareAffineAnimInTaskData(&gTasks[taskId], GetAnimBattlerSpriteId(gBattleAnimArgs[0]),
                                gBattleAnimArgs[1] == 0 ? sAffineAnim_Squeeze : sAffineAnim_Flatten);
    gTasks[taskId].func = AnimTask_MonotypeSquashStep;
}

// Contact and slash moves

// Take Down, Aerial Ace, Night Slash, Air Slash, Brick Break and Acrobatics. The game's own pictures, recoloured
// and scaled here; the battlers are moved, flashed and squeezed. No new art.

// A battler's way through a move: each step goes from where the last one ended to (x, y) in so many frames,
// shaking sideways by `shake` pixels. For the user, x counts in 64ths of the way to the target; for the target, x is
// pixels away from the user. A back sprite never goes up: its cut edge would show.
struct MonotypeMonKey
{
    u8 frames;
    s8 x;
    s8 y;
    u8 shake;
};

static const struct MonotypeMonKey sTakeDownUser[] =
{
    { 8, -13,  0, 0}, // draws back
    { 9, -14,  0, 2}, // and trembles
    { 5,  64,  0, 0}, // the charge
    { 6,  64,  0, 0},
    { 8,  20, -12, 0}, // thrown back by its own blow
    { 4,  18,  0, 4},
    { 8,  18,  0, 1},
    { 8,   0,  0, 0},
    {0},
};
static const struct MonotypeMonKey sTakeDownFoe[] =
{
    {22,  0,  0, 0},
    { 3, 24, -8, 0},
    { 5, 26, -6, 5},
    { 6, 20,  0, 4},
    { 8, 16,  0, 2},
    {10,  0,  0, 0},
    {0},
};
static const struct MonotypeMonKey sNightSlashFoe[] =
{
    { 9,  0,  0, 0},
    {10,  0,  0, 3}, // first claws
    {10,  0,  0, 3}, // second
    { 9,  0,  0, 0}, // nothing moves before the cuts open
    { 3, 18, -6, 0},
    { 8, 18, -4, 5},
    { 8, 10,  0, 2},
    { 8,  0,  0, 0},
    {0},
};
static const struct MonotypeMonKey sAirSlashFoe[] =
{
    {18,  0,  0, 0},
    { 2,  7,  0, 0},
    { 6,  4,  0, 2},
    { 2, 12,  0, 0},
    { 6,  9,  0, 3},
    { 3, 24, -6, 0},
    { 7, 24, -4, 5},
    { 8, 14,  0, 2},
    { 8,  0,  0, 0},
    {0},
};
static const struct MonotypeMonKey sAerialAceUserOut[] =
{
    { 2, -8,  0, 0},
    { 4, 56,  0, 0},
    {0},
};
static const struct MonotypeMonKey sAerialAceUserBack[] =
{
    { 1, 32,  0, 0},
    { 5,  0,  0, 0},
    {0},
};
static const struct MonotypeMonKey sAerialAceFoe[] =
{
    {10,  0,  0, 0},
    { 3,  4, 10, 0}, // cut down
    { 4,  4,  8, 3},
    { 3, 14, -16, 0}, // and thrown up by the way back
    { 7, 16, -12, 4},
    { 6, 10,  4, 2},
    { 6,  0,  0, 0},
    {0},
};
static const struct MonotypeMonKey sAcrobaticsFoe[] =
{
    {23,  0,   0, 0},
    { 2,  8,  -8, 0}, // hit from below
    { 8,  2,   0, 2},
    { 2, -12,  4, 0}, // from beyond
    { 8, -3,   0, 2},
    { 2, 10,   6, 0}, // from above the user's side
    {11,  0,   0, 2},
    { 3,  0,  12, 0}, // and the drop
    { 9,  0,  10, 5},
    { 4,  0,  -4, 0},
    { 6,  0,   0, 0},
    {0},
};
static const struct MonotypeMonKey sBrickBreakFoe[] =
{
    { 5,  0,  0, 0},
    { 2, 10,  0, 0}, // first jab
    { 7,  0,  0, 0},
    { 2, 12,  0, 0}, // second
    { 6,  0,  0, 0},
    {22,  0,  0, 0}, // the hand is up
    { 2,  0, 12, 0},
    {10,  0, 10, 5},
    { 6,  4,  4, 2},
    { 8,  0,  0, 0},
    {0},
};

static const struct MonotypeMonKey *const sMonPaths[] =
{
    [MONO_TAKE_DOWN_USER]       = sTakeDownUser,
    [MONO_TAKE_DOWN_FOE]        = sTakeDownFoe,
    [MONO_NIGHT_SLASH_FOE]      = sNightSlashFoe,
    [MONO_AIR_SLASH_FOE]        = sAirSlashFoe,
    [MONO_AERIAL_ACE_USER_OUT]  = sAerialAceUserOut,
    [MONO_AERIAL_ACE_USER_BACK] = sAerialAceUserBack,
    [MONO_AERIAL_ACE_FOE]       = sAerialAceFoe,
    [MONO_ACROBATICS_FOE]       = sAcrobaticsFoe,
    [MONO_BRICK_BREAK_FOE]      = sBrickBreakFoe,
};

#define tBattler data[1]
#define tKey     data[2]
#define tFrame   data[3]
#define tFromX   data[4]
#define tFromY   data[5]
#define tSprite  data[6]
#define tPathLo  data[7]
#define tPathHi  data[8]

// How far the user goes to touch the target.
static void GetReach(s32 *reachX, s32 *reachY)
{
    s32 x = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2) - GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2);
    s32 y = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET) - GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET);

    // A front sprite comes down on its target: further would hide it.
    if (IsOnPlayerSide(gBattleAnimAttacker))
        x = min(x - 20, 86);
    else
        x = max(x + 32, -72);
    *reachX = x;
    *reachY = y > 0 ? y * 2 / 3 : 0;
}

static void AnimTask_MonotypeMoveMonStep(u8 taskId)
{
    s16 *data = gTasks[taskId].data;
    const struct MonotypeMonKey *key = (const struct MonotypeMonKey *)LoadPointerFromVars(tPathLo, tPathHi) + tKey;
    struct Sprite *sprite = &gSprites[tSprite];
    enum BattlerId battler = tBattler == ANIM_ATTACKER ? gBattleAnimAttacker : gBattleAnimTarget;
    s32 toX, toY, x, y;

    if (key->frames == 0)
    {
        sprite->x2 = 0;
        sprite->y2 = 0;
        DestroyAnimVisualTask(taskId);
        return;
    }
    if (tBattler == ANIM_ATTACKER)
    {
        s32 reachX, reachY;

        GetReach(&reachX, &reachY);
        toX = reachX * key->x / 64;
        toY = (key->x > 0 ? reachY * key->x / 64 : 0) + key->y;
    }
    else
    {
        toX = -DirectionToAttacker() * key->x;
        toY = key->y;
    }
    if (IsOnPlayerSide(battler) && toY < 0)
        toY = 0;

    tFrame++;
    x = tFromX + (toX - tFromX) * tFrame / key->frames;
    y = tFromY + (toY - tFromY) * tFrame / key->frames;
    if (key->shake)
        x += (tFrame & 2) ? key->shake : -key->shake;
    sprite->x2 = x;
    sprite->y2 = y;
    if (tFrame >= key->frames)
    {
        tFromX = toX;
        tFromY = toY;
        tFrame = 0;
        tKey++;
    }
}

static void StartMonPath(u8 taskId, const struct MonotypeMonKey *path)
{
    s16 *data = gTasks[taskId].data;

    tBattler = gBattleAnimArgs[0];
    StorePointerInVars(&tPathLo, &tPathHi, path);
    tSprite = GetAnimBattlerSpriteId(gBattleAnimArgs[0]);
    if (tSprite == SPRITE_NONE) // nobody drawn there, as in a contest
    {
        DestroyAnimVisualTask(taskId);
        return;
    }
    tKey = 0;
    tFrame = 0;
    tFromX = gSprites[tSprite].x2;
    tFromY = gSprites[tSprite].y2;
    gTasks[taskId].func = AnimTask_MonotypeMoveMonStep;
}

// args: ANIM_ATTACKER or ANIM_TARGET, one of the paths above
void AnimTask_MonotypeMoveMon(u8 taskId)
{
    StartMonPath(taskId, sMonPaths[gBattleAnimArgs[1]]);
}

#undef tPathLo
#undef tPathHi
#undef tBattler
#undef tKey
#undef tFrame
#undef tFromX
#undef tFromY

#define tTimer   data[0]
#define tFrames  data[1]
#define tTurns   data[2]
#define tHop     data[3]

// The user turns on its own axis, as a dancer does; a front sprite also hops. The sprite is narrowed and mirrored,
// never tipped, so that a back sprite's cut edge stays where it is.
static void AnimTask_MonotypeTwirlStep(u8 taskId)
{
    s16 *data = gTasks[taskId].data;
    s32 cosine;

    tTimer++;
    if (tTimer >= tFrames)
    {
        ResetSpriteRotScale(tSprite);
        gSprites[tSprite].y2 = 0;
        DestroyAnimVisualTask(taskId);
        return;
    }
    cosine = Cos((tTimer * 256 * tTurns / tFrames) & 0xFF, 256);
    if (cosine >= 0 && cosine < 40)
        cosine = 40;
    else if (cosine < 0 && cosine > -40)
        cosine = -40;
    SetSpriteRotScale(tSprite, 0x10000 / cosine, 0x100, 0);
    if (!IsOnPlayerSide(gBattleAnimAttacker))
        gSprites[tSprite].y2 = -Sin(tTimer * 128 / tFrames, tHop);
}

// args: frames, turns, height of the hop
void AnimTask_MonotypeTwirl(u8 taskId)
{
    s16 *data = gTasks[taskId].data;

    tTimer = 0;
    tFrames = gBattleAnimArgs[0];
    tTurns = gBattleAnimArgs[1];
    tHop = gBattleAnimArgs[2];
    tSprite = GetAnimBattlerSpriteId(ANIM_ATTACKER);
    if (tSprite == SPRITE_NONE)
    {
        DestroyAnimVisualTask(taskId);
        return;
    }
    PrepareBattlerSpriteForRotScale(tSprite, ST_OAM_OBJ_NORMAL);
    gTasks[taskId].func = AnimTask_MonotypeTwirlStep;
}

#undef tTimer
#undef tFrames
#undef tTurns
#undef tHop
#undef tSprite

// Pictures: cut here out of the game's sheets by frame.
static const union AnimCmd sAnim_MonoStill[] = {ANIMCMD_FRAME(0, 1), ANIMCMD_END};
static const union AnimCmd *const sAnims_MonoStill[] = {sAnim_MonoStill};
// The long line at the foot of the speed lines' picture.
static const struct OamData sOamMonoLine = {.shape = SPRITE_SHAPE(32x8), .size = SPRITE_SIZE(32x8)};
static const union AnimCmd sAnim_MonoLine[] = {ANIMCMD_FRAME(12, 1), ANIMCMD_END};
static const union AnimCmd *const sAnims_MonoLine[] = {sAnim_MonoLine};

// Claws and the big slash: four pictures of 32x32, from a spark to the whole cut.
static const union AnimCmd sAnim_MonoClaw[] =
{
    ANIMCMD_FRAME(16, 2),
    ANIMCMD_FRAME(32, 2),
    ANIMCMD_FRAME(48, 9),
    ANIMCMD_END,
};
static const union AnimCmd *const sAnims_MonoClaw[] = {sAnim_MonoClaw};

static const union AnimCmd sAnim_MonoSlash[] =
{
    ANIMCMD_FRAME(16, 3),
    ANIMCMD_FRAME(32, 6),
    ANIMCMD_FRAME(48, 5),
    ANIMCMD_END,
};
static const union AnimCmd *const sAnims_MonoSlash[] = {sAnim_MonoSlash};

static const union AnimCmd sAnim_MonoPuff[] =
{
    ANIMCMD_FRAME(4, 4),
    ANIMCMD_FRAME(8, 6),
    ANIMCMD_FRAME(4, 4),
    ANIMCMD_FRAME(0, 8),
    ANIMCMD_END,
};
static const union AnimCmd *const sAnims_MonoPuff[] = {sAnim_MonoPuff};

static void AnimMonotypeParticle(struct Sprite *sprite);
static void AnimMonotypeBlade(struct Sprite *sprite);
static void AnimMonotypeSwoop(struct Sprite *sprite);
static void AnimMonotypeChop(struct Sprite *sprite);

#define MONO_TEMPLATE(name, tag, oamData, animTable, func)  \
    static const struct SpriteTemplate name =               \
    {                                                       \
        .tileTag = tag,                                     \
        .paletteTag = tag,                                  \
        .oam = &oamData,                                    \
        .anims = animTable,                                 \
        .callback = func,                                   \
    }

MONO_TEMPLATE(sNightClawTemplate, ANIM_TAG_CLAW_SLASH_2, gOamData_AffineDouble_ObjNormal_32x32, sAnims_MonoClaw, AnimMonotypeParticle);
MONO_TEMPLATE(sAceSlashTemplate, ANIM_TAG_SLASH, gOamData_AffineDouble_ObjNormal_32x32, sAnims_MonoSlash, AnimMonotypeParticle);
MONO_TEMPLATE(sStreakTemplate, ANIM_TAG_WHITE_STREAK, sOamMonoLine, sAnims_MonoLine, AnimMonotypeParticle);
MONO_TEMPLATE(sPuffTemplate, ANIM_TAG_SPEED_DUST, gOamData_AffineOff_ObjNormal_16x16, sAnims_MonoPuff, AnimMonotypeParticle);
MONO_TEMPLATE(sFeatherTemplate, ANIM_TAG_WHITE_FEATHER, gOamData_AffineOff_ObjNormal_32x32, sAnims_MonoStill, AnimMonotypeParticle);
MONO_TEMPLATE(sBladeGhostTemplate, ANIM_TAG_PSYCHO_CUT, gOamData_AffineDouble_ObjNormal_32x32, sAnims_MonoStill, AnimMonotypeParticle);

const struct SpriteTemplate gMonotypeBladeSpriteTemplate =
{
    .tileTag = ANIM_TAG_PSYCHO_CUT,
    .paletteTag = ANIM_TAG_PSYCHO_CUT,
    .oam = &gOamData_AffineDouble_ObjNormal_32x32,
    .anims = sAnims_MonoStill,
    .callback = AnimMonotypeBlade,
};

const struct SpriteTemplate gMonotypeSwoopSpriteTemplate =
{
    .tileTag = ANIM_TAG_PSYCHO_CUT,
    .paletteTag = ANIM_TAG_PSYCHO_CUT,
    .oam = &gOamData_AffineDouble_ObjNormal_32x32,
    .anims = sAnims_MonoStill,
    .callback = AnimMonotypeSwoop,
};

const struct SpriteTemplate gMonotypeChopSpriteTemplate =
{
    .tileTag = ANIM_TAG_CHOP,
    .paletteTag = ANIM_TAG_CHOP,
    .oam = &gOamData_AffineDouble_ObjNormal_32x32,
    .anims = sAnims_MonoStill,
    .callback = AnimMonotypeChop,
};

// The claws black with a violet edge (the picture's own colours are fire's).
static const u16 sNightClawPalette[16] =
{
    RGB_BLACK, RGB_BLACK, RGB_BLACK, RGB(27, 12, 31), RGB(20, 3, 27), RGB(11, 0, 17), RGB(1, 0, 2), RGB_BLACK,
    RGB(31, 27, 31),
};
// The wind blade, white with a pale blue back.
static const u16 sWindPalette[16] = {RGB_BLACK, RGB(31, 31, 31), RGB(20, 28, 31), RGB(9, 18, 30)};
// Aerial Ace's cut: white in the middle, sky blue outside.
static const u16 sAceSlashPalette[16] =
{
    RGB_BLACK, RGB(31, 31, 31), RGB(31, 31, 31), RGB(31, 31, 31), RGB(29, 31, 31), RGB(27, 31, 31), RGB(23, 30, 31),
    RGB(17, 27, 31), RGB(12, 23, 31), RGB(8, 18, 31), RGB(6, 14, 29), RGB(4, 10, 26), RGB(3, 7, 20),
};
// The chopping hand, the colour of the Fighting type.
static const u16 sChopPalette[16] = {RGB_BLACK, RGB_BLACK, RGB(23, 7, 3), RGB(31, 29, 24)};
// The small rocks' picture as broken brick.
static const u16 sBrickPalette[16] =
{
    RGB_BLACK, RGB(31, 24, 18), RGB(30, 20, 13), RGB(29, 17, 10), RGB(27, 14, 8), RGB(25, 12, 6), RGB(22, 9, 5),
    RGB(19, 7, 4), RGB(16, 5, 3), RGB(12, 3, 2), RGB(8, 2, 1),
};

#define sTimer      data[0]
#define sLife       data[1]
#define sVelocityX  data[2] // 16ths of a pixel
#define sVelocityY  data[3]
#define sPosX       data[4]
#define sPosY       data[5]
#define sGravity    data[6]

// Flies, maybe falls, flickers out.
static void AnimMonotypeParticle(struct Sprite *sprite)
{
    sprite->sVelocityY += sprite->sGravity;
    sprite->sPosX += sprite->sVelocityX;
    sprite->sPosY += sprite->sVelocityY;
    sprite->x = sprite->sPosX / 16;
    sprite->y = sprite->sPosY / 16;
    sprite->sTimer++;
    if (sprite->sTimer > sprite->sLife - 5)
        sprite->invisible = sprite->sTimer & 1;
    if (sprite->sTimer >= sprite->sLife)
        DestroyAnimSprite(sprite);
}

static struct Sprite *CreateParticle(const struct SpriteTemplate *template, s32 x, s32 y, s32 velocityX, s32 velocityY,
                                     s32 gravity, u32 life)
{
    struct Sprite *sprite = CreateRockSprite(template, x, y, 2);

    if (sprite == NULL)
        return NULL;
    sprite->sLife = life;
    sprite->sVelocityX = velocityX;
    sprite->sVelocityY = velocityY;
    sprite->sGravity = gravity;
    sprite->sPosX = x * 16;
    sprite->sPosY = y * 16;
    return sprite;
}

static void Recolor(struct Sprite *sprite, const u16 *palette)
{
    LoadPalette(palette, OBJ_PLTT_ID(sprite->oam.paletteNum), PLTT_SIZE_4BPP);
}

// Size in percent and a turn in 256ths of a circle; a negative width mirrors the picture.
static void SizeAndTurn(struct Sprite *sprite, s32 widthPercent, s32 heightPercent, u32 turn)
{
    TrySetSpriteRotScale(sprite, TRUE, 0x100 * 100 / widthPercent, 0x100 * 100 / heightPercent, (turn & 0xFF) << 8);
}

#undef sTimer
#undef sLife
#undef sVelocityX
#undef sVelocityY
#undef sPosX
#undef sPosY
#undef sGravity

static void GetTargetMiddle(s32 *x, s32 *y)
{
    *x = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
    *y = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET);
    // Your own Pokémon's feet are behind the text box: what strikes it strikes higher.
    if (IsOnPlayerSide(gBattleAnimTarget))
        *y -= 10;
}

// Night Slash: three claws at once, side by side, raked across the target.
// args: 0 from the upper right to the lower left, 1 the other way
void AnimTask_MonotypeNightClaws(u8 taskId)
{
    s32 x, y, i;
    s32 side = gBattleAnimArgs[0] ? -1 : 1;

    GetTargetMiddle(&x, &y);
    for (i = -1; i <= 1; i++)
    {
        struct Sprite *sprite = CreateParticle(&sNightClawTemplate, x + side * (10 + i * 13), y - 10 + i * 9,
                                               -side * 24, 24, 0, i == 0 ? 17 : 15);

        if (sprite == NULL)
            continue;
        Recolor(sprite, sNightClawPalette);
        SizeAndTurn(sprite, side * (i == 0 ? 165 : 135), i == 0 ? 190 : 155, side > 0 ? 224 : 32);
    }
    DestroyAnimVisualTask(taskId);
}

// Air Slash: one blade of wind, from the user into the target. It leaves copies behind and cuts where it lands.
// args: y from the middle of the target, size in percent, frames of flight
#define sTimer      data[0]
#define sDuration   data[1]
#define sStartX     data[2]
#define sStartY     data[3]
#define sEndX       data[4]
#define sEndY       data[5]
#define sSize       data[6]
#define sTurn       data[7]

static void AnimMonotypeBlade(struct Sprite *sprite)
{
    s32 t;

    if (sprite->sDuration == 0)
    {
        sprite->sSize = gBattleAnimArgs[1];
        sprite->sDuration = gBattleAnimArgs[2];
        sprite->sStartX = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2) - DirectionToAttacker() * 20;
        sprite->sStartY = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET) - 8;
        sprite->sEndX = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
        sprite->sEndY = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET) + gBattleAnimArgs[0];
        // The crescent's picture bulges upwards: turn the bulge the way it flies.
        sprite->sTurn = IsOnPlayerSide(gBattleAnimAttacker) ? 208 : 80;
        sprite->x = sprite->sStartX;
        sprite->y = sprite->sStartY;
        sprite->oam.priority = ROCK_OAM_PRIORITY;
        sprite->subpriority = 2;
        Recolor(sprite, sWindPalette);
        SizeAndTurn(sprite, sprite->sSize, sprite->sSize, sprite->sTurn);
        return;
    }

    t = ++sprite->sTimer;
    sprite->x = sprite->sStartX + (sprite->sEndX - sprite->sStartX) * t / sprite->sDuration;
    sprite->y = sprite->sStartY + (sprite->sEndY - sprite->sStartY) * t / sprite->sDuration;
    if ((t & 1) == 0 && t < sprite->sDuration)
    {
        struct Sprite *ghost = CreateParticle(&sBladeGhostTemplate, sprite->x, sprite->y, 0, 0, 0, 7);

        if (ghost != NULL)
        {
            ghost->subpriority = 3;
            SizeAndTurn(ghost, sprite->sSize * 3 / 4, sprite->sSize / 2, sprite->sTurn);
        }
    }
    if (t >= sprite->sDuration)
    {
        CreateHitSplat(sprite->x, sprite->y, sprite->sSize > 170 ? 0 : 2);
        DestroyAnimSprite(sprite);
    }
}

#undef sTimer
#undef sDuration
#undef sStartX
#undef sStartY
#undef sEndX
#undef sEndY
#undef sSize
#undef sTurn

// Aerial Ace: one great cut, down (0) or back up (1): the two make a V with the target in it.
void AnimTask_MonotypeAceSlash(u8 taskId)
{
    s32 x, y, direction;
    struct Sprite *sprite;
    bool32 up = gBattleAnimArgs[0];

    GetTargetMiddle(&x, &y);
    direction = -DirectionToAttacker(); // the way the user flies
    sprite = CreateParticle(&sAceSlashTemplate, x + direction * (up ? 10 : -14), y + (up ? -2 : -6),
                            direction * 48, up ? -48 : 48, 0, 16);
    if (sprite != NULL)
    {
        Recolor(sprite, sAceSlashPalette);
        // The picture's cut runs from the upper right to the lower left.
        SizeAndTurn(sprite, (up == (direction > 0)) ? 200 : -200, 200, 0);
    }
    DestroyAnimVisualTask(taskId);
}

// Speed lines across the field, the way the user flies.
void AnimTask_MonotypeSpeedLines(u8 taskId)
{
    static const u8 sHeights[] = {24, 76, 44, 96, 12, 60, 88, 32};
    s32 time = gTasks[taskId].data[0]++;

    if (time == 0)
        gTasks[taskId].data[1] = gBattleAnimArgs[0];
    if ((time & 1) == 0)
    {
        s32 direction = -DirectionToAttacker();

        CreateParticle(&sStreakTemplate, direction > 0 ? -16 : 256, sHeights[(time / 2) % ARRAY_COUNT(sHeights)],
                       direction * 22 * 16, 0, 0, 16);
    }
    if (time >= gTasks[taskId].data[1])
        DestroyAnimVisualTask(taskId);
}

// Feathers knocked loose round the target.
void AnimTask_MonotypeFeathers(u8 taskId)
{
    static const s8 sFeathers[][2] = {{-58, -34}, {50, -52}, {-30, -64}, {62, -14}};
    s32 x, y;
    u32 i;

    GetTargetMiddle(&x, &y);
    for (i = 0; i < ARRAY_COUNT(sFeathers); i++)
    {
        struct Sprite *sprite = CreateParticle(&sFeatherTemplate, x, y, sFeathers[i][0], sFeathers[i][1], 4, 13);

        if (sprite != NULL)
            sprite->hFlip = sFeathers[i][0] < 0;
    }
    DestroyAnimVisualTask(taskId);
}

// Dust kicked up at a battler's feet. args: ANIM_ATTACKER or ANIM_TARGET
void AnimTask_MonotypeDust(u8 taskId)
{
    enum BattlerId battler = gBattleAnimArgs[0] == ANIM_ATTACKER ? gBattleAnimAttacker : gBattleAnimTarget;
    s32 x = GetBattlerSpriteCoord(battler, BATTLER_COORD_X_2);
    s32 y = min(GetBattlerSpriteCoordAttr(battler, BATTLER_COORD_ATTR_BOTTOM), 104);
    s32 i;

    for (i = -3; i <= 3; i++)
    {
        if (i != 0)
            CreateParticle(&sPuffTemplate, x + i * 8, y - 2 * (i & 1), i * 20, -10 - (i & 1) * 8, 1, 20);
    }
    DestroyAnimVisualTask(taskId);
}

// Acrobatics: a spinning blade of air that loops round and strikes, leaving puffs along its curve.
// args: which loop
#define sTimer      data[0]
#define sPath       data[1]
#define sState      data[2]

#define SWOOP_FRAMES 10

static void AnimMonotypeSwoop(struct Sprite *sprite)
{
    // From, round, to: pixels from the middle of the target, x counted away from the user.
    static const s8 sLoops[][6] =
    {
        {-96,  30,  -20,  70,   -8,  12},
        { 60, -10,   40, -74,    8,  -6},
        {-90, -20,  -10, -80,  -10,  -4},
        { -8, -90,   56, -76,    0,   4},
    };
    const s8 *loop;
    s32 x, y, away, t, u, v;

    if (sprite->sState == 0)
    {
        sprite->sPath = gBattleAnimArgs[0];
        sprite->sState = 1;
        sprite->oam.priority = ROCK_OAM_PRIORITY;
        sprite->subpriority = 2;
        sprite->invisible = TRUE;
        return;
    }
    loop = sLoops[sprite->sPath];
    GetTargetMiddle(&x, &y);
    away = -DirectionToAttacker();
    t = ++sprite->sTimer;
    u = t * 256 / SWOOP_FRAMES;
    v = 256 - u;
    sprite->x = x + away * ((v * v * loop[0] + 2 * u * v * loop[2] + u * u * loop[4]) >> 16);
    sprite->y = y + ((v * v * loop[1] + 2 * u * v * loop[3] + u * u * loop[5]) >> 16);
    sprite->invisible = FALSE;
    Recolor(sprite, sWindPalette);
    SizeAndTurn(sprite, sprite->sPath == 3 ? 190 : 135, sprite->sPath == 3 ? 190 : 135, t * 40);
    if (t < SWOOP_FRAMES)
    {
        struct Sprite *puff = CreateParticle(&sPuffTemplate, sprite->x, sprite->y, 0, 0, 0, 9);

        if (puff != NULL)
            puff->subpriority = 3;
    }
    else
    {
        CreateHitSplat(sprite->x, sprite->y, sprite->sPath == 3 ? 0 : 1);
        PlaySoundOnTarget(sprite->sPath == 3 ? SE_M_MEGA_KICK2 : SE_M_DOUBLE_SLAP);
        DestroyAnimSprite(sprite);
    }
}

#undef sTimer
#undef sPath
#undef sState

// Brick Break: a great hand is raised over the target, shakes there, and comes down.
// args: frames it is held, frames it stays on the target
#define sTimer      data[0]
#define sHold       data[1]
#define sStay       data[2]
#define sTopY       data[3]
#define sHitY       data[4]

#define CHOP_FALL_FRAMES 4

static void AnimMonotypeChop(struct Sprite *sprite)
{
    s32 t, x, y, direction;

    if (sprite->sHold == 0)
    {
        sprite->sHold = gBattleAnimArgs[0];
        sprite->sStay = gBattleAnimArgs[1];
        GetTargetMiddle(&x, &y);
        direction = -DirectionToAttacker();
        sprite->x = x - direction * 6;
        sprite->sTopY = max(y - 44, 30);
        sprite->sHitY = y - 6;
        sprite->y = sprite->sTopY;
        sprite->oam.priority = ROCK_OAM_PRIORITY;
        sprite->subpriority = 2;
        Recolor(sprite, sChopPalette);
        SizeAndTurn(sprite, direction * 110, 110, 0);
        return;
    }

    direction = -DirectionToAttacker();
    t = ++sprite->sTimer;
    if (t <= sprite->sHold)
    {
        // Grows while it is raised, then trembles.
        s32 size = t < 12 ? 110 + t * 8 : 200;

        SizeAndTurn(sprite, direction * size, size, direction * (t < 12 ? -t * 3 : -36));
        sprite->x2 = t > 12 ? ((t & 2) ? 1 : -1) : 0;
    }
    else if (t <= sprite->sHold + CHOP_FALL_FRAMES)
    {
        s32 step = t - sprite->sHold;

        sprite->x2 = 0;
        sprite->y = sprite->sTopY + (sprite->sHitY - sprite->sTopY) * step * step / (CHOP_FALL_FRAMES * CHOP_FALL_FRAMES);
        SizeAndTurn(sprite, direction * 200, 200, direction * (-36 + step * 12));
    }
    else
    {
        sprite->sTimer = t;
        if (t > sprite->sHold + CHOP_FALL_FRAMES + sprite->sStay - 6)
            sprite->invisible = t & 1;
        if (t >= sprite->sHold + CHOP_FALL_FRAMES + sprite->sStay)
            DestroyAnimSprite(sprite);
    }
}

#undef sTimer
#undef sHold
#undef sStay
#undef sTopY
#undef sHitY

// Broken brick bursts out of the target.
void AnimTask_MonotypeBricks(u8 taskId)
{
    static const s8 sPieces[][3] = // velocity x, velocity y (16ths), size
    {
        {-56, -40, 1}, { 56, -44, 1}, {-32, -72, 2}, { 34, -68, 2}, {-68, -12, 2},
        { 68, -16, 2}, {-14, -84, 3}, { 16, -80, 3}, {-44, -58, 3}, { 46, -56, 3},
    };
    s32 x, y;
    u32 i;

    GetTargetMiddle(&x, &y);
    for (i = 0; i < ARRAY_COUNT(sPieces); i++)
    {
        struct Sprite *shard = CreateRockShard(x + sPieces[i][0] / 6, y - 4, sPieces[i][0], sPieces[i][1], sPieces[i][2]);

        if (shard != NULL)
            Recolor(shard, sBrickPalette);
    }
    DestroyAnimVisualTask(taskId);
}

// Beam, pulse and mind moves

// Psychic, Psybeam, Dragon Pulse, Water Pulse, Power Gem, Mud Shot and Zen Headbutt. Each has a shape of its own:
// rings that close and crush, a solid beam, a dragon that flies, a ball of water and ripples on the ground, a volley
// of jewels, lumps of mud, a still moment and then one blow. The game's own pictures; no new art.

static const struct MonotypeMonKey sPsychicFoe[] =
{
    { 6,  0,   0, 0},
    {14,  0,  -8, 1}, // seized and lifted
    {13,  0,  -9, 2}, // gripped
    {20,  0, -10, 3}, // crushed
    { 3,  4,  12, 0}, // and thrown down
    { 9,  4,  10, 5},
    { 7,  2,   0, 2},
    { 6,  0,   0, 0},
    {0},
};
static const struct MonotypeMonKey sPsybeamFoe[] =
{
    {17,  0,  0, 0},
    { 3, 10,  0, 0}, // the beam arrives
    {20, 12,  0, 3}, // and pushes
    { 3, 22, -4, 0}, // the last surge
    { 9, 18,  0, 4},
    { 8,  0,  0, 0},
    {0},
};
static const struct MonotypeMonKey sDrakeUser[] =
{
    {12,  -4, 0, 1}, // gathers itself
    {12,  -6, 0, 2},
    { 3,  12, 0, 0}, // and lets go
    { 8,  -8, 0, 0},
    { 8,   0, 0, 0},
    {0},
};
static const struct MonotypeMonKey sDrakeFoe[] =
{
    {28,  0,  0, 0},
    { 3, 28, -10, 0},
    { 9, 26, -6, 6},
    { 8, 22,  0, 4},
    { 8, 16,  0, 2},
    { 8,  0,  0, 0},
    {0},
};
static const struct MonotypeMonKey sWaterFoe[] =
{
    {28,  0,  0, 0},
    { 3, 16, -8, 0}, // the splash
    { 6,  0,  0, 6}, // and the pulses run through it
    { 5,  8,  0, 3},
    { 5, -6,  0, 3},
    { 5,  6,  0, 2},
    { 5, -3,  0, 1},
    { 5,  0,  0, 0},
    {0},
};
static const struct MonotypeMonKey sGemFoe[] =
{
    {29,  0,  0, 0},
    { 2,  7,  0, 0}, // five gems, five knocks
    { 3,  1,  0, 1},
    { 2,  8,  0, 0},
    { 3,  2,  0, 1},
    { 2,  9,  0, 0},
    { 3,  3,  0, 1},
    { 2, 10,  0, 0},
    { 3,  4,  0, 1},
    { 2, 11,  0, 0},
    { 5,  4,  0, 2},
    { 3, 22, -6, 0}, // and the burst
    {10, 20,  0, 5},
    { 8, 10,  0, 2},
    { 6,  0,  0, 0},
    {0},
};
static const struct MonotypeMonKey sMudUser[] =
{
    { 4, -8, 0, 0},
    { 3,  6, 0, 0}, // spits
    { 7, -6, 0, 0},
    { 3,  6, 0, 0},
    { 9, -8, 0, 0},
    { 3, 12, 0, 0},
    { 8,  0, 0, 0},
    {0},
};
static const struct MonotypeMonKey sMudFoe[] =
{
    {13,  0,  0, 0},
    { 2,  8,  0, 0},
    { 8,  2,  0, 2},
    { 2, 10,  0, 0},
    {10,  4,  0, 2},
    { 3, 18,  4, 0}, // the big one
    { 9, 14,  9, 5}, // it sags under the weight
    {10, 10,  9, 1},
    { 9,  0,  0, 0},
    {0},
};
static const struct MonotypeMonKey sZenUser[] =
{
    {16,   0, 0, 0}, // perfectly still
    { 5, -10, 0, 0},
    { 4,  64, 0, 0}, // the blow
    { 6,  64, 0, 0},
    { 9,  16, -10, 0},
    { 7,   0, 0, 0},
    {0},
};
static const struct MonotypeMonKey sZenFoe[] =
{
    {25,  0,  0, 0},
    { 3, 30, -8, 0},
    { 8, 28, -4, 6},
    { 7, 20,  0, 3},
    { 8,  0,  0, 0},
    {0},
};

static const struct MonotypeMonKey *const sMindPaths[] =
{
    [MONO_MIND_PSYCHIC_FOE] = sPsychicFoe,
    [MONO_MIND_PSYBEAM_FOE] = sPsybeamFoe,
    [MONO_MIND_DRAKE_USER]  = sDrakeUser,
    [MONO_MIND_DRAKE_FOE]   = sDrakeFoe,
    [MONO_MIND_WATER_FOE]   = sWaterFoe,
    [MONO_MIND_GEM_FOE]     = sGemFoe,
    [MONO_MIND_MUD_USER]    = sMudUser,
    [MONO_MIND_MUD_FOE]     = sMudFoe,
    [MONO_MIND_ZEN_USER]    = sZenUser,
    [MONO_MIND_ZEN_FOE]     = sZenFoe,
};

// args: ANIM_ATTACKER or ANIM_TARGET, a MONO_MIND_ path
void AnimTask_MonotypeMindMoveMon(u8 taskId)
{
    StartMonPath(taskId, sMindPaths[gBattleAnimArgs[1]]);
}

static const union AnimCmd sAnim_MonoBurst[] =
{
    ANIMCMD_FRAME(0, 3),
    ANIMCMD_FRAME(16, 5),
    ANIMCMD_FRAME(32, 5),
    ANIMCMD_FRAME(48, 4),
    ANIMCMD_END,
};
static const union AnimCmd *const sAnims_MonoBurst[] = {sAnim_MonoBurst};

// The beam's three colours.
static const union AnimCmd sAnim_MonoBeamViolet[] = {ANIMCMD_FRAME(0, 1), ANIMCMD_END};
static const union AnimCmd sAnim_MonoBeamCyan[] = {ANIMCMD_FRAME(4, 1), ANIMCMD_END};
static const union AnimCmd sAnim_MonoBeamYellow[] = {ANIMCMD_FRAME(8, 1), ANIMCMD_END};
static const union AnimCmd *const sAnims_MonoBeam[] = {sAnim_MonoBeamViolet, sAnim_MonoBeamCyan, sAnim_MonoBeamYellow};

static const union AnimCmd sAnim_MonoGlint[] =
{
    ANIMCMD_FRAME(0, 2),
    ANIMCMD_FRAME(4, 4),
    ANIMCMD_FRAME(8, 4),
    ANIMCMD_FRAME(12, 3),
    ANIMCMD_END,
};
static const union AnimCmd *const sAnims_MonoGlint[] = {sAnim_MonoGlint};
static const union AnimCmd sAnim_MonoDroplet[] = {ANIMCMD_FRAME(48, 1), ANIMCMD_END};
static const union AnimCmd *const sAnims_MonoDroplet[] = {sAnim_MonoDroplet};
// Mud: two lumps and the flat mark one leaves.
static const union AnimCmd sAnim_MonoClod[] = {ANIMCMD_FRAME(0, 1), ANIMCMD_END};
static const union AnimCmd sAnim_MonoLump[] = {ANIMCMD_FRAME(8, 1), ANIMCMD_END};
static const union AnimCmd sAnim_MonoMark[] = {ANIMCMD_FRAME(12, 1), ANIMCMD_END};
static const union AnimCmd *const sAnims_MonoMud[] = {sAnim_MonoClod, sAnim_MonoLump, sAnim_MonoMark};

static void AnimMonotypeGrow(struct Sprite *sprite);
static void AnimMonotypeDrake(struct Sprite *sprite);
static void AnimMonotypeWaterBall(struct Sprite *sprite);
static void AnimMonotypeColumn(struct Sprite *sprite);
static void AnimMonotypeGem(struct Sprite *sprite);
static void AnimMonotypeGob(struct Sprite *sprite);
static void AnimMonotypeForehead(struct Sprite *sprite);

MONO_TEMPLATE(sRingTemplate, ANIM_TAG_THIN_RING, gOamData_AffineDouble_ObjNormal_64x64, sAnims_MonoStill, AnimMonotypeGrow);
MONO_TEMPLATE(sPulseRingTemplate, ANIM_TAG_DRAGON_PULSE_RING, gOamData_AffineDouble_ObjNormal_32x32, sAnims_MonoStill, AnimMonotypeGrow);
MONO_TEMPLATE(sVioletBurstTemplate, ANIM_TAG_RED_EXPLOSION, gOamData_AffineDouble_ObjNormal_32x32, sAnims_MonoBurst, AnimMonotypeGrow);
MONO_TEMPLATE(sPinkOrbTemplate, ANIM_TAG_PINKVIO_ORB, gOamData_AffineDouble_ObjNormal_16x16, sAnims_MonoStill, AnimMonotypeGrow);
MONO_TEMPLATE(sBeamTemplate, ANIM_TAG_STRAIGHT_BEAM, gOamData_AffineDouble_ObjNormal_16x16, sAnims_MonoBeam, SpriteCallbackDummy);
MONO_TEMPLATE(sDrakeHeadTemplate, ANIM_TAG_PURPLE_DRAKE, gOamData_AffineDouble_ObjNormal_64x64, sAnims_MonoStill, AnimMonotypeDrake);
MONO_TEMPLATE(sWaterBallTemplate, ANIM_TAG_BUBBLE, gOamData_AffineDouble_ObjNormal_16x16, sAnims_MonoStill, AnimMonotypeWaterBall);
MONO_TEMPLATE(sColumnTemplate, ANIM_TAG_SPLASH, gOamData_AffineDouble_ObjNormal_64x64, sAnims_MonoStill, AnimMonotypeColumn);
MONO_TEMPLATE(sDropletTemplate, ANIM_TAG_WATER_DROPLET, gOamData_AffineOff_ObjNormal_32x32, sAnims_MonoDroplet, AnimMonotypeParticle);
MONO_TEMPLATE(sGlintTemplate, ANIM_TAG_SPARKLE_3, gOamData_AffineOff_ObjNormal_16x16, sAnims_MonoGlint, AnimMonotypeParticle);
// One picture of a gem, three palettes: the other two borrow the slot of a tag this move does not otherwise use.
static const struct SpriteTemplate sGemTemplates[] =
{
    {.tileTag = ANIM_TAG_POWER_GEM, .paletteTag = ANIM_TAG_POWER_GEM, .oam = &gOamData_AffineDouble_ObjNormal_16x16,
     .anims = sAnims_MonoStill, .callback = AnimMonotypeGem},
    {.tileTag = ANIM_TAG_POWER_GEM, .paletteTag = ANIM_TAG_ORB, .oam = &gOamData_AffineDouble_ObjNormal_16x16,
     .anims = sAnims_MonoStill, .callback = AnimMonotypeGem},
    {.tileTag = ANIM_TAG_POWER_GEM, .paletteTag = ANIM_TAG_YELLOW_BALL, .oam = &gOamData_AffineDouble_ObjNormal_16x16,
     .anims = sAnims_MonoStill, .callback = AnimMonotypeGem},
};
MONO_TEMPLATE(sGobTemplate, ANIM_TAG_MUD_UNK, gOamData_AffineDouble_ObjNormal_16x16, sAnims_MonoMud, AnimMonotypeGob);
MONO_TEMPLATE(sCrumbTemplate, ANIM_TAG_MUD_UNK, gOamData_AffineOff_ObjNormal_16x16, sAnims_MonoMud, AnimMonotypeParticle);
MONO_TEMPLATE(sForeheadTemplate, ANIM_TAG_WHITE_CIRCLE_OF_LIGHT, gOamData_AffineDouble_ObjBlend_64x64, sAnims_MonoStill, AnimMonotypeForehead);

// Palettes, in the order of each picture's colours.
static const u16 sPsychicRingPalette[16] =
{
    [4] = RGB(31, 27, 31), [6] = RGB(31, 14, 30), [7] = RGB(23, 5, 28),
};
static const u16 sBeamRingPalette[16] =
{
    [4] = RGB(31, 31, 31), [6] = RGB(31, 29, 14), [7] = RGB(31, 16, 28),
};
static const u16 sWaterRingPalette[16] =
{
    [4] = RGB(31, 31, 31), [6] = RGB(17, 28, 31), [7] = RGB(5, 17, 31),
};
static const u16 sZenRingPalette[16] =
{
    [4] = RGB(31, 31, 31), [6] = RGB(20, 24, 31), [7] = RGB(13, 12, 31),
};
static const u16 sDragonRingPalette[16] = {[1] = RGB(27, 18, 31), [2] = RGB(14, 8, 29)};
static const u16 sVioletBurstPalette[16] =
{
    [1] = RGB(8, 2, 16), [2] = RGB(11, 3, 21), [3] = RGB(14, 5, 25), [4] = RGB(18, 8, 29), [5] = RGB(22, 14, 31),
    [6] = RGB(25, 19, 31), [7] = RGB(28, 25, 31), [8] = RGB(6, 1, 12), [9] = RGB(21, 9, 31), [10] = RGB(19, 9, 29),
    [11] = RGB(29, 27, 31),
};
static const u16 sForeheadPalette[16] =
{
    [1] = RGB(31, 31, 31), [2] = RGB(23, 29, 31), [3] = RGB(15, 23, 31), [4] = RGB(9, 14, 31),
};
// The bubble's picture as a ball of water.
static const u16 sWaterBallPalette[16] =
{
    [3] = RGB(2, 9, 27), [5] = RGB(8, 21, 31), [13] = RGB(8, 21, 31), [15] = RGB(21, 30, 31),
};
static const u16 sGemPalettes[][16] =
{
    {[1] = RGB(6, 0, 4), [2] = RGB(25, 3, 16), [3] = RGB(31, 13, 24), [4] = RGB(31, 28, 31)},
    {[1] = RGB(0, 4, 7), [2] = RGB(2, 18, 24), [3] = RGB(10, 29, 31), [4] = RGB(29, 31, 31)},
    {[1] = RGB(8, 3, 0), [2] = RGB(27, 16, 0), [3] = RGB(31, 27, 4), [4] = RGB(31, 31, 26)},
};
static const u16 sMudPalette[16] =
{
    [1] = RGB(29, 25, 19), [3] = RGB(22, 16, 11), [4] = RGB(20, 13, 8), [5] = RGB(17, 10, 4), [6] = RGB(14, 7, 2),
    [7] = RGB(10, 5, 1), [8] = RGB(5, 2, 0),
};

// The GBA draws about 1210 sprite cycles a line, and past that sprites drop out, the Pokémon first. A doubled box
// costs twice as much: an upright sprite takes it only while it is larger than its picture.
static void FitSize(struct Sprite *sprite, s32 widthPercent, s32 heightPercent)
{
    bool32 large = abs(widthPercent) > 100 || abs(heightPercent) > 100;

    sprite->oam.affineMode = large ? ST_OAM_AFFINE_DOUBLE : ST_OAM_AFFINE_NORMAL;
    SizeAndTurn(sprite, widthPercent, heightPercent, 0);
}

#define sTimer  data[0]
#define sLife   data[1]
#define sFromW  data[2]
#define sFromH  data[3]
#define sToW    data[4]
#define sToH    data[5]
#define sInner  data[6] // the second line of a ring: only while the ring is small

// Stays where it is and changes size.
static void AnimMonotypeGrow(struct Sprite *sprite)
{
    s32 t = ++sprite->sTimer;
    s32 width, height;

    if (t >= sprite->sLife)
    {
        DestroyAnimSprite(sprite);
        return;
    }
    width = sprite->sFromW + (sprite->sToW - sprite->sFromW) * t / sprite->sLife;
    height = sprite->sFromH + (sprite->sToH - sprite->sFromH) * t / sprite->sLife;
    sprite->invisible = sprite->sInner && (width > 100 || height > 100);
    FitSize(sprite, width, height);
}

static struct Sprite *CreateGrowing(const struct SpriteTemplate *template, s32 x, s32 y, u32 subpriority,
                                    s32 fromW, s32 fromH, s32 toW, s32 toH, u32 life, const u16 *palette)
{
    struct Sprite *sprite = CreateRockSprite(template, x, y, subpriority);

    if (sprite == NULL)
        return NULL;
    sprite->callback = AnimMonotypeGrow;
    sprite->sLife = life;
    sprite->sFromW = fromW;
    sprite->sFromH = fromH;
    sprite->sToW = toW;
    sprite->sToH = toH;
    if (palette != NULL)
        Recolor(sprite, palette);
    FitSize(sprite, fromW, fromH);
    return sprite;
}

#undef sTimer
#undef sLife
#undef sFromW
#undef sFromH
#undef sToW
#undef sToH
#undef sInner

// The way that turns a picture's top towards (dx, dy), in 256ths of a circle.
static u32 TurnTowards(s32 dx, s32 dy)
{
    return ArcTan2(-dy * 16, -dx * 16) >> 8;
}

static void GetUserMouth(s32 *x, s32 *y)
{
    *x = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2) - DirectionToAttacker() * 20;
    *y = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET) - 8;
}

static s32 GetTargetFeet(void)
{
    return min(GetBattlerSpriteCoordAttr(gBattleAnimTarget, BATTLER_COORD_ATTR_BOTTOM), 104);
}

// The field flashes and falls back into the move's own dark (a plain blend would end in daylight).
// args: frames, then the flash's strength (0 to 16) and colour, then the dark's
void AnimTask_MonotypeFlash(u8 taskId)
{
    s16 *data = gTasks[taskId].data;
    s32 t, frames, flash, dark, red, green, blue, i;

    if (data[0] == 0)
    {
        for (i = 0; i < 5; i++)
            data[i + 1] = gBattleAnimArgs[i];
    }
    t = data[0]++;
    frames = data[1];
    flash = data[3];
    dark = data[5];
    red = (flash & 31) + ((dark & 31) - (flash & 31)) * t / frames;
    green = ((flash >> 5) & 31) + (((dark >> 5) & 31) - ((flash >> 5) & 31)) * t / frames;
    blue = ((flash >> 10) & 31) + (((dark >> 10) & 31) - ((flash >> 10) & 31)) * t / frames;
    BlendPalettes(UnpackSelectedBattlePalettes(F_PAL_BG), data[2] + (data[4] - data[2]) * t / frames, RGB(red, green, blue));
    if (t >= frames)
        DestroyAnimVisualTask(taskId);
}

// A ring that closes in or spreads out. args: where (0 the user, 1 the target, 2 the ground at the target's feet,
// 3 upright across the target, as a shock wave seen from the side),
// size in percent of 64 pixels at the start and at the end, frames, which colours
void AnimTask_MonotypeRing(u8 taskId)
{
    static const u16 *const sPalettes[] =
    {
        [MONO_RING_PSYCHIC] = sPsychicRingPalette,
        [MONO_RING_BEAM]    = sBeamRingPalette,
        [MONO_RING_WATER]   = sWaterRingPalette,
        [MONO_RING_ZEN]     = sZenRingPalette,
    };
    u32 where = gBattleAnimArgs[0];
    s32 from = gBattleAnimArgs[1], to = gBattleAnimArgs[2], life = gBattleAnimArgs[3];
    const u16 *palette = sPalettes[gBattleAnimArgs[4]];
    s32 x, y, narrow = 100, flat = 100, i;

    if (where == 0)
    {
        x = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2);
        y = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET) - 10;
    }
    else
    {
        GetTargetMiddle(&x, &y);
        if (where == 2)
        {
            y = GetTargetFeet() - 4;
            flat = 36;
        }
        else if (where == 3)
        {
            narrow = 38;
        }
    }
    // Two rings, one just inside the other: the picture's line alone is too thin when it is small.
    for (i = 0; i < 2; i++)
    {
        s32 thin = i == 0 ? 100 : 92;
        struct Sprite *sprite = CreateGrowing(&sRingTemplate, x, y, 3 + i,
                                              from * thin / 100 * narrow / 100, from * thin / 100 * flat / 100,
                                              to * thin / 100 * narrow / 100, to * thin / 100 * flat / 100, life, palette);

        if (sprite != NULL && i == 1 && where != 2) // the ripples on the ground keep both lines
        {
            sprite->data[6] = TRUE;
            sprite->invisible = from > 100;
        }
        if (sprite != NULL && where == 2) // behind the Pokémon standing on it
        {
            sprite->oam.priority = 2;
            sprite->subpriority = 200 + i;
        }
    }
    DestroyAnimVisualTask(taskId);
}

// Glints round a battler's middle. args: ANIM_ATTACKER or ANIM_TARGET, how far out
void AnimTask_MonotypeGlints(u8 taskId)
{
    static const s8 sAround[][2] = {{-4, -3}, {4, -2}, {-3, 3}, {3, 4}, {0, -5}};
    enum BattlerId battler = gBattleAnimArgs[0] == ANIM_ATTACKER ? gBattleAnimAttacker : gBattleAnimTarget;
    s32 x = GetBattlerSpriteCoord(battler, BATTLER_COORD_X_2);
    s32 y = GetBattlerSpriteCoord(battler, BATTLER_COORD_Y_PIC_OFFSET);
    s32 reach = gBattleAnimArgs[1];
    u32 i;

    for (i = 0; i < ARRAY_COUNT(sAround); i++)
    {
        CreateParticle(&sGlintTemplate, x + sAround[i][0] * reach / 4, y + sAround[i][1] * reach / 4,
                       sAround[i][0] * 4, sAround[i][1] * 4, 0, 13);
    }
    DestroyAnimVisualTask(taskId);
}

// Psychic's last blow: the grip lets go all at once, outwards.
void AnimTask_MonotypeMindBurst(u8 taskId)
{
    static const s8 sShards[][2] = {{-60, -44}, {60, -44}, {-76, 8}, {76, 8}, {-36, 56}, {36, 56}, {0, -70}};
    s32 x, y;
    u32 i;

    GetTargetMiddle(&x, &y);
    for (i = 0; i < ARRAY_COUNT(sShards); i++)
        CreateParticle(&sGlintTemplate, x + sShards[i][0] / 5, y + sShards[i][1] / 5, sShards[i][0], sShards[i][1], 0, 16);
    DestroyAnimVisualTask(taskId);
}

// Psybeam: one solid line of light from the user into the target. It runs out to the target, stays while colours
// race along it and its width beats, and follows itself in.
#define BEAM_PIECES       6
#define BEAM_OUT_FRAMES   5
#define BEAM_IN_FRAMES    6

#define tTimer  data[0]
#define tHold   data[1]
#define tPiece  2 // data[2] on: the pieces' sprites

static void AnimTask_MonotypeBeamStep(u8 taskId)
{
    s16 *data = gTasks[taskId].data;
    s32 gone, shown, x, y, targetX, targetY;
    u32 turn, i;

    tTimer++;
    shown = tTimer * BEAM_PIECES / BEAM_OUT_FRAMES;
    gone = (tTimer - BEAM_OUT_FRAMES - tHold) * BEAM_PIECES / BEAM_IN_FRAMES;
    GetUserMouth(&x, &y);
    GetTargetMiddle(&targetX, &targetY);
    turn = TurnTowards(targetX - x, targetY - y);
    for (i = 0; i < BEAM_PIECES; i++)
    {
        struct Sprite *sprite;
        s32 width;

        if (data[tPiece + i] == MAX_SPRITES)
            continue;
        sprite = &gSprites[data[tPiece + i]];
        if ((s32)i < gone)
        {
            data[tPiece + i] = MAX_SPRITES;
            DestroyAnimSprite(sprite);
            continue;
        }
        sprite->invisible = (s32)i >= shown;
        // A swell that travels from the user to the target.
        width = 125 + Sin((i * 56 - tTimer * 28) & 0xFF, 40);
        StartSpriteAnim(sprite, (tTimer / 2 + BEAM_PIECES * 3 - i) % 3);
        SizeAndTurn(sprite, width, 165, turn);
    }
    if (tTimer >= BEAM_OUT_FRAMES && gone < 0 && tTimer % 6 == 0) // sparks where it lands
    {
        CreateParticle(&sGlintTemplate, targetX + ((tTimer % 12) ? 12 : -12), targetY + ((tTimer % 18) ? 10 : -14),
                       (tTimer % 12) ? 20 : -20, -12, 0, 12);
    }
    if (gone >= BEAM_PIECES)
        DestroyAnimVisualTask(taskId);
}

// args: frames the beam holds once it has arrived
void AnimTask_MonotypeBeam(u8 taskId)
{
    s16 *data = gTasks[taskId].data;
    s32 x, y, targetX, targetY, i;

    tTimer = 0;
    tHold = gBattleAnimArgs[0];
    GetUserMouth(&x, &y);
    GetTargetMiddle(&targetX, &targetY);
    for (i = 0; i < BEAM_PIECES; i++)
    {
        struct Sprite *sprite = CreateRockSprite(&sBeamTemplate, x + (targetX - x) * (2 * i + 1) / (2 * BEAM_PIECES),
                                                 y + (targetY - y) * (2 * i + 1) / (2 * BEAM_PIECES), 3);

        data[tPiece + i] = MAX_SPRITES;
        if (sprite == NULL)
            continue;
        sprite->invisible = TRUE;
        SizeAndTurn(sprite, 135, 165, TurnTowards(targetX - x, targetY - y));
        data[tPiece + i] = sprite - gSprites;
    }
    gTasks[taskId].func = AnimTask_MonotypeBeamStep;
}

#undef tTimer
#undef tHold
#undef tPiece

// An orb of light that swells where the beam will leave from or land. args: 0 the user's mouth or 1 the target,
// size in percent of 16 pixels at the start and at the end, frames
void AnimTask_MonotypeOrb(u8 taskId)
{
    s32 x, y;

    if (gBattleAnimArgs[0] == 0)
        GetUserMouth(&x, &y);
    else
        GetTargetMiddle(&x, &y);
    CreateGrowing(&sPinkOrbTemplate, x, y, 2, gBattleAnimArgs[1], gBattleAnimArgs[1], gBattleAnimArgs[2], gBattleAnimArgs[2],
                  gBattleAnimArgs[3], NULL);
    DestroyAnimVisualTask(taskId);
}

// Dragon Pulse: the pulse takes a dragon's shape. It grows before the user, then flies into the target and leaves
// rings behind it.
#define DRAKE_GROW_FRAMES 12
#define DRAKE_FLY_FRAMES  15
#define DRAKE_STAY_FRAMES 7 // on the target until the burst covers it

#define sTimer  data[0]

static void AnimMonotypeDrake(struct Sprite *sprite)
{
    s32 t = ++sprite->sTimer;
    s32 x, y, targetX, targetY, size;

    GetUserMouth(&x, &y);
    GetTargetMiddle(&targetX, &targetY);
    if (t <= DRAKE_GROW_FRAMES)
    {
        size = 30 + t * 70 / DRAKE_GROW_FRAMES;
        sprite->x = x;
        sprite->y = y;
        sprite->x2 = (t & 2) ? 1 : -1;
    }
    else
    {
        s32 step = min(t - DRAKE_GROW_FRAMES, DRAKE_FLY_FRAMES);
        // Slow off the mark, then fast.
        s32 part = (step * 2 + step * step * 2 / DRAKE_FLY_FRAMES) * 64 / DRAKE_FLY_FRAMES;

        part = min(part / 2, 128);
        size = 100 + step * 60 / DRAKE_FLY_FRAMES;
        sprite->x2 = 0;
        sprite->x = x + (targetX - x) * part / 128;
        sprite->y = y + (targetY - y) * part / 128;
        if (step % 4 == 1 && step < DRAKE_FLY_FRAMES)
        {
            struct Sprite *ring = CreateGrowing(&sPulseRingTemplate, sprite->x, sprite->y, 4, 60, 60, 170, 170, 9,
                                                sDragonRingPalette);

            if (ring != NULL)
                ring->oam.priority = ROCK_OAM_PRIORITY;
        }
    }
    SizeAndTurn(sprite, size, size, TurnTowards(targetX - x, targetY - y));
    if (t >= DRAKE_GROW_FRAMES + DRAKE_FLY_FRAMES + DRAKE_STAY_FRAMES)
        DestroyAnimSprite(sprite);
}

#undef sTimer

void AnimTask_MonotypeDrake(u8 taskId)
{
    s32 x, y, targetX, targetY;
    struct Sprite *sprite;

    GetUserMouth(&x, &y);
    GetTargetMiddle(&targetX, &targetY);
    sprite = CreateRockSprite(&sDrakeHeadTemplate, x, y, 2);
    if (sprite != NULL)
        SizeAndTurn(sprite, 30, 30, TurnTowards(targetX - x, targetY - y));
    DestroyAnimVisualTask(taskId);
}

// One violet explosion on the target. args: x, y from its middle, size in percent of 32 pixels
void AnimTask_MonotypeVioletBurst(u8 taskId)
{
    s32 x, y;
    s32 size = gBattleAnimArgs[2];

    GetTargetMiddle(&x, &y);
    CreateGrowing(&sVioletBurstTemplate, x - DirectionToAttacker() * gBattleAnimArgs[0], y + gBattleAnimArgs[1], 2,
                  size, size, size, size, 17, sVioletBurstPalette);
    DestroyAnimVisualTask(taskId);
}

// Three rings of the dragon's colour spreading from the target.
void AnimTask_MonotypePulseRings(u8 taskId)
{
    s32 time = gTasks[taskId].data[0]++;
    s32 x, y;

    if (time % 5 == 0)
    {
        GetTargetMiddle(&x, &y);
        CreateGrowing(&sPulseRingTemplate, x, y, 3, 60, 60, 200, 200, 12, sDragonRingPalette);
    }
    if (time >= 10)
        DestroyAnimVisualTask(taskId);
}

// Water Pulse: a ball of water swells before the user, is lobbed, and bursts on the target.
#define BALL_GROW_FRAMES 12
#define BALL_FLY_FRAMES  15
#define BALL_STAY_FRAMES 7 // squashed on the target until the splash is up

#define sTimer  data[0]

static void AnimMonotypeWaterBall(struct Sprite *sprite)
{
    s32 t = ++sprite->sTimer;
    s32 x, y, targetX, targetY, wobble;

    GetUserMouth(&x, &y);
    GetTargetMiddle(&targetX, &targetY);
    wobble = Sin((t * 24) & 0xFF, 24);
    if (t <= BALL_GROW_FRAMES)
    {
        s32 size = 40 + t * 150 / BALL_GROW_FRAMES;

        sprite->x = x;
        sprite->y = y;
        SizeAndTurn(sprite, min(size + wobble, 200), size - wobble, 0);
    }
    else
    {
        s32 step = min(t - BALL_GROW_FRAMES, BALL_FLY_FRAMES);

        sprite->x = x + (targetX - x) * step / BALL_FLY_FRAMES;
        sprite->y = y + (targetY - y) * step / BALL_FLY_FRAMES - Sin(step * 128 / BALL_FLY_FRAMES, 30);
        sprite->y = max(sprite->y, 12);
        SizeAndTurn(sprite, 175 + wobble, 175 - wobble, 0);
        if (step % 2 == 0 && step < BALL_FLY_FRAMES)
            CreateParticle(&sDropletTemplate, sprite->x, sprite->y, 0, 6, 2, 10);
    }
    if (t >= BALL_GROW_FRAMES + BALL_FLY_FRAMES + BALL_STAY_FRAMES)
        DestroyAnimSprite(sprite);
}

// The column of water the ball throws up: rises fast, falls back.
static void AnimMonotypeColumn(struct Sprite *sprite)
{
    static const u8 sHeights[] = {50, 85, 115, 140, 155, 160, 160, 155, 145, 130, 110, 90, 70, 50, 34, 20};
    s32 t = sprite->sTimer++;
    s32 height;

    if (t >= (s32)ARRAY_COUNT(sHeights))
    {
        DestroyAnimSprite(sprite);
        return;
    }
    height = sHeights[t];
    // The water's foot is 17 pixels below the picture's middle.
    sprite->y = sprite->data[1] - 17 * height / 100;
    SizeAndTurn(sprite, 110 + t * 3, height, 0);
}

#undef sTimer

void AnimTask_MonotypeWaterBall(u8 taskId)
{
    s32 x, y;
    struct Sprite *sprite;

    GetUserMouth(&x, &y);
    sprite = CreateRockSprite(&sWaterBallTemplate, x, y, 2);
    if (sprite != NULL)
    {
        Recolor(sprite, sWaterBallPalette);
        SizeAndTurn(sprite, 40, 40, 0);
    }
    DestroyAnimVisualTask(taskId);
}

// The ball bursts: a column of water and drops thrown all round.
void AnimTask_MonotypeWaterBurst(u8 taskId)
{
    static const s8 sDrops[][2] = {{-44, -52}, {44, -52}, {-24, -76}, {26, -72}, {-64, -24}, {64, -28}, {-10, -88}, {12, -84}};
    s32 x, y, feet;
    struct Sprite *sprite;
    u32 i;

    GetTargetMiddle(&x, &y);
    feet = GetTargetFeet();
    sprite = CreateRockSprite(&sColumnTemplate, x, feet - 8, 2);
    if (sprite != NULL)
    {
        sprite->data[1] = feet;
        SizeAndTurn(sprite, 110, 50, 0);
    }
    for (i = 0; i < ARRAY_COUNT(sDrops); i++)
        CreateParticle(&sDropletTemplate, x + sDrops[i][0] / 6, y, sDrops[i][0], sDrops[i][1], 7, 22);
    DestroyAnimVisualTask(taskId);
}

// Power Gem: five jewels are set round the user one by one, then each is shot into the target.
#define GEM_COUNT       5
#define GEM_SET_FRAMES  3  // between one appearing and the next
#define GEM_FIRST_SHOT  22
#define GEM_SHOT_GAP    5
#define GEM_FLY_FRAMES  8

#define sTimer  data[0]
#define sIndex  data[1]

static void AnimMonotypeGem(struct Sprite *sprite)
{
    static const s8 sPlaces[GEM_COUNT][2] = {{-34, 4}, {-24, -20}, {2, -32}, {28, -20}, {38, 4}};
    s32 t = ++sprite->sTimer;
    s32 born = sprite->sIndex * GEM_SET_FRAMES;
    s32 shot = GEM_FIRST_SHOT + sprite->sIndex * GEM_SHOT_GAP;
    s32 x = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2) - DirectionToAttacker() * sPlaces[sprite->sIndex][0];
    s32 y = max(GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET) + sPlaces[sprite->sIndex][1], 14);
    s32 targetX, targetY, size;

    if (t <= born)
    {
        sprite->invisible = TRUE;
        return;
    }
    if (t == born + 1)
        CreateParticle(&sGlintTemplate, x, y, 0, 0, 0, 12);
    sprite->invisible = FALSE;
    if (t <= shot)
    {
        size = t - born < 5 ? 40 + (t - born) * 32 : 170;
        sprite->x = x;
        sprite->y = y + Sin((t * 10 + sprite->sIndex * 50) & 0xFF, 2);
        SizeAndTurn(sprite, size, size, 0);
        return;
    }
    GetTargetMiddle(&targetX, &targetY);
    targetX += ((sprite->sIndex * 3) % GEM_COUNT - 2) * 7;
    targetY += ((sprite->sIndex * 2) % GEM_COUNT - 2) * 8;
    sprite->x = x + (targetX - x) * (t - shot) / GEM_FLY_FRAMES;
    sprite->y = y + (targetY - y) * (t - shot) / GEM_FLY_FRAMES;
    SizeAndTurn(sprite, 195, 195, 0);
    if (t == shot + 1)
        PlaySoundOnTarget(SE_M_REFLECT);
    if ((t - shot) % 2 == 1)
        CreateParticle(&sGlintTemplate, sprite->x, sprite->y, 0, 0, 0, 9);
    if (t >= shot + GEM_FLY_FRAMES)
    {
        CreateHitSplat(sprite->x, sprite->y, 2);
        PlaySoundOnTarget(SE_M_ROCK_THROW);
        DestroyAnimSprite(sprite);
    }
}

#undef sTimer
#undef sIndex

void AnimTask_MonotypeGems(u8 taskId)
{
    s32 i;

    for (i = 0; i < GEM_COUNT; i++)
    {
        struct Sprite *sprite = CreateRockSprite(&sGemTemplates[i % 3], 0, 0, 2);

        if (sprite == NULL)
            continue;
        sprite->invisible = TRUE;
        sprite->data[1] = i;
        Recolor(sprite, sGemPalettes[i % 3]);
    }
    DestroyAnimVisualTask(taskId);
}

// The gems break on the target.
void AnimTask_MonotypeGemBurst(u8 taskId)
{
    static const s8 sPieces[][2] =
    {
        {-60, -40}, {58, -46}, {-30, -70}, {34, -68}, {-72, 2}, {74, -4}, {-40, 34}, {44, 30}, {2, -80},
    };
    s32 x, y;
    u32 i;

    GetTargetMiddle(&x, &y);
    for (i = 0; i < ARRAY_COUNT(sPieces); i++)
    {
        struct Sprite *sprite = CreateRockSprite(&sGemTemplates[i % 3], x + sPieces[i][0] / 7, y + sPieces[i][1] / 7, 2);

        if (sprite == NULL)
            continue;
        sprite->callback = AnimMonotypeParticle;
        sprite->data[1] = 18;
        sprite->data[2] = sPieces[i][0];
        sprite->data[3] = sPieces[i][1];
        sprite->data[4] = sprite->x * 16;
        sprite->data[5] = sprite->y * 16;
        sprite->data[6] = 4;
        Recolor(sprite, sGemPalettes[i % 3]);
        SizeAndTurn(sprite, i < 5 ? 160 : 110, i < 5 ? 160 : 110, 0);
    }
    DestroyAnimVisualTask(taskId);
}

// Mud Shot: a heavy lump of mud, which breaks on the target and leaves its mark there, running down.
#define GOB_FLY_FRAMES 9

#define sTimer  data[0]
#define sSize   data[1]
#define sOffX   data[2]
#define sOffY   data[3]
#define sPart   data[4] // 0 the lump, 1 and 2 what flies beside it

static void AnimMonotypeGob(struct Sprite *sprite)
{
    s32 t = ++sprite->sTimer;
    s32 x, y, targetX, targetY, i;
    static const s8 sBits[][2] = {{-56, -34}, {52, -42}, {-24, -64}, {28, -58}, {-62, 4}, {60, -4}, {-38, -50}, {40, -20}};

    GetUserMouth(&x, &y);
    GetTargetMiddle(&targetX, &targetY);
    targetX += sprite->sOffX;
    targetY += sprite->sOffY;
    sprite->x = x + (targetX - x) * t / GOB_FLY_FRAMES;
    sprite->y = y + (targetY - y) * t / GOB_FLY_FRAMES - Sin(t * 128 / GOB_FLY_FRAMES, 18);
    SizeAndTurn(sprite, sprite->sSize, sprite->sSize, t * 24);
    if (sprite->sPart != 0)
    {
        sprite->x += (sprite->sPart == 1 ? -9 : 7) * sprite->sSize / 150;
        sprite->y += (sprite->sPart == 1 ? 3 : 8) * sprite->sSize / 150;
        if (t >= GOB_FLY_FRAMES)
            DestroyAnimSprite(sprite);
        return;
    }
    if (t < GOB_FLY_FRAMES)
    {
        struct Sprite *crumb = CreateParticle(&sCrumbTemplate, sprite->x + ((t & 1) ? 6 : -6), sprite->y + ((t & 2) ? 6 : -4),
                                              0, 8, 3, 9);

        if (crumb != NULL)
        {
            crumb->subpriority = 3;
            StartSpriteAnim(crumb, t & 1);
        }
        return;
    }
    // It lands: a wide mark that runs down, a smaller one beside it, and bits thrown off.
    for (i = 0; i < 2; i++)
    {
        struct Sprite *mark = CreateRockSprite(&sGobTemplate, targetX + (i ? 10 : -2), targetY + (i ? -8 : 2), 3 + i);

        if (mark == NULL)
            continue;
        mark->callback = AnimMonotypeParticle;
        mark->data[1] = 30 - i * 6;          // life
        mark->data[3] = i ? 3 : 4;           // runs down
        mark->data[4] = mark->x * 16;
        mark->data[5] = mark->y * 16;
        StartSpriteAnim(mark, 2);
        SizeAndTurn(mark, sprite->sSize, sprite->sSize * (i ? 3 : 4) / 4, 0);
    }
    for (i = 0; i < (s32)ARRAY_COUNT(sBits); i++)
    {
        struct Sprite *crumb = CreateParticle(&sCrumbTemplate, targetX, targetY, sBits[i][0], sBits[i][1], 6, 16);

        if (crumb != NULL)
            StartSpriteAnim(crumb, i & 1);
    }
    PlaySoundOnTarget(sprite->sSize > 180 ? SE_M_MEGA_KICK : SE_M_SAND_ATTACK);
    DestroyAnimSprite(sprite);
}

// args: x, y from the target's middle where it lands, size in percent of 16 pixels
void AnimTask_MonotypeMudGob(u8 taskId)
{
    s32 x, y, i;

    GetUserMouth(&x, &y);
    // Three lumps flying together make one heavy gob.
    for (i = 0; i < 3; i++)
    {
        struct Sprite *sprite = CreateRockSprite(&sGobTemplate, x, y, 2);

        if (sprite == NULL)
            continue;
        sprite->sOffX = gBattleAnimArgs[0];
        sprite->sOffY = gBattleAnimArgs[1];
        sprite->sSize = i == 0 ? gBattleAnimArgs[2] : gBattleAnimArgs[2] * 3 / 4;
        sprite->sPart = i;
        Recolor(sprite, sMudPalette);
        StartSpriteAnim(sprite, i == 1 ? 0 : 1);
        SizeAndTurn(sprite, sprite->sSize, sprite->sSize, 0);
    }
    DestroyAnimVisualTask(taskId);
}

#undef sTimer
#undef sSize
#undef sOffX
#undef sOffY
#undef sPart

// Zen Headbutt: the mind gathers in a light on the forehead, which goes with the user into the blow.
#define sTimer  data[0]
#define sLife   data[1]
#define sSprite data[2]

static void AnimMonotypeForehead(struct Sprite *sprite)
{
    s32 t = ++sprite->sTimer;
    struct Sprite *user = &gSprites[sprite->sSprite];
    s32 size = t < 14 ? 8 + t * 3 : 46 + ((t & 2) ? 8 : 0);

    sprite->x = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2) - DirectionToAttacker() * 16 + user->x2;
    sprite->y = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET) - 14 + user->y2;
    FitSize(sprite, size, size);
    if (t >= sprite->sLife)
        DestroyAnimSprite(sprite);
}

// args: frames it lasts
void AnimTask_MonotypeForehead(u8 taskId)
{
    u32 spriteId = GetAnimBattlerSpriteId(ANIM_ATTACKER);
    struct Sprite *sprite;

    if (spriteId != SPRITE_NONE)
    {
        sprite = CreateRockSprite(&sForeheadTemplate, GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2),
                                  GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET), 2);
        if (sprite != NULL)
        {
            sprite->sLife = gBattleAnimArgs[0];
            sprite->sSprite = spriteId;
            Recolor(sprite, sForeheadPalette);
            FitSize(sprite, 10, 10);
        }
    }
    DestroyAnimVisualTask(taskId);
}

#undef sTimer
#undef sLife
#undef sSprite

// Fairy, Dark, Bug and Electric moves

// Moonblast, Bug Buzz, Foul Play, Spark and Knock Off. Each lands on the foe in a way of its own: a ball of moonlight
// that bursts, jagged waves of sound that shake it, its own shadow swung into it, a charge wrapped in lightning, and a
// dark swipe that sends something flying. The game's own pictures, recoloured and scaled here; no new art.

static const struct MonotypeMonKey sMoonFoe[] =
{
    {44,  0,  0, 0},
    { 3, 22, -8, 0}, // the blast
    {10, 24, -6, 6},
    { 8, 18,  0, 3},
    { 8,  0,  0, 0},
    {0},
};
static const struct MonotypeMonKey sBuzzUser[] =
{
    { 6,  0, 0, 1},
    {36, -5, 0, 2}, // the whole body buzzes
    { 6,  0, 0, 0},
    {0},
};
static const struct MonotypeMonKey sBuzzFoe[] =
{
    {19,  0,  0, 0},
    {12,  5,  0, 2}, // the waves arrive
    {14, 11,  0, 4}, // and shake it harder and harder
    { 3, 24, -8, 0},
    {10, 22, -4, 6},
    { 8,  0,  0, 0},
    {0},
};
static const struct MonotypeMonKey sPlayFoe[] =
{
    {27,  0,  0, 0},
    { 3, 30, -8, 0}, // struck by its own shadow
    { 9, 28, -4, 6},
    { 6, 20,  4, 3},
    { 8,  0,  0, 0},
    {0},
};
static const struct MonotypeMonKey sKnockUser[] =
{
    { 3, -9, 0, 0},
    { 5, 64, 0, 0},
    { 5, 64, 0, 0},
    { 8,  0, 0, 0},
    {0},
};
static const struct MonotypeMonKey sKnockFoe[] =
{
    {10,  0,  0, 0},
    { 3, 30, -6, 0}, // swept aside
    { 7, 28,  0, 4},
    { 4, 18,  0, 2},
    { 6,  0,  0, 0},
    {0},
};
static const struct MonotypeMonKey sSparkUser[] =
{
    {10, -11, 0, 0},
    {11, -12, 0, 2}, // charges up
    { 4,  64, 0, 0}, // and hurls itself
    { 7,  64, 0, 0},
    { 9,   0, -10, 0},
    { 3,   0, 0, 0},
    {0},
};
static const struct MonotypeMonKey sSparkFoe[] =
{
    {24,  0,  0, 0},
    { 3, 26, -8, 0},
    { 8, 24, -4, 5},
    {12, 18,  0, 2}, // twitching with the current
    { 8,  0,  0, 0},
    {0},
};

static const struct MonotypeMonKey *const sStrikePaths[] =
{
    [MONO_STRIKE_MOON_FOE]   = sMoonFoe,
    [MONO_STRIKE_BUZZ_USER]  = sBuzzUser,
    [MONO_STRIKE_BUZZ_FOE]   = sBuzzFoe,
    [MONO_STRIKE_PLAY_FOE]   = sPlayFoe,
    [MONO_STRIKE_KNOCK_USER] = sKnockUser,
    [MONO_STRIKE_KNOCK_FOE]  = sKnockFoe,
    [MONO_STRIKE_SPARK_USER] = sSparkUser,
    [MONO_STRIKE_SPARK_FOE]  = sSparkFoe,
};

// args: ANIM_ATTACKER or ANIM_TARGET, a MONO_STRIKE_ path
void AnimTask_MonotypeStrikeMoveMon(u8 taskId)
{
    StartMonPath(taskId, sStrikePaths[gBattleAnimArgs[1]]);
}

static const union AnimCmd sAnim_MonoPetal[] = {ANIMCMD_FRAME(0, 3), ANIMCMD_FRAME(1, 3), ANIMCMD_FRAME(2, 3), ANIMCMD_FRAME(3, 3), ANIMCMD_JUMP(0)};
static const union AnimCmd *const sAnims_MonoPetal[] = {sAnim_MonoPetal};
// Four 32x32 pictures, one after another, round and round.
static const union AnimCmd sAnim_MonoCrackle[] = {ANIMCMD_FRAME(0, 2), ANIMCMD_FRAME(16, 2), ANIMCMD_FRAME(32, 2), ANIMCMD_FRAME(48, 2), ANIMCMD_JUMP(0)};
static const union AnimCmd *const sAnims_MonoCrackle[] = {sAnim_MonoCrackle};
static const union AnimCmd sAnim_MonoArc[] = {ANIMCMD_FRAME(0, 2), ANIMCMD_FRAME(4, 2), ANIMCMD_FRAME(8, 2), ANIMCMD_JUMP(0)};
static const union AnimCmd *const sAnims_MonoArc[] = {sAnim_MonoArc};
static const union AnimCmd sAnim_MonoSmoke[] = {ANIMCMD_FRAME(0, 3), ANIMCMD_FRAME(16, 4), ANIMCMD_FRAME(32, 4), ANIMCMD_FRAME(48, 4), ANIMCMD_END};
static const union AnimCmd *const sAnims_MonoSmoke[] = {sAnim_MonoSmoke};

// One stroke, drawn from its first spark to the whole cut.
static const union AnimCmd sAnim_MonoSwipe[] =
{
    ANIMCMD_FRAME(16, 2),
    ANIMCMD_FRAME(32, 2),
    ANIMCMD_FRAME(48, 3),
    ANIMCMD_FRAME(64, 8),
    ANIMCMD_END,
};
static const union AnimCmd *const sAnims_MonoSwipe[] = {sAnim_MonoSwipe};

static void AnimMonotypeMoonBall(struct Sprite *sprite);
static void AnimMonotypeWave(struct Sprite *sprite);
static void AnimMonotypeShadow(struct Sprite *sprite);
static void AnimMonotypeSwipe(struct Sprite *sprite);
static void AnimMonotypeKnocked(struct Sprite *sprite);

MONO_TEMPLATE(sMoonBallTemplate, ANIM_TAG_ROUND_WHITE_HALO, gOamData_AffineNormal_ObjNormal_64x64, sAnims_MonoStill, AnimMonotypeMoonBall);
MONO_TEMPLATE(sPetalTemplate, ANIM_TAG_PINK_PETAL, gOamData_AffineDouble_ObjNormal_8x8, sAnims_MonoPetal, AnimMonotypeParticle);
MONO_TEMPLATE(sWaveTemplate, ANIM_TAG_METAL_SOUND_WAVES, gOamData_AffineDouble_ObjNormal_32x64, sAnims_MonoStill, AnimMonotypeWave);
MONO_TEMPLATE(sNoiseTemplate, ANIM_TAG_NOISE_LINE, gOamData_AffineOff_ObjNormal_32x32, sAnims_MonoCrackle, AnimMonotypeParticle);
MONO_TEMPLATE(sHandTemplate, ANIM_TAG_PURPLE_HAND_OUTLINE, gOamData_AffineDouble_ObjNormal_32x32, sAnims_MonoStill, AnimMonotypeGrow);
MONO_TEMPLATE(sSmokeTemplate, ANIM_TAG_EXPLOSION_6, gOamData_AffineDouble_ObjNormal_32x32, sAnims_MonoSmoke, AnimMonotypeGrow);
MONO_TEMPLATE(sCrackleTemplate, ANIM_TAG_ELECTRICITY, gOamData_AffineDouble_ObjNormal_32x32, sAnims_MonoCrackle, AnimMonotypeParticle);
MONO_TEMPLATE(sArcTemplate, ANIM_TAG_SPARK_2, gOamData_AffineOff_ObjNormal_16x16, sAnims_MonoArc, AnimMonotypeParticle);
MONO_TEMPLATE(sSwipeTemplate, ANIM_TAG_CLAW_SLASH, gOamData_AffineDouble_ObjNormal_32x32, sAnims_MonoSwipe, AnimMonotypeSwipe);
MONO_TEMPLATE(sBagTemplate, ANIM_TAG_ITEM_BAG, gOamData_AffineDouble_ObjNormal_32x32, sAnims_MonoStill, AnimMonotypeKnocked);

// Palettes, in the order of each picture's colours.
static const u16 sMoonBallPalette[16] =
{
    [1] = RGB(31, 28, 31), [2] = RGB(31, 25, 31), [3] = RGB(31, 22, 30), [4] = RGB(31, 19, 29), [5] = RGB(31, 17, 27),
    [6] = RGB(31, 15, 26), [7] = RGB(31, 13, 25), [8] = RGB(30, 11, 23), [9] = RGB(29, 9, 22), [10] = RGB(27, 7, 20),
    [11] = RGB(25, 6, 18), [12] = RGB(23, 5, 17),
};
static const u16 sMoonRingPalette[16] = {[4] = RGB(31, 31, 31), [6] = RGB(31, 20, 28), [7] = RGB(30, 9, 22)};
static const u16 sMoonGlintPalette[16] =
{
    [1] = RGB(31, 31, 31), [2] = RGB(31, 29, 31), [3] = RGB(31, 26, 30), [4] = RGB(31, 23, 29), [5] = RGB(31, 20, 28),
    [6] = RGB(31, 17, 27), [7] = RGB(31, 14, 25), [8] = RGB(30, 12, 24), [9] = RGB(28, 10, 22), [10] = RGB(26, 8, 20),
    [11] = RGB(24, 7, 19), [12] = RGB(20, 5, 16),
};
static const u16 sMoonSplatPalette[16] = {[2] = RGB(29, 7, 21), [3] = RGB(31, 17, 27), [4] = RGB(31, 29, 31)};
static const u16 sWavePalette[16] = {[1] = RGB(3, 9, 0), [2] = RGB(7, 16, 0), [3] = RGB(14, 24, 0), [4] = RGB(27, 31, 4)};
static const u16 sNoisePalette[16] =
{
    [1] = RGB(31, 31, 31), [2] = RGB(30, 31, 23), [3] = RGB(28, 31, 15), [4] = RGB(25, 31, 7), [5] = RGB(22, 30, 2),
    [6] = RGB(18, 27, 0), [7] = RGB(14, 23, 0), [8] = RGB(11, 20, 0), [9] = RGB(9, 17, 0), [10] = RGB(7, 14, 0),
    [11] = RGB(5, 11, 0), [12] = RGB(3, 8, 0),
};
static const u16 sBuzzRingPalette[16] = {[4] = RGB(31, 31, 20), [6] = RGB(21, 30, 0), [7] = RGB(9, 18, 0)};
static const u16 sBuzzSplatPalette[16] = {[2] = RGB(9, 18, 0), [3] = RGB(21, 29, 3), [4] = RGB(30, 31, 21)};
// Dark: black and violet with a pale edge.
static const u16 sDarkSplatPalette[16] = {[2] = RGB(29, 18, 31), [3] = RGB(9, 0, 15), [4] = RGB(16, 3, 23)};
static const u16 sDarkHandPalette[16] =
{
    [1] = RGB(31, 24, 31), [2] = RGB(24, 12, 29), [3] = RGB(20, 7, 27), [4] = RGB(17, 4, 24), [5] = RGB(14, 2, 21),
    [6] = RGB(12, 1, 18), [7] = RGB(10, 0, 15), [8] = RGB(8, 0, 12), [9] = RGB(6, 0, 10), [10] = RGB(5, 0, 8),
    [11] = RGB(4, 0, 7), [12] = RGB(3, 0, 5), [13] = RGB(2, 0, 4),
};
static const u16 sDarkSmokePalette[16] =
{
    [1] = RGB(2, 0, 4), [2] = RGB(8, 1, 13), [3] = RGB(17, 5, 24), [4] = RGB(29, 22, 31), [5] = RGB(14, 3, 20),
    [6] = RGB(11, 2, 17), [7] = RGB(9, 1, 14), [8] = RGB(7, 0, 11), [9] = RGB(5, 0, 8), [10] = RGB(3, 0, 6),
};
static const u16 sDarkGlintPalette[16] =
{
    [1] = RGB(31, 27, 31), [2] = RGB(27, 15, 31), [3] = RGB(23, 8, 29), [4] = RGB(19, 4, 26), [5] = RGB(15, 2, 22),
    [6] = RGB(12, 1, 19), [7] = RGB(10, 0, 16), [8] = RGB(8, 0, 13), [9] = RGB(6, 0, 11), [10] = RGB(5, 0, 9),
    [11] = RGB(4, 0, 7), [12] = RGB(2, 0, 4),
};
static const u16 sDarkSwipePalette[16] =
{
    [1] = RGB(31, 31, 31), [2] = RGB(29, 21, 31), [3] = RGB(25, 14, 30), [4] = RGB(21, 7, 27), [5] = RGB(14, 3, 20),
    [6] = RGB(9, 1, 14), [7] = RGB(2, 0, 4), [8] = RGB(31, 25, 31), [9] = RGB(24, 13, 29), [10] = RGB(18, 6, 25),
    [11] = RGB(12, 3, 19), [12] = RGB(7, 1, 12),
};
// The thing knocked off: a leather pouch, so that it is seen against the dimmed field.
static const u16 sBagPalette[16] =
{
    [1] = RGB(31, 31, 24), [2] = RGB(31, 27, 12), [3] = RGB(30, 23, 7), [4] = RGB(27, 19, 4), [5] = RGB(23, 15, 3),
    [6] = RGB(19, 11, 2), [7] = RGB(13, 7, 1), [8] = RGB(6, 3, 0),
};
static const u16 sCracklePalette[16] =
{
    [1] = RGB(31, 31, 31), [2] = RGB(31, 31, 24), [3] = RGB(31, 31, 16), [4] = RGB(31, 31, 7), [5] = RGB(31, 29, 0),
    [6] = RGB(31, 26, 0), [7] = RGB(30, 22, 0), [8] = RGB(28, 18, 0), [9] = RGB(25, 14, 0), [10] = RGB(21, 10, 0),
};

// The splats' own colours, changed for this move: every splat on the screen takes them.
static void TintSplats(const u16 *palette)
{
    u32 slot = IndexOfSpritePaletteTag(ANIM_TAG_IMPACT);

    if (slot != 0xFF)
        LoadPalette(palette, OBJ_PLTT_ID(slot), PLTT_SIZE_4BPP);
}

static void CreateTintedSplat(s32 x, s32 y, u32 size, const u16 *palette)
{
    CreateHitSplat(x, y, size);
    TintSplats(palette);
}

#define sTimer  data[0]

// Moonblast: the ball of moonlight swells before the user, flies into the foe and bursts.
#define MOON_GROW_FRAMES  26
#define MOON_FLY_FRAMES   10
#define MOON_BURST_FRAMES 11

static void AnimMonotypeMoonBall(struct Sprite *sprite)
{
    s32 t = ++sprite->sTimer;
    s32 x, y, targetX, targetY, size;

    GetUserMouth(&x, &y);
    GetTargetMiddle(&targetX, &targetY);
    if (t <= MOON_GROW_FRAMES)
    {
        size = 12 + t * 60 / MOON_GROW_FRAMES + ((t & 4) ? 5 : 0);
        sprite->x = x;
        sprite->y = y;
        sprite->x2 = t > MOON_GROW_FRAMES / 2 ? ((t & 2) ? 1 : -1) : 0;
    }
    else if (t <= MOON_GROW_FRAMES + MOON_FLY_FRAMES)
    {
        s32 step = t - MOON_GROW_FRAMES;
        // Slow off the mark, then fast.
        s32 part = (step * MOON_FLY_FRAMES + step * step) * 64 / (MOON_FLY_FRAMES * MOON_FLY_FRAMES);

        size = 72 + step * 2;
        sprite->x2 = 0;
        sprite->x = x + (targetX - x) * part / 128;
        sprite->y = y + (targetY - y) * part / 128;
        if (step < MOON_FLY_FRAMES)
        {
            struct Sprite *petal = CreateParticle(&sPetalTemplate, sprite->x, sprite->y + ((step & 1) ? 12 : -12),
                                                  0, (step & 1) ? 16 : -16, 0, 12);

            if (petal != NULL)
                SizeAndTurn(petal, 200, 200, step * 40);
        }
    }
    else
    {
        s32 since = t - MOON_GROW_FRAMES - MOON_FLY_FRAMES;

        size = min(92 + since * 16, 190);
        sprite->oam.objMode = ST_OAM_OBJ_BLEND; // thins away, so that the foe is seen through it
        sprite->x = targetX;
        sprite->y = targetY;
        if (since >= MOON_BURST_FRAMES)
        {
            DestroyAnimSprite(sprite);
            return;
        }
    }
    FitSize(sprite, size, size);
}

#undef sTimer

void AnimTask_MonotypeMoonBall(u8 taskId)
{
    s32 x, y;
    struct Sprite *sprite;

    GetUserMouth(&x, &y);
    sprite = CreateRockSprite(&sMoonBallTemplate, x, y, 2);
    if (sprite != NULL)
    {
        Recolor(sprite, sMoonBallPalette);
        FitSize(sprite, 12, 12);
    }
    DestroyAnimVisualTask(taskId);
}

// Light drawn out of the moon into the user's ball. args: x, y of the moon
void AnimTask_MonotypeMoonGather(u8 taskId)
{
    static const s8 sFrom[][2] = {{-20, -6}, {18, 10}, {4, -22}, {-10, 18}, {22, -12}, {-24, 6}, {8, 20}, {-4, -14}};
    s16 *data = gTasks[taskId].data;
    s32 time = data[0]++;
    s32 x, y;

    if (time == 0)
    {
        data[1] = gBattleAnimArgs[0];
        data[2] = gBattleAnimArgs[1];
    }
    if ((time & 1) == 0)
    {
        u32 i = time / 2 % ARRAY_COUNT(sFrom);
        s32 fromX = data[1] + sFrom[i][0];
        s32 fromY = data[2] + sFrom[i][1];
        struct Sprite *sprite;

        GetUserMouth(&x, &y);
        sprite = CreateParticle(&sGlintTemplate, fromX, fromY, (x - fromX) * 16 / 11, (y - fromY) * 16 / 11, 0, 11);
        if (sprite != NULL)
            Recolor(sprite, sMoonGlintPalette);
    }
    if (time >= 18)
        DestroyAnimVisualTask(taskId);
}

// The blast: rings, petals and sparks thrown all round, and splats.
void AnimTask_MonotypeMoonBurst(u8 taskId)
{
    static const s8 sAway[][2] =
    {
        {-72, -44}, {70, -50}, {-84, 12}, {86, 6}, {-40, -76}, {38, -72}, {-52, 46}, {54, 42}, {0, -90}, {4, 62},
    };
    s32 x, y;
    u32 i;

    GetTargetMiddle(&x, &y);
    for (i = 0; i < ARRAY_COUNT(sAway); i++)
    {
        struct Sprite *sprite = CreateParticle((i & 1) ? &sGlintTemplate : &sPetalTemplate, x + sAway[i][0] / 6,
                                               y + sAway[i][1] / 6, sAway[i][0], sAway[i][1], 2, 22);

        if (sprite == NULL)
            continue;
        if (i & 1)
            Recolor(sprite, sMoonGlintPalette);
        else
            SizeAndTurn(sprite, 200, 200, i * 30);
    }
    CreateGrowing(&sRingTemplate, x, y, 3, 30, 30, 190, 190, 14, sMoonRingPalette);
    CreateTintedSplat(x, y, 0, sMoonSplatPalette);
    DestroyAnimVisualTask(taskId);
}

// A smaller burst of the same light beside the first. args: x, y from the target's middle
void AnimTask_MonotypeMoonPop(u8 taskId)
{
    s32 x, y;

    GetTargetMiddle(&x, &y);
    x += gBattleAnimArgs[0];
    y += gBattleAnimArgs[1];
    CreateGrowing(&sMoonBallTemplate, x, y, 1, 14, 14, 46, 46, 9, sMoonBallPalette);
    CreateGrowing(&sRingTemplate, x, y, 3, 20, 20, 90, 90, 12, sMoonRingPalette);
    DestroyAnimVisualTask(taskId);
}

// Bug Buzz: jagged rings of sound that run from the user into the foe, growing as they go.
#define WAVE_FRAMES 13

#define sTimer  data[0]

static void AnimMonotypeWave(struct Sprite *sprite)
{
    s32 t = ++sprite->sTimer;
    s32 x, y, targetX, targetY, size;

    GetUserMouth(&x, &y);
    GetTargetMiddle(&targetX, &targetY);
    if (t > WAVE_FRAMES + 2)
    {
        DestroyAnimSprite(sprite);
        return;
    }
    sprite->x = x + (targetX - x) * t / WAVE_FRAMES;
    sprite->y = y + (targetY - y) * t / WAVE_FRAMES + ((t & 2) ? 2 : -2);
    size = 35 + t * 75 / WAVE_FRAMES + ((t & 1) ? 8 : 0);
    // The picture stands upright: a quarter turn from the way it flies.
    SizeAndTurn(sprite, size, size, TurnTowards(targetX - x, targetY - y) + 64);
}

#undef sTimer

// args: how many rings, one every four frames
void AnimTask_MonotypeBuzzWaves(u8 taskId)
{
    s16 *data = gTasks[taskId].data;
    s32 time = data[0]++;

    if (time == 0)
        data[1] = gBattleAnimArgs[0];
    if ((time & 3) == 0)
    {
        s32 x, y;
        struct Sprite *sprite;

        GetUserMouth(&x, &y);
        sprite = CreateRockSprite(&sWaveTemplate, x, y, 3);
        if (sprite != NULL)
        {
            Recolor(sprite, sWavePalette);
            SizeAndTurn(sprite, 35, 35, 64);
        }
    }
    if (time >= (data[1] - 1) * 4)
        DestroyAnimVisualTask(taskId);
}

// The noise crackling over the foe while the waves hit it. args: frames
void AnimTask_MonotypeBuzzNoise(u8 taskId)
{
    static const s8 sAt[][2] = {{-20, -12}, {18, 10}, {12, -22}, {-16, 16}, {22, -6}, {-24, 2}, {2, 22}, {-4, -26}};
    s16 *data = gTasks[taskId].data;
    s32 time = data[0]++;
    s32 x, y;

    if (time == 0)
        data[1] = gBattleAnimArgs[0];
    if ((time % 3) == 0)
    {
        u32 i = time / 3 % ARRAY_COUNT(sAt);
        struct Sprite *sprite;

        GetTargetMiddle(&x, &y);
        sprite = CreateParticle(&sNoiseTemplate, x + sAt[i][0], y + sAt[i][1], 0, 0, 0, 9);
        if (sprite != NULL)
        {
            Recolor(sprite, sNoisePalette);
            sprite->hFlip = i & 1;
        }
    }
    if (time >= data[1])
        DestroyAnimVisualTask(taskId);
}

// The last, loudest note: it bursts out of the foe.
void AnimTask_MonotypeBuzzBurst(u8 taskId)
{
    static const s8 sAway[][2] = {{-64, -40}, {64, -40}, {-80, 14}, {80, 14}, {-30, -70}, {30, -70}};
    s32 x, y;
    u32 i;

    GetTargetMiddle(&x, &y);
    for (i = 0; i < ARRAY_COUNT(sAway); i++)
    {
        struct Sprite *sprite = CreateParticle(&sNoiseTemplate, x + sAway[i][0] / 5, y + sAway[i][1] / 5,
                                               sAway[i][0], sAway[i][1], 0, 17);

        if (sprite == NULL)
            continue;
        Recolor(sprite, sNoisePalette);
        sprite->hFlip = sAway[i][0] < 0;
    }
    CreateGrowing(&sRingTemplate, x, y, 3, 30, 30, 190, 190, 13, sBuzzRingPalette);
    CreateGrowing(&sRingTemplate, x, y, 4, 24, 24, 160, 160, 13, sBuzzRingPalette);
    CreateTintedSplat(x, y, 0, sBuzzSplatPalette);
    DestroyAnimVisualTask(taskId);
}

// Sharp dark sparks thrown off a blow. args: how many of the eight ways, how fast in percent
static void CreateDarkSparks(s32 x, s32 y, u32 count, s32 speed)
{
    static const s8 sAway[][2] = {{58, -50}, {74, -6}, {46, 38}, {16, -78}, {-52, -44}, {-70, 4}, {-30, -72}, {-40, 34}};
    s32 direction = -DirectionToAttacker(); // the first ones fly on, away from the user
    u32 i;

    for (i = 0; i < count && i < ARRAY_COUNT(sAway); i++)
    {
        s32 velocityX = direction * sAway[i][0] * speed / 100;
        s32 velocityY = sAway[i][1] * speed / 100;
        struct Sprite *sprite = CreateParticle(&sGlintTemplate, x + direction * sAway[i][0] / 7, y + sAway[i][1] / 7,
                                               velocityX, velocityY, 2, 15);

        if (sprite != NULL)
            Recolor(sprite, sDarkGlintPalette);
    }
}

// Foul Play: a hand takes hold of the foe, drags its shadow out of it and swings the shadow back into it.
#define SHADOW_TAG         0xD700 // a palette of our own, freed with the shadow
#define SHADOW_PULL_FRAMES 13
#define SHADOW_REAR_FRAMES 9
#define SHADOW_SWING_FRAMES 5
#define SHADOW_FADE_FRAMES 8
#define SHADOW_REACH       54

#define sTimer  data[0]
#define sBaseX  data[1]
#define sBaseY  data[2]

static void AnimMonotypeShadow(struct Sprite *sprite)
{
    s32 t = ++sprite->sTimer;
    s32 out, up = 0;

    if (t <= SHADOW_PULL_FRAMES)
    {
        out = SHADOW_REACH * t * (2 * SHADOW_PULL_FRAMES - t) / (SHADOW_PULL_FRAMES * SHADOW_PULL_FRAMES);
        up = 14 * t / SHADOW_PULL_FRAMES;
    }
    else if (t <= SHADOW_PULL_FRAMES + SHADOW_REAR_FRAMES)
    {
        out = SHADOW_REACH + (t - SHADOW_PULL_FRAMES) + ((t & 2) ? 2 : -2);
        up = 14;
    }
    else if (t <= SHADOW_PULL_FRAMES + SHADOW_REAR_FRAMES + SHADOW_SWING_FRAMES)
    {
        s32 step = t - SHADOW_PULL_FRAMES - SHADOW_REAR_FRAMES;
        s32 from = SHADOW_REACH + SHADOW_REAR_FRAMES;

        out = from - (from + 6) * step * step / (SHADOW_SWING_FRAMES * SHADOW_SWING_FRAMES);
        up = 14 - 14 * step / SHADOW_SWING_FRAMES;
    }
    else
    {
        out = -6;
        sprite->invisible = t & 1;
    }
    sprite->x2 = sprite->sBaseX + DirectionToAttacker() * out;
    // A back sprite never goes up: its cut edge would show.
    sprite->y2 = sprite->sBaseY - (IsOnPlayerSide(gBattleAnimTarget) ? 0 : up);
    if (t >= SHADOW_PULL_FRAMES + SHADOW_REAR_FRAMES + SHADOW_SWING_FRAMES + SHADOW_FADE_FRAMES)
    {
        FreeSpritePaletteByTag(SHADOW_TAG);
        DestroySpriteWithActiveSheet(sprite); // the tiles and the matrix are the foe's
        gAnimVisualTaskCount--;
    }
}

void AnimTask_MonotypeShadow(u8 taskId)
{
    u32 spriteId = GetAnimBattlerSpriteId(ANIM_TARGET);
    u32 i, slot, copy;

    if (spriteId == SPRITE_NONE)
    {
        DestroyAnimVisualTask(taskId);
        return;
    }
    slot = AllocSpritePalette(SHADOW_TAG);
    for (copy = 0; copy < MAX_SPRITES && gSprites[copy].inUse; copy++)
        ;
    if (slot != 0xFF && copy < MAX_SPRITES)
    {
        struct Sprite *sprite = &gSprites[copy];
        u16 colors[16];
        u32 from = OBJ_PLTT_ID(gSprites[spriteId].oam.paletteNum);

        // The foe's own colours, drowned in dark violet.
        for (i = 0; i < 16; i++)
        {
            u32 color = gPlttBufferUnfaded[from + i];
            u32 light = ((color & 31) + ((color >> 5) & 31) + ((color >> 10) & 31)) / 3;

            colors[i] = RGB(light * light / 90 + 1, 0, light * light / 56 + 3);
        }
        LoadPalette(colors, OBJ_PLTT_ID(slot), PLTT_SIZE_4BPP);
        *sprite = gSprites[spriteId];
        sprite->usingSheet = TRUE;
        sprite->oam.paletteNum = slot;
        sprite->oam.objMode = ST_OAM_OBJ_BLEND;
        sprite->subpriority = gSprites[spriteId].subpriority - 1;
        sprite->callback = AnimMonotypeShadow;
        sprite->invisible = FALSE;
        sprite->sTimer = 0;
        sprite->sBaseX = gSprites[spriteId].x2;
        sprite->sBaseY = gSprites[spriteId].y2;
        gAnimVisualTaskCount++;
    }
    else if (slot != 0xFF)
    {
        FreeSpritePaletteByTag(SHADOW_TAG);
    }
    DestroyAnimVisualTask(taskId);
}

#undef sTimer
#undef sBaseX
#undef sBaseY

// The dark hand that closes on the foe.
void AnimTask_MonotypeGrabHand(u8 taskId)
{
    s32 x, y;

    GetTargetMiddle(&x, &y);
    CreateGrowing(&sHandTemplate, x, y, 1, 190, 190, 90, 90, 13, sDarkHandPalette);
    DestroyAnimVisualTask(taskId);
}

// The shadow strikes home: dark smoke, sparks and splats.
void AnimTask_MonotypeDarkBurst(u8 taskId)
{
    static const s8 sClouds[][3] = {{0, 0, 100}, {-20, -12, 70}, {22, 10, 70}}; // x, y, size in percent of 64 pixels
    s32 x, y;
    u32 i;

    GetTargetMiddle(&x, &y);
    for (i = 0; i < ARRAY_COUNT(sClouds); i++)
    {
        s32 size = sClouds[i][2] * 2;

        CreateGrowing(&sSmokeTemplate, x + sClouds[i][0], y + sClouds[i][1], 3, size / 2, size / 2, size, size, 15,
                      sDarkSmokePalette);
    }
    CreateDarkSparks(x, y, 8, 100);
    CreateTintedSplat(x, y, 0, sDarkSplatPalette);
    CreateTintedSplat(x - 18, y + 14, 2, sDarkSplatPalette);
    CreateTintedSplat(x + 18, y - 14, 2, sDarkSplatPalette);
    DestroyAnimVisualTask(taskId);
}

// Knock Off: a broad dark swipe across the foe.
#define sTimer  data[0]

static void AnimMonotypeSwipe(struct Sprite *sprite)
{
    s32 t = ++sprite->sTimer;
    s32 direction = -DirectionToAttacker();

    // It drives on a little past where it cut.
    sprite->x2 = direction * (min(t, 10) - 5);
    sprite->y2 = min(t, 10) - 5;
    if (t > 11)
        sprite->invisible = t & 1;
    if (t >= 16)
        DestroyAnimSprite(sprite);
}

#undef sTimer

void AnimTask_MonotypeSwipe(u8 taskId)
{
    s32 x, y;
    struct Sprite *sprite;
    s32 direction = -DirectionToAttacker();

    GetTargetMiddle(&x, &y);
    sprite = CreateRockSprite(&sSwipeTemplate, x + direction * 6, y, 2);
    if (sprite != NULL)
    {
        Recolor(sprite, sDarkSwipePalette);
        // The picture's cut runs from the upper left to the lower right: flattened, to go across.
        SizeAndTurn(sprite, direction * 200, 200, -direction * 16);
    }
    DestroyAnimVisualTask(taskId);
}

// What is knocked loose tumbles up and away, turning.
#define sTimer      data[0]
#define sVelocityY  data[1] // 16ths of a pixel
#define sPosY       data[2]

static void AnimMonotypeKnocked(struct Sprite *sprite)
{
    s32 t = ++sprite->sTimer;
    s32 direction = -DirectionToAttacker();

    sprite->sVelocityY += 8;
    sprite->sPosY += sprite->sVelocityY;
    sprite->x += direction * 2;
    sprite->x2 = direction * t / 2;
    sprite->y = sprite->sPosY / 16;
    SizeAndTurn(sprite, 145, 145, direction * t * 14);
    if (t > 17)
        sprite->invisible = t & 1;
    if (t >= 22)
        DestroyAnimSprite(sprite);
}

#undef sTimer
#undef sVelocityY
#undef sPosY

// The blow lands: dark sparks, and whatever the foe was holding flies off.
void AnimTask_MonotypeKnockAway(u8 taskId)
{
    s32 direction = -DirectionToAttacker();
    s32 x, y;

    GetTargetMiddle(&x, &y);
    CreateDarkSparks(x, y, 6, 90);
    CreateTintedSplat(x, y, 0, sDarkSplatPalette);
    CreateTintedSplat(x + direction * 16, y - 12, 2, sDarkSplatPalette);
    // The pouch only for a foe that holds something and can lose it: it must not tell of an item that is not there.
    if (!IsContest() && gBattleMons[gBattleAnimTarget].item != ITEM_NONE && !gBattleMons[gBattleAnimTarget].volatiles.substitute
     && GetBattlerAbility(gBattleAnimTarget) != ABILITY_STICKY_HOLD)
    {
        struct Sprite *bag = CreateRockSprite(&sBagTemplate, x, y - 6, 1);

        if (bag != NULL)
        {
            Recolor(bag, sBagPalette);
            bag->data[1] = -88;
            bag->data[2] = bag->y * 16;
            SizeAndTurn(bag, 145, 145, 0);
        }
    }
    DestroyAnimVisualTask(taskId);
}

// Spark: arcs of current that jump about a battler, wherever it is just now.
// args: ANIM_ATTACKER or ANIM_TARGET, frames
void AnimTask_MonotypeCrackle(u8 taskId)
{
    static const s8 sAt[][2] = {{-18, -10}, {20, 8}, {6, -22}, {-14, 18}, {22, -12}, {-24, 6}, {10, 20}, {-6, -4}};
    s16 *data = gTasks[taskId].data;
    s32 time = data[0]++;
    enum BattlerId battler;
    u32 spriteId;

    if (time == 0)
    {
        data[1] = gBattleAnimArgs[0];
        data[2] = gBattleAnimArgs[1];
    }
    battler = data[1] == ANIM_ATTACKER ? gBattleAnimAttacker : gBattleAnimTarget;
    spriteId = GetAnimBattlerSpriteId(data[1]);
    if ((time & 1) == 0 && spriteId != SPRITE_NONE)
    {
        u32 i = time / 2 % ARRAY_COUNT(sAt);
        s32 x = GetBattlerSpriteCoord(battler, BATTLER_COORD_X_2) + gSprites[spriteId].x2 + sAt[i][0];
        s32 y = GetBattlerSpriteCoord(battler, BATTLER_COORD_Y_PIC_OFFSET) + gSprites[spriteId].y2 + sAt[i][1];
        bool32 big = (i & 1) == 0;
        struct Sprite *sprite = CreateParticle(big ? &sCrackleTemplate : &sArcTemplate, x, y, 0, 0, 0, big ? 7 : 9);

        if (sprite != NULL)
        {
            sprite->subpriority = 2;
            if (big)
            {
                Recolor(sprite, sCracklePalette);
                SizeAndTurn(sprite, 130, 130, i * 40);
            }
            else
            {
                sprite->hFlip = sAt[i][0] < 0;
            }
        }
    }
    if (time >= data[2])
        DestroyAnimVisualTask(taskId);
}

// The charge lands: a ball of current and bolts thrown off it.
void AnimTask_MonotypeSparkHit(u8 taskId)
{
    static const s8 sBolts[][2] = {{-70, -38}, {70, -38}, {-84, 16}, {84, 16}, {-28, -74}, {28, -74}, {-40, 50}, {40, 50}};
    s32 x, y;
    u32 i;

    GetTargetMiddle(&x, &y);
    CreateGrowing(&sCrackleTemplate, x, y, 2, 110, 110, 200, 200, 13, sCracklePalette);
    for (i = 0; i < ARRAY_COUNT(sBolts); i++)
    {
        struct Sprite *sprite = CreateParticle(&sArcTemplate, x + sBolts[i][0] / 5, y + sBolts[i][1] / 5,
                                               sBolts[i][0], sBolts[i][1], 0, 16);

        if (sprite != NULL)
            sprite->hFlip = sBolts[i][0] < 0;
    }
    CreateHitSplat(x, y, 0);
    CreateHitSplat(x - 18, y + 12, 2);
    CreateHitSplat(x + 18, y - 12, 2);
    DestroyAnimVisualTask(taskId);
}
