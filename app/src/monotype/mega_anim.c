#include "global.h"
#include "battle.h"
#include "battle_anim.h"
#include "battle_bg.h"
#include "battle_gfx_sfx_util.h"
#include "battle_gimmick.h"
#include "battle_message.h"
#include "gpu_regs.h"
#include "line_break.h"
#include "m4a.h"
#include "monotype.h"
#include "palette.h"
#include "sound.h"
#include "sprite.h"
#include "string_util.h"
#include "task.h"
#include "test_runner.h"
#include "text.h"
#include "trig.h"
#include "constants/battle_anim.h"
#include "constants/battle_string_ids.h"
#include "constants/rgb.h"
#include "constants/songs.h"

// Mega Evolution, in three acts that data/battle_anim_scripts.s plays one after the other
// (gBattleAnimGeneral_MegaEvolution):
//   Charge  the field goes dark, energy closes in on the Pokémon, it swells and turns into light; all goes white
//   Reveal  the new form alone, large, before a burst in its type's colour, with its cry and the Mega symbol
//   Land    white clears, it drops back to its place and the ground shakes
// Drawn with the game's own pictures, recoloured here; no new art.
// Every act ends with a white field and the next one starts from it, so the pictures can be changed unseen.

#define FULL_SIZE 100 // sizes are in percent

// How far the field goes to the dark colour while the Pokémon charges (of 16).
#define CHARGE_DARK 13

static void AnimMegaRing(struct Sprite *sprite);
static void AnimMegaOrb(struct Sprite *sprite);
static void AnimMegaSpark(struct Sprite *sprite);
static void AnimMegaSymbol(struct Sprite *sprite);
static void AnimTask_MegaChargeStep(u8 taskId);
static void AnimTask_MegaRevealStep(u8 taskId);
static void AnimTask_MegaLandStep(u8 taskId);

static const union AnimCmd sAnim_Whole[] = {ANIMCMD_FRAME(0, 1), ANIMCMD_END};
static const union AnimCmd *const sAnims_Whole[] = {sAnim_Whole};

// The Mega particles' sheet: seven balls of 8x8 in the symbol's colours, then one large one of 16x16.
static const union AnimCmd sAnim_LargeBall[] = {ANIMCMD_FRAME(8, 1), ANIMCMD_END};
static const union AnimCmd *const sAnims_LargeBall[] = {sAnim_LargeBall};

static const struct SpriteTemplate sRingTemplate =
{
    .tileTag = ANIM_TAG_THIN_RING,
    .paletteTag = ANIM_TAG_THIN_RING,
    .oam = &gOamData_AffineDouble_ObjNormal_64x64,
    .anims = sAnims_Whole,
    .callback = AnimMegaRing,
};

static const struct SpriteTemplate sOrbTemplate =
{
    .tileTag = ANIM_TAG_MEGA_PARTICLES,
    .paletteTag = ANIM_TAG_MEGA_PARTICLES,
    .oam = &gOamData_AffineDouble_ObjNormal_16x16,
    .anims = sAnims_LargeBall,
    .callback = AnimMegaOrb,
};

static const struct SpriteTemplate sSparkTemplate =
{
    .tileTag = ANIM_TAG_MEGA_PARTICLES,
    .paletteTag = ANIM_TAG_MEGA_PARTICLES,
    .oam = &gOamData_AffineOff_ObjNormal_16x16,
    .anims = sAnims_LargeBall,
    .callback = AnimMegaSpark,
};

static const struct SpriteTemplate sStoneTemplate =
{
    .tileTag = ANIM_TAG_MEGA_STONE,
    .paletteTag = ANIM_TAG_MEGA_STONE,
    .oam = &gOamData_AffineDouble_ObjNormal_64x64,
    .anims = sAnims_Whole,
    .callback = AnimMegaSymbol,
};

static const struct SpriteTemplate sSymbolTemplate =
{
    .tileTag = ANIM_TAG_MEGA_SYMBOL,
    .paletteTag = ANIM_TAG_MEGA_SYMBOL,
    .oam = &gOamData_AffineDouble_ObjNormal_32x32,
    .anims = sAnims_Whole,
    .callback = AnimMegaSymbol,
};

static u16 MixColors(u32 from, u32 to, s32 part, s32 whole)
{
    s32 r = GET_R(from), g = GET_G(from), b = GET_B(from);

    r += ((s32)GET_R(to) - r) * part / whole;
    g += ((s32)GET_G(to) - g) * part / whole;
    b += ((s32)GET_B(to) - b) * part / whole;
    return RGB(r, g, b);
}

// The player's Pokémon burst in their team's colour, everyone else's in that of their own first type.
static u16 GetMegaColor(void)
{
    u32 color = GetMonotypeRimColor(gBattleAnimAttacker);

    if (color == RGB_BLACK)
        color = GetMonotypeRimColorOfType(GetSpeciesType(gBattleMons[gBattleAnimAttacker].species, 0));
    return color != RGB_BLACK ? color : RGB(24, 16, 31);
}

static u32 GetUserPalette(void)
{
    return 1u << (16 + gBattleAnimAttacker);
}

// The field and everyone on it but the user.
static u32 GetFieldPalettes(void)
{
    u32 i, palettes = UnpackSelectedBattlePalettes(F_PAL_BG);

    for (i = 0; i < gBattlersCount; i++)
    {
        if (i != gBattleAnimAttacker && IsBattlerSpriteVisible(i))
            palettes |= 1u << (16 + i);
    }
    return palettes;
}

static void WhiteOut(void)
{
    BlendPalettes(GetFieldPalettes() | GetUserPalette(), 16, RGB_WHITE);
}

// White by the screen's own brightness, all but the message box: loading a picture takes some frames, and half of
// it shows meanwhile, in whatever colours. Goes up a frame before the loading and down a frame after it.
static void CoverField(bool32 cover)
{
    if (cover)
    {
        SetGpuReg(REG_OFFSET_BLDCNT, BLDCNT_EFFECT_LIGHTEN | BLDCNT_TGT1_BG1 | BLDCNT_TGT1_BG2 | BLDCNT_TGT1_BG3
                                   | BLDCNT_TGT1_OBJ | BLDCNT_TGT1_BD);
        SetGpuReg(REG_OFFSET_BLDY, 16);
    }
    else
    {
        SetGpuReg(REG_OFFSET_BLDCNT, 0);
        SetGpuReg(REG_OFFSET_BLDY, 0);
    }
}

// Size and place of the user's own sprite, from where it normally stands.
static void PoseUser(s32 x2, s32 y2, s32 width, s32 height)
{
    u32 spriteId = gBattlerSpriteIds[gBattleAnimAttacker];

    SetSpriteRotScale(spriteId, 0x100 * FULL_SIZE / width, 0x100 * FULL_SIZE / height, 0);
    gSprites[spriteId].x2 = x2;
    gSprites[spriteId].y2 = y2;
}

// How far a sprite of this size has to go up for its lower edge to stay where it was. A back sprite is cut off
// there, behind the message box.
static s32 KeepFeet(s32 height)
{
    return -(MON_PIC_HEIGHT / 2) * (height - FULL_SIZE) / FULL_SIZE;
}

static void GetUserMiddle(s32 *x, s32 *y)
{
    *x = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X);
    *y = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET);
    if (IsOnPlayerSide(gBattleAnimAttacker))
        *y -= 8; // the middle of what the message box leaves in view
}

// A sprite made from C counts as part of the animation, so that waitforvisualfinish waits for it.
static struct Sprite *CreateMegaSprite(const struct SpriteTemplate *template, s32 x, s32 y, u32 subpriority)
{
    u32 spriteId;

    if (!TryLoadSpriteAssets(template))
        return NULL;
    spriteId = CreateSprite(template, x, y, subpriority);
    if (spriteId == MAX_SPRITES)
        return NULL;
    gAnimVisualTaskCount++;
    gSprites[spriteId].oam.priority = 1; // before the Pokémon, behind the message box
    return &gSprites[spriteId];
}

static void SetSize(struct Sprite *sprite, s32 percent)
{
    TrySetSpriteRotScale(sprite, TRUE, 0x100 * FULL_SIZE / percent, 0x100 * FULL_SIZE / percent, 0);
}

// Rings: closing in on the user, or thrown off by it.

#define sTimer data[0]
#define sLife  data[1]
#define sFrom  data[2]
#define sTo    data[3]

static void AnimMegaRing(struct Sprite *sprite)
{
    if (++sprite->sTimer >= sprite->sLife)
        DestroyAnimSprite(sprite);
    else
        SetSize(sprite, sprite->sFrom + (sprite->sTo - sprite->sFrom) * sprite->sTimer / sprite->sLife);
}

static void CreateMegaRing(s32 x, s32 y, s32 from, s32 to, s32 life)
{
    u16 palette[16];
    struct Sprite *sprite = CreateMegaSprite(&sRingTemplate, x, y, 4);

    if (sprite == NULL)
        return;
    sprite->sLife = life;
    sprite->sFrom = from;
    sprite->sTo = to;
    SetSize(sprite, from);
    CpuFill16(MixColors(GetMegaColor(), RGB_WHITE, 3, 4), palette, sizeof(palette));
    LoadPalette(palette, OBJ_PLTT_ID(sprite->oam.paletteNum), PLTT_SIZE_4BPP);
}

#undef sFrom
#undef sTo

// Energy: large balls that fall into the user, small ones that fly out of it.

#define sAngle data[2]
#define sSpeed data[3]
#define sMidX  data[4]
#define sMidY  data[5]

#define ORB_START 84 // pixels from the user

static void AnimMegaOrb(struct Sprite *sprite)
{
    s32 left = sprite->sLife - ++sprite->sTimer;
    s32 distance = ORB_START * left * left / (sprite->sLife * sprite->sLife);

    if (left <= 0)
    {
        DestroyAnimSprite(sprite);
        return;
    }
    // It curls in as it comes closer.
    sprite->x = sprite->sMidX + Sin((sprite->sAngle + sprite->sTimer * 4) & 0xFF, distance);
    sprite->y = sprite->sMidY + Cos((sprite->sAngle + sprite->sTimer * 4) & 0xFF, distance);
    SetSize(sprite, 40 + 120 * left / sprite->sLife);
}

static void CreateMegaOrb(s32 x, s32 y, u32 angle, s32 life)
{
    struct Sprite *sprite = CreateMegaSprite(&sOrbTemplate, x, y, 3);

    if (sprite == NULL)
        return;
    sprite->sLife = life;
    sprite->sAngle = angle & 0xFF;
    sprite->sMidX = x;
    sprite->sMidY = y;
    AnimMegaOrb(sprite);
}

static void AnimMegaSpark(struct Sprite *sprite)
{
    s32 t = ++sprite->sTimer;

    if (t >= sprite->sLife)
    {
        DestroyAnimSprite(sprite);
        return;
    }
    // Thrown out hard, slowing down.
    s32 distance = sprite->sSpeed * (2 * sprite->sLife - t) * t / (sprite->sLife * sprite->sLife);
    sprite->x = sprite->sMidX + Sin(sprite->sAngle, distance);
    sprite->y = sprite->sMidY + Cos(sprite->sAngle, distance);
    sprite->invisible = sprite->x < -8 || sprite->x > DISPLAY_WIDTH + 8 || sprite->y < -8
                     || (t > sprite->sLife - 8 && (t & 1));
}

static void CreateMegaSpark(s32 x, s32 y, u32 angle, s32 reach, s32 life)
{
    struct Sprite *sprite = CreateMegaSprite(&sSparkTemplate, x, y, 3);

    if (sprite == NULL)
        return;
    sprite->sLife = life;
    sprite->sAngle = angle & 0xFF;
    sprite->sSpeed = reach;
    sprite->sMidX = x;
    sprite->sMidY = y;
}

#undef sAngle
#undef sSpeed
#undef sMidX
#undef sMidY

// The Mega symbol on a stone of light: springs up, stays until the field is white again.

#define sFull data[2]

static void AnimMegaSymbol(struct Sprite *sprite)
{
    static const u8 sSpring[] = {20, 60, 95, 118, 122, 114, 104, 97, 95, 97, 100}; // percent of the full size
    u32 t = sprite->sTimer++;

    if (t >= sprite->sLife)
    {
        DestroyAnimSprite(sprite);
        return;
    }
    SetSize(sprite, sprite->sFull * sSpring[min(t, ARRAY_COUNT(sSpring) - 1)] / FULL_SIZE);
}

static struct Sprite *CreateMegaSymbolPart(const struct SpriteTemplate *template, s32 x, s32 y, u32 subpriority, s32 size, s32 life)
{
    struct Sprite *sprite = CreateMegaSprite(template, x, y, subpriority);

    if (sprite == NULL)
        return NULL;
    sprite->sLife = life;
    sprite->sFull = size;
    AnimMegaSymbol(sprite);
    return sprite;
}

// The Mega Stone's picture is a dark, marbled red. Here it is a pale stone of the burst's colour, so that the symbol
// on it can be read. By the picture's own colour numbers: how far from the colour (0) to white (16).
static void CreateMegaSymbol(s32 x, s32 y, s32 life)
{
    static const u8 sShades[16] = {0, 4, 14, 15, 16, 16, 13, 12};
    u16 palette[16];
    u32 i, color = GetMegaColor();
    struct Sprite *stone = CreateMegaSymbolPart(&sStoneTemplate, x, y, 2, 130, life);

    if (stone != NULL)
    {
        for (i = 0; i < ARRAY_COUNT(palette); i++)
            palette[i] = MixColors(color, RGB_WHITE, sShades[i], 16);
        LoadPalette(palette, OBJ_PLTT_ID(stone->oam.paletteNum), PLTT_SIZE_4BPP);
    }
    CreateMegaSymbolPart(&sSymbolTemplate, x, y, 1, 190, life);
}

#undef sTimer
#undef sLife
#undef sFull

#define tTimer  data[0]
#define tHidden data[1] // Reveal: the battlers it has hidden, a bit each
#define tX2     data[2] // where the large picture stands
#define tY2     data[3]

// Act one.

#define CHARGE_FRAMES 72
#define CHARGE_WHITE  9 // of these, the last: the field goes from dark to white

void AnimTask_MonotypeMegaCharge(u8 taskId)
{
    PrepareBattlerSpriteForRotScale(gBattlerSpriteIds[gBattleAnimAttacker], ST_OAM_OBJ_NORMAL);
    gTasks[taskId].func = AnimTask_MegaChargeStep;
    AnimTask_MegaChargeStep(taskId);
}

static void AnimTask_MegaChargeStep(u8 taskId)
{
    static const u8 sRingTimes[] = {6, 24, 38, 49, 57};
    s32 t = ++gTasks[taskId].tTimer;
    s32 white = t - (CHARGE_FRAMES - CHARGE_WHITE);
    u32 i, color = GetMegaColor(), dark = MixColors(RGB_BLACK, color, 1, 5);
    s32 x, y, size, shake;

    GetUserMiddle(&x, &y);

    if (white < 0)
        BlendPalettes(GetFieldPalettes(), min(t, CHARGE_DARK), dark);
    else
        BlendPalettes(GetFieldPalettes(), CHARGE_DARK + (16 - CHARGE_DARK) * white / CHARGE_WHITE,
                      MixColors(dark, RGB_WHITE, white, CHARGE_WHITE));

    // It fills with light, beating faster and faster, until only its outline is left.
    s32 light = t * 15 / (CHARGE_FRAMES - CHARGE_WHITE);
    light += Sin((t * t / 6) & 0xFF, 3);
    BlendPalettes(GetUserPalette(), max(0, min(light, 16)), MixColors(color, RGB_WHITE, t, CHARGE_FRAMES));

    size = FULL_SIZE + t * 22 / CHARGE_FRAMES + Sin((t * t / 6) & 0xFF, 3);
    shake = t < 16 ? 0 : 1 + t / 28;
    PoseUser(t & 2 ? shake : -shake, KeepFeet(size), size, size);

    for (i = 0; i < ARRAY_COUNT(sRingTimes); i++)
    {
        if (t == sRingTimes[i])
        {
            CreateMegaRing(x, y, 200, 15, 18 - i * 2);
            PlaySE12WithPanning(SE_M_MEGA_KICK, BattleAnimAdjustPanning(SOUND_PAN_ATTACKER));
        }
    }
    if (t >= 4 && t < CHARGE_FRAMES - 16 && t % 3 == 0)
        CreateMegaOrb(x, y, t * 37, 20);
    if (t == CHARGE_FRAMES - 16)
        PlaySE12WithPanning(SE_M_SOLAR_BEAM, BattleAnimAdjustPanning(SOUND_PAN_ATTACKER));

    if (t >= CHARGE_FRAMES)
    {
        WhiteOut();
        CoverField(TRUE);
        DestroyAnimVisualTask(taskId);
    }
}

// Act two.

#define REVEAL_FRAMES 92
#define REVEAL_WHITE  6 // of these, the last: white again
#define BURST_X       8   // half of what the picture is wider than the screen, so that it can shake both ways
#define SYMBOL_FRAME  22 // after the second ring is gone
#define LARGE_SIZE    172
#define REVEAL_FOE_X  160 // where a foe comes to; a Pokémon on the player's side stays at the left
#define REVEAL_FOE_Y  60
#define REVEAL_OWN_X  78

// The burst behind the new form: the picture of the impact moves, from its hot reds and yellows to one colour's.
static void LoadBurst(u32 color)
{
    // By the picture's own colour numbers: how far from dark (0) over the colour (16) to white (32).
    static const u8 sShades[16] = {8, 9, 11, 13, 16, 19, 22, 27, 32, 20, 3, 4, 6, 8, 3, 3};
    u16 palette[16];
    u32 i;

    LoadMoveBg(IsOnPlayerSide(gBattleAnimAttacker) ? BG_IMPACT_PLAYER : BG_IMPACT_OPPONENT);
    for (i = 0; i < ARRAY_COUNT(palette); i++)
    {
        if (sShades[i] <= 16)
            palette[i] = MixColors(RGB_BLACK, color, sShades[i], 16);
        else
            palette[i] = MixColors(color, RGB_WHITE, sShades[i] - 16, 16);
    }
    LoadPalette(palette, BG_PLTT_ID(2), PLTT_SIZE_4BPP);
    WhiteOut();
}

// "... has Mega Evolved into ...!" comes up with the new form. The battle script prints the same line again after
// the animation, which changes nothing on the screen.
static void PrintMegaLine(void)
{
    if (gTestRunnerEnabled || GetActiveGimmick(gBattleAnimAttacker) != GIMMICK_MEGA)
        return;
    BattleStringExpandPlaceholdersToDisplayedString(gBattleStringsTable[STRINGID_MEGAEVOEVOLVED]);
    BattlePutTextOnWindow(gDisplayedStringBattle, GetMonotypeMessageWindow(STRINGID_MEGAEVOEVOLVED));
}

void AnimTask_MonotypeMegaReveal(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    struct Sprite *user = &gSprites[gBattlerSpriteIds[gBattleAnimAttacker]];
    u32 i;

    HandleSpeciesGfxDataChange(gBattleAnimAttacker, gBattleAnimTarget, SPECIES_GFX_CHANGE_FORM_CHANGE);
    WhiteOut();
    LoadBurst(GetMegaColor());
    for (i = 0; i < gBattlersCount; i++)
    {
        if (i != gBattleAnimAttacker && IsBattlerSpriteVisible(i) && !gSprites[gBattlerSpriteIds[i]].invisible)
        {
            gSprites[gBattlerSpriteIds[i]].invisible = TRUE;
            task->tHidden |= 1 << i;
        }
    }
    PrintMegaLine();

    if (IsOnPlayerSide(gBattleAnimAttacker))
    {
        task->tX2 = REVEAL_OWN_X - user->x;
        task->tY2 = KeepFeet(LARGE_SIZE) + 7; // a little lower: at this size the gap under some back pictures would show
    }
    else
    {
        task->tX2 = REVEAL_FOE_X - user->x;
        task->tY2 = REVEAL_FOE_Y - user->y;
    }
    task->func = AnimTask_MegaRevealStep;
    AnimTask_MegaRevealStep(taskId);
}

static void AnimTask_MegaRevealStep(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    s32 t = ++task->tTimer;
    s32 white = min(t - (REVEAL_FRAMES - REVEAL_WHITE), REVEAL_WHITE);
    s32 x, y, i, size, shake = 0;

    x = gSprites[gBattlerSpriteIds[gBattleAnimAttacker]].x + task->tX2;
    y = gSprites[gBattlerSpriteIds[gBattleAnimAttacker]].y + task->tY2;

    // The light goes off the field first, then off the Pokémon: for a moment it stands white in the burst.
    if (white >= 0)
    {
        BlendPalettes(GetFieldPalettes() | GetUserPalette(), 16 * white / REVEAL_WHITE, RGB_WHITE);
    }
    else
    {
        s32 field = t < 9 ? 16 - t * 2 : (t >> 2) & 1; // the burst flickers
        s32 user = t < 6 ? 16 : max(0, 16 - (t - 6) * 2);

        BlendPalettes(GetFieldPalettes(), field, RGB_WHITE);
        BlendPalettes(GetUserPalette(), user, RGB_WHITE);
    }

    // It comes out larger than it stays, then keeps growing slowly.
    size = t < 8 ? 200 - (200 - LARGE_SIZE) * t / 8 : LARGE_SIZE + (t - 8) / 8;
    if (t < 28)
        shake = (28 - t) / 4 + 1;
    PoseUser(task->tX2 + (t & 2 ? shake : -shake) / 2, task->tY2, size, size);
    // The picture is 256 by 160: 16 pixels to spare on the right, and its lower part is behind the message box.
    gBattle_BG3_X = BURST_X + (t & 2 ? shake : -shake);
    gBattle_BG3_Y = t & 1 ? shake : 0;

    if (t == 2)
        CoverField(FALSE);
    if (t == 1)
    {
        m4aMPlayStop(&gMPlayInfo_SE1); // the charge's sounds: the burst cuts them off
        m4aMPlayStop(&gMPlayInfo_SE2);
        PlaySE12WithPanning(SE_M_EXPLOSION, BattleAnimAdjustPanning(SOUND_PAN_ATTACKER));
        MonotypeMegaBeat(gBattleAnimAttacker, BattleAnimAdjustPanning(SOUND_PAN_ATTACKER));
        for (i = 0; i < 12; i++)
            CreateMegaSpark(x, y, i * 256 / 12 + 8, i & 1 ? 160 : 115, 34);
    }
    // One ring at a time: the GBA draws only so many sprite pixels a line, and past that the Pokémon drops out.
    if (t == 1 || t == 12)
        CreateMegaRing(x, y, 30, 200, 11);
    if (t == 10)
    {
        enum Species species = GetIllusionMonSpecies(gBattleAnimAttacker);

        if (species == SPECIES_NONE)
            species = gAnimBattlerSpecies[gBattleAnimAttacker];
        PlayCry_ByMode(species, BattleAnimAdjustPanning(SOUND_PAN_ATTACKER), CRY_MODE_NORMAL);
    }
    if (t == SYMBOL_FRAME)
        CreateMegaSymbol(IsOnPlayerSide(gBattleAnimAttacker) ? 178 : 58, 48, REVEAL_FRAMES - SYMBOL_FRAME);

    if (t == REVEAL_FRAMES)
        CoverField(TRUE);
    if (t <= REVEAL_FRAMES)
        return;

    // Under the white, the battlefield as it was.
    gBattle_BG3_X = 0;
    gBattle_BG3_Y = 0;
    DrawTerrainTypeBattleBackground();
    for (i = 0; i < gBattlersCount; i++)
    {
        if (task->tHidden & (1 << i))
            gSprites[gBattlerSpriteIds[i]].invisible = FALSE;
    }
    WhiteOut();
    DestroyAnimVisualTask(taskId);
}

// Act three.

#define FALL_FRAMES 9
#define LAND_FRAMES 24

void AnimTask_MonotypeMegaLand(u8 taskId)
{
    struct Sprite *user = &gSprites[gBattlerSpriteIds[gBattleAnimAttacker]];

    gTasks[taskId].tX2 = user->x2;
    gTasks[taskId].tY2 = user->y2;
    gTasks[taskId].func = AnimTask_MegaLandStep;
    AnimTask_MegaLandStep(taskId);
}

static void AnimTask_MegaLandStep(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    s32 t = ++task->tTimer;

    if (t == 2)
        CoverField(FALSE);
    BlendPalettes(GetFieldPalettes() | GetUserPalette(), max(0, 16 - t * 3 / 2), RGB_WHITE);

    if (t < FALL_FRAMES)
    {
        s32 left = FALL_FRAMES * FALL_FRAMES - t * t, whole = FALL_FRAMES * FALL_FRAMES; // faster and faster
        s32 size = FULL_SIZE + (LARGE_SIZE - FULL_SIZE) * left / whole;

        PoseUser(task->tX2 * left / whole, task->tY2 * left / whole, size, size);
    }
    else if (t < LAND_FRAMES)
    {
        s32 shake = (LAND_FRAMES - t) / 4 + 1;
        s32 give = max(0, 14 - (t - FALL_FRAMES) * 2); // it takes the landing in its knees

        if (t == FALL_FRAMES)
            PlaySE12WithPanning(SE_M_STRENGTH, BattleAnimAdjustPanning(SOUND_PAN_ATTACKER));
        PoseUser(0, KeepFeet(FULL_SIZE - give), FULL_SIZE + give, FULL_SIZE - give);
        gBattle_BG3_X = t & 2 ? shake : 0; // to one side and never up or down: the battlefield ends there
    }
    else
    {
        gBattle_BG3_X = 0;
        gSprites[gBattlerSpriteIds[gBattleAnimAttacker]].x2 = 0;
        gSprites[gBattlerSpriteIds[gBattleAnimAttacker]].y2 = 0;
        ResetSpriteRotScale(gBattlerSpriteIds[gBattleAnimAttacker]);
        DestroyAnimVisualTask(taskId);
    }
}

#undef tTimer
#undef tHidden
#undef tX2
#undef tY2

static bool32 HasToScroll(const u8 *text)
{
    for (; *text != EOS; text++)
    {
        if (*text == CHAR_PROMPT_SCROLL || *text == CHAR_PROMPT_CLEAR)
            return TRUE;
    }
    return FALSE;
}

// The lines round a Mega Evolution stand there at once: they are read while the animation plays, not waited for.
// A boss's ("The opposing Metagross's Metagrossite is reacting to ...") often runs to three lines, which stops the
// game until A is pressed: such a one is written in the narrow letters, which fit it into two.
u32 GetMonotypeMessageWindow(u32 stringId)
{
    static const u8 sNarrow[] = {EXT_CTRL_CODE_BEGIN, EXT_CTRL_CODE_FONT, FONT_NARROW};
    u8 *text = gDisplayedStringBattle;
    u32 i, length;

    if (stringId != STRINGID_MEGAEVOREACTING && stringId != STRINGID_FERVENTWISHREACHED && stringId != STRINGID_MEGAEVOEVOLVED)
        return B_WIN_MSG;
    if (HasToScroll(text))
    {
        length = StringLength(text) + 1;
        for (i = length; i-- != 0;)
        {
            bool32 lineEnd = text[i] == CHAR_NEWLINE || text[i] == CHAR_PROMPT_SCROLL || text[i] == CHAR_PROMPT_CLEAR;
            text[i + ARRAY_COUNT(sNarrow)] = lineEnd ? CHAR_SPACE : text[i];
        }
        memcpy(text, sNarrow, sizeof(sNarrow));
        BreakStringAutomatic(text, BATTLE_MSG_MAX_WIDTH, BATTLE_MSG_MAX_LINES, FONT_NARROW, SHOW_SCROLL_PROMPT);
    }
    return HasToScroll(text) ? B_WIN_MSG : B_WIN_MSG | B_WIN_INSTANT;
}
