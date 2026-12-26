#include "global.h"
#include "battle_anim.h"
#include "decompress.h"
#include "malloc.h"
#include "palette.h"
#include "sound.h"
#include "task.h"
#include "trig.h"
#include "constants/battle_anim.h"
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

#define tPath    data[0]
#define tBattler data[1]
#define tKey     data[2]
#define tFrame   data[3]
#define tFromX   data[4]
#define tFromY   data[5]
#define tSprite  data[6]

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
    const struct MonotypeMonKey *key = &sMonPaths[tPath][tKey];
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

// args: ANIM_ATTACKER or ANIM_TARGET, one of the paths above
void AnimTask_MonotypeMoveMon(u8 taskId)
{
    s16 *data = gTasks[taskId].data;

    tBattler = gBattleAnimArgs[0];
    tPath = gBattleAnimArgs[1];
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

#undef tPath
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
