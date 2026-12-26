#include "global.h"
#include "battle_anim.h"
#include "decompress.h"
#include "malloc.h"
#include "palette.h"
#include "sound.h"
#include "task.h"
#include "constants/battle_anim.h"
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

    if (!GetRockTarget(gBattleAnimArgs[0], &battler))
    {
        DestroyAnimVisualTask(taskId);
        return;
    }
    PrepareAffineAnimInTaskData(&gTasks[taskId], GetAnimBattlerSpriteId(gBattleAnimArgs[0]),
                                gBattleAnimArgs[1] == 0 ? sAffineAnim_Squeeze : sAffineAnim_Flatten);
    gTasks[taskId].func = AnimTask_MonotypeSquashStep;
}
