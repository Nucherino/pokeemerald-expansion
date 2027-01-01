// Monotype tests, battle feel and animation: the rim, the aura, START MEGA, the critical hit's sign.
#include "monotype_test.h"

static u32 PicPixel(const u8 *pic, s32 x, s32 y)
{
    const u8 *tile = pic + ((y / 8) * 8 + x / 8) * TILE_SIZE_4BPP;

    return (tile[(y % 8) * 4 + (x % 8) / 2] >> ((x % 2) * 4)) & 0xF;
}

// How many places in the battler's picture miss the rim: a transparent pixel beside one of the Pokemon's own, or one
// of its own on the left, right or top edge of the frame. 0xFFFF: its palette has no rim colour.
static u32 CountRimHoles(enum BattlerId battler, const u8 *pic)
{
    u32 rim, holes = 0;
    u16 color = GetMonotypeRimColor(battler);
    s32 x, y;

    for (rim = 1; rim < 16 && gPlttBufferUnfaded[OBJ_PLTT_ID(battler) + rim] != color; rim++)
        ;
    if (rim == 16 || color == RGB_BLACK)
        return 0xFFFF;
    for (y = 0; y < 64; y++)
    {
        for (x = 0; x < 64; x++)
        {
            u32 pixel = PicPixel(pic, x, y);

            if (pixel != 0)
                holes += pixel != rim && (x == 0 || x == 63 || y == 0);
            else
                holes += (x > 0 && PicPixel(pic, x - 1, y) != 0 && PicPixel(pic, x - 1, y) != rim)
                      || (x < 63 && PicPixel(pic, x + 1, y) != 0 && PicPixel(pic, x + 1, y) != rim)
                      || (y > 0 && PicPixel(pic, x, y - 1) != 0 && PicPixel(pic, x, y - 1) != rim)
                      || (y < 63 && PicPixel(pic, x, y + 1) != 0 && PicPixel(pic, x, y + 1) != rim);
        }
    }
    return holes;
}

TEST("Monotype: the rim in the team's colour goes round the player's own Pokemon and no one else's")
{
    // Wailord and Barbaracle reach the edges of their frame, Swoobat uses all fifteen colours.
    static const u16 species[] = {SPECIES_GYARADOS, SPECIES_WAILORD, SPECIES_BARBARACLE, SPECIES_SWOOBAT};
    u8 *plain = Alloc(MON_PIC_SIZE * MAX_MON_PIC_FRAMES);
    bool32 inBattle = gMain.inBattle;
    u32 flags = gBattleTypeFlags;
    u32 i, type;

    AllocateBattleSpritesData();
    AllocateMonSpritesGfx();
    gBattleStruct = AllocZeroed(sizeof(*gBattleStruct));
    gMain.inBattle = TRUE; // IsContest() says yes outside a battle
    gBattleTypeFlags = 0;
    gBattlersCount = MAX_BATTLERS_COUNT;
    for (i = 0; i < MAX_BATTLERS_COUNT; i++)
    {
        gBattlerPositions[i] = i;
        gBattlerPartyIndexes[i] = i / 2;
    }

    VarSet(VAR_MONOTYPE, TYPE_WATER);
    for (i = 0; i < ARRAY_COUNT(species); i++)
    {
        struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][0];

        CreatePartyMon(0, species[i]);
        BattleLoadMonSpriteGfx(mon, B_BATTLER_0);
        EXPECT_EQ(CountRimHoles(B_BATTLER_0, gMonSpritesGfxPtr->spritesGfx[B_POSITION_PLAYER_LEFT]), 0);
        // the second one of a double battle
        BattleLoadMonSpriteGfx(mon, B_BATTLER_2);
        EXPECT_EQ(CountRimHoles(B_BATTLER_2, gMonSpritesGfxPtr->spritesGfx[B_POSITION_PLAYER_RIGHT]), 0);
        // the foe's picture is the one in the game's files
        BattleLoadMonSpriteGfx(mon, B_BATTLER_1);
        HandleLoadSpecialPokePic(TRUE, plain, species[i], GetMonData(mon, MON_DATA_PERSONALITY));
        EXPECT_EQ(GetMonotypeRimColor(B_BATTLER_1), RGB_BLACK);
        EXPECT_EQ(memcmp(plain, gMonSpritesGfxPtr->spritesGfx[B_POSITION_OPPONENT_LEFT], MON_PIC_SIZE), 0);
    }

    // Each type has a colour of its own to show; no type chosen, no rim.
    for (type = TYPE_NORMAL; type < TYPE_STELLAR; type++)
    {
        if (!IsValidMonotype(type))
            continue;
        VarSet(VAR_MONOTYPE, type);
        EXPECT_NE(GetMonotypeRimColor(B_BATTLER_0), RGB_BLACK);
    }
    VarSet(VAR_MONOTYPE, TYPE_NONE);
    EXPECT_EQ(GetMonotypeRimColor(B_BATTLER_0), RGB_BLACK);

    // Wally's catching lesson is not the player's Pokemon, and a partner trainer's aren't either.
    VarSet(VAR_MONOTYPE, TYPE_WATER);
    gBattleTypeFlags = BATTLE_TYPE_CATCH_TUTORIAL;
    EXPECT_EQ(GetMonotypeRimColor(B_BATTLER_0), RGB_BLACK);
    gBattleTypeFlags = BATTLE_TYPE_DOUBLE | BATTLE_TYPE_TRAINER | BATTLE_TYPE_MULTI;
    EXPECT_NE(GetMonotypeRimColor(B_BATTLER_0), RGB_BLACK);
    EXPECT_EQ(GetMonotypeRimColor(B_BATTLER_2), RGB_BLACK);

    VarSet(VAR_MONOTYPE, TYPE_NONE);
    gBattleTypeFlags = flags;
    gMain.inBattle = inBattle;
    gBattlersCount = 0;
    TRY_FREE_AND_SET_NULL(gBattleStruct);
    FreeMonSpritesGfx();
    FreeBattleSpritesData();
    Free(plain);
}

static void RunSprites(u32 frames)
{
    while (frames--)
        AnimateSprites();
}

// The START MEGA tab goes with the Mega trigger and nothing else (UI-025).
TEST("Monotype: START MEGA stands on the trigger only while a Mega Evolution is possible")
{
    u32 flags = gBattleTypeFlags, tab;
    const struct Sprite *trigger;

    ResetSpriteData();
    FreeAllSpritePalettes();
    gBattleStruct = AllocZeroed(sizeof(*gBattleStruct));
    gBattleStruct->gimmick.triggerSpriteId = 0xFF;
    gBattleTypeFlags = 0;
    gBattlersCount = 2;
    gBattlerPositions[B_BATTLER_0] = B_POSITION_PLAYER_LEFT;
    gHealthboxSpriteIds[B_BATTLER_0] = CreateSprite(&gDummySpriteTemplate, 158, 88, 0);

    gBattleStruct->gimmick.usableGimmick[B_BATTLER_0] = GIMMICK_NONE;
    CreateGimmickTriggerSprite(B_BATTLER_0);
    EXPECT_EQ(MonotypeMegaTabSpriteId(), MAX_SPRITES);

    gBattleStruct->gimmick.usableGimmick[B_BATTLER_0] = GIMMICK_MEGA;
    CreateGimmickTriggerSprite(B_BATTLER_0);
    tab = MonotypeMegaTabSpriteId();
    EXPECT_NE(tab, MAX_SPRITES);
    RunSprites(30); // the trigger slides out from behind the health box, the tab with it
    trigger = &gSprites[gBattleStruct->gimmick.triggerSpriteId];
    EXPECT_EQ(gSprites[tab].x, trigger->x - 4);
    EXPECT_EQ(gSprites[tab].y, trigger->y - 21);

    HideGimmickTriggerSprite(); // the move is chosen
    RunSprites(30);
    EXPECT_EQ(MonotypeMegaTabSpriteId(), MAX_SPRITES);

    // A double battle's second Pokemon has its partner's health box above the mark: the tab stands beside it.
    gBattleTypeFlags = BATTLE_TYPE_DOUBLE;
    gBattlerPositions[B_BATTLER_0] = B_POSITION_PLAYER_RIGHT;
    CreateGimmickTriggerSprite(B_BATTLER_0);
    tab = MonotypeMegaTabSpriteId();
    RunSprites(30);
    trigger = &gSprites[gBattleStruct->gimmick.triggerSpriteId];
    EXPECT_EQ(gSprites[tab].x, trigger->x - 26);
    DestroyGimmickTriggerSprite();
    EXPECT_EQ(MonotypeMegaTabSpriteId(), MAX_SPRITES);

    // One Mega Evolution a battle.
    gBattleStruct->gimmick.activated[B_BATTLER_0][GIMMICK_MEGA] = TRUE;
    CreateGimmickTriggerSprite(B_BATTLER_0);
    EXPECT_EQ(MonotypeMegaTabSpriteId(), MAX_SPRITES);

    gBattleTypeFlags = flags;
    gBattlersCount = 0;
    ResetSpriteData();
    FreeAllSpritePalettes();
    TRY_FREE_AND_SET_NULL(gBattleStruct);
}

TEST("Monotype: the aura's stage follows the Badges, and has a name for the Trainer Card")
{
    static const u8 stages[] = {MONOTYPE_AURA_ROOKIE, MONOTYPE_AURA_ROOKIE, MONOTYPE_AURA_ROOKIE,
                                MONOTYPE_AURA_EXPERT, MONOTYPE_AURA_EXPERT, MONOTYPE_AURA_EXPERT,
                                MONOTYPE_AURA_MASTER, MONOTYPE_AURA_MASTER, MONOTYPE_AURA_MASTER};
    u8 title[32];
    u32 badges, type, stage;

    for (badges = 0; badges <= NUM_BADGES; badges++)
    {
        SetBadges(badges);
        EXPECT_EQ(GetMonotypeAuraStage(), stages[badges]);
    }
    SetBadges(0);

    BufferMonotypeAuraTitle(title, TYPE_FIRE, MONOTYPE_AURA_MASTER);
    EXPECT_EQ(StringCompare(title, COMPOUND_STRING("Fire Master")), 0);
    for (type = TYPE_NORMAL; type < TYPE_STELLAR; type++)
    {
        if (!IsValidMonotype(type))
            continue;
        for (stage = MONOTYPE_AURA_ROOKIE; stage <= MONOTYPE_AURA_MASTER; stage++)
        {
            BufferMonotypeAuraTitle(title, type, stage);
            EXPECT_LE(StringLength(title), 15);
            EXPECT_LE(GetStringWidth(FONT_SMALL, title, 0), 96); // right of the word BADGES and its count
        }
    }
}

// The player's Pokemon as it stands in battle, its sprite included.
static void PutAuraMon(enum BattlerId battler, enum Species species)
{
    enum BattlerPosition position = GetBattlerPosition(battler);
    struct Sprite *sprite;

    CreatePartyMon(0, species);
    BattleLoadMonSpriteGfx(&gParties[B_TRAINER_PLAYER][0], battler);
    SetMultiuseSpriteTemplateToPokemon(species, position);
    gBattlerSpriteIds[battler] = CreateSprite(&gMultiuseSpriteTemplate, position == B_POSITION_PLAYER_RIGHT ? 90 : 72, 90, 30);
    sprite = &gSprites[gBattlerSpriteIds[battler]];
    sprite->oam.paletteNum = battler;
    sprite->callback = SpriteCallbackDummy;
    sprite->data[0] = battler;
    sprite->invisible = FALSE;
}

static void RunAura(u32 frames)
{
    while (frames-- != 0)
        MonotypeAuraUpdate();
}

static u32 CountSprites(void)
{
    u32 i, count = 0;

    for (i = 0; i < MAX_SPRITES; i++)
        count += gSprites[i].inUse;
    return count;
}

// A number for what is drawn in the aura's tiles; 0: nothing.
static u32 AuraTilesSum(u32 tag)
{
    u32 i, sum = 0, start = GetSpriteTileStartByTag(tag);
    const u32 *tiles = (const u32 *)(OBJ_VRAM0 + start * TILE_SIZE_4BPP);

    if (start == TAG_NONE)
        return 0;
    for (i = 0; i < 96 * TILE_SIZE_4BPP / 4; i++)
        sum = sum * 31 + tiles[i];
    return sum;
}

// How many pixels of the aura's tiles are drawn, those behind the Pokemon too.
static u32 CountAuraPixels(void)
{
    u32 i, count = 0, start = GetSpriteTileStartByTag(MONOTYPE_AURA_TAG);
    const u32 *tiles = (const u32 *)(OBJ_VRAM0 + start * TILE_SIZE_4BPP);

    for (i = 0; start != TAG_NONE && i < 96 * TILE_SIZE_4BPP * 2; i++)
        count += (tiles[i / 8] >> (i % 8 * 4)) % 16 != 0;
    return count;
}

// The same for a type's aura behind a Pokemon, once it stands whole.
static u32 AuraPixels(u32 type, enum Species species)
{
    u32 count;

    VarSet(VAR_MONOTYPE, type);
    ResetSpriteData();
    PutAuraMon(B_BATTLER_0, species);
    RunAura(80);
    count = CountAuraPixels();
    MonotypeAuraLetGo();
    return count;
}

static bool32 HasAura(void)
{
    return GetSpriteTileStartByTag(MONOTYPE_AURA_TAG) != TAG_NONE || GetSpriteTileStartByTag(MONOTYPE_AURA_TAG + 1) != TAG_NONE
        || IndexOfSpritePaletteTag(MONOTYPE_AURA_TAG) != 0xFF;
}

static void StartAuraTest(void)
{
    u32 i;

    ResetSpriteData();
    FreeAllSpritePalettes();
    ResetPaletteFade();
    gReservedSpritePaletteCount = MAX_BATTLERS_COUNT;
    AllocateBattleSpritesData();
    AllocateMonSpritesGfx();
    gBattleStruct = AllocZeroed(sizeof(*gBattleStruct));
    gMain.inBattle = TRUE; // IsContest() says yes outside a battle
    gAnimScriptActive = FALSE;
    gBattleTypeFlags = 0;
    gBattlersCount = 2;
    for (i = 0; i < MAX_BATTLERS_COUNT; i++)
    {
        gBattlerPositions[i] = i;
        gBattlerPartyIndexes[i] = i / 2;
        gBattlerSpriteIds[i] = MAX_SPRITES;
    }
}

static void EndAuraTest(void)
{
    VarSet(VAR_MONOTYPE, TYPE_NONE);
    SetBadges(0);
    gBattleTypeFlags = 0;
    gMain.inBattle = FALSE;
    gBattlersCount = 0;
    TRY_FREE_AND_SET_NULL(gBattleStruct);
    FreeMonSpritesGfx();
    FreeBattleSpritesData();
    ResetSpriteData();
    FreeAllSpritePalettes();
    gReservedSpritePaletteCount = 0;
}

TEST("Monotype: from Badge 6 on each type has an effect of its own behind the player's Pokemon, and gives everything back")
{
    u32 sums[NUMBER_OF_MON_TYPES] = {0};
    u32 type, other;
    struct Sprite *mon;

    StartAuraTest();
    for (type = TYPE_NORMAL; type < TYPE_STELLAR; type++)
    {
        if (!IsValidMonotype(type))
            continue;
        VarSet(VAR_MONOTYPE, type);
        SetBadges(6);
        ResetSpriteData();
        PutAuraMon(B_BATTLER_0, SPECIES_CHARIZARD);
        RunAura(80);
        sums[type] = AuraTilesSum(MONOTYPE_AURA_TAG);
        EXPECT_NE(sums[type], 0);
        for (other = TYPE_NORMAL; other < type; other++)
            EXPECT_NE(sums[type], sums[other]);
        EXPECT_EQ(CountSprites(), 2);
        MonotypeAuraLetGo();
        EXPECT_EQ(CountSprites(), 1);
        EXPECT(!HasAura());
    }
    EXPECT_EQ(GetMonotypeAuraEffect(TYPE_FIRE), MONOTYPE_AURA_FLAMES);
    EXPECT_EQ(GetMonotypeAuraEffect(TYPE_GHOST), MONOTYPE_AURA_VEIL);
    EXPECT_EQ(GetMonotypeAuraEffect(TYPE_ELECTRIC), MONOTYPE_AURA_SPARKS);
    EXPECT_EQ(GetMonotypeAuraEffect(TYPE_DARK), MONOTYPE_AURA_SMOKE);
    EXPECT_EQ(GetMonotypeAuraEffect(TYPE_DRAGON), MONOTYPE_AURA_BITS);

    // Not before the sixth Badge.
    SetBadges(5);
    PutAuraMon(B_BATTLER_0, SPECIES_CHARIZARD);
    RunAura(80);
    EXPECT(!HasAura());

    // It is hidden with its Pokemon, and gone while an animation runs.
    SetBadges(8);
    ResetSpriteData();
    PutAuraMon(B_BATTLER_0, SPECIES_CHARIZARD);
    mon = &gSprites[gBattlerSpriteIds[B_BATTLER_0]];
    RunAura(80);
    for (other = 0; other < MAX_SPRITES && (!gSprites[other].inUse || &gSprites[other] == mon); other++)
        ;
    ASSUME(other < MAX_SPRITES);
    EXPECT(!gSprites[other].invisible);
    EXPECT_EQ(gSprites[other].x, mon->x);
    mon->y2 = 2;
    RunAura(1);
    EXPECT_EQ(gSprites[other].y2, 2);
    mon->invisible = TRUE;
    RunAura(1);
    EXPECT(gSprites[other].invisible);
    mon->invisible = FALSE;
    gBattleSpritesDataPtr->battlerData[B_BATTLER_0].behindSubstitute = TRUE;
    RunAura(20);
    EXPECT(gSprites[other].invisible);
    gBattleSpritesDataPtr->battlerData[B_BATTLER_0].behindSubstitute = FALSE;
    MonotypeAuraLetGo();
    gAnimScriptActive = TRUE;
    RunAura(80);
    EXPECT(!HasAura());
    gAnimScriptActive = FALSE;
    RunAura(80);
    EXPECT(HasAura());

    // The last free palette is not the aura's to keep.
    for (type = 0; LoadSpritePaletteWithTag(gPlttBufferUnfaded, 0x7000 + type) != 0xFF; type++)
        ;
    RunAura(1);
    EXPECT(!HasAura());

    // The battle's end takes the rest.
    ResetSpriteData();
    FreeAllSpritePalettes();
    PutAuraMon(B_BATTLER_0, SPECIES_CHARIZARD);
    RunAura(80);
    EXPECT(HasAura());
    EndAuraTest();
    EXPECT(!HasAura());
}

TEST("Monotype: both own Pokemon have an aura in a double battle, no foe, no partner and no one without a rim has")
{
    StartAuraTest();
    VarSet(VAR_MONOTYPE, TYPE_WATER);
    SetBadges(8);
    gBattleTypeFlags = BATTLE_TYPE_DOUBLE;
    gBattlersCount = MAX_BATTLERS_COUNT;
    PutAuraMon(B_BATTLER_0, SPECIES_GYARADOS);
    PutAuraMon(B_BATTLER_2, SPECIES_GYARADOS);
    RunAura(80);
    EXPECT_NE(AuraTilesSum(MONOTYPE_AURA_TAG), 0);
    EXPECT_NE(AuraTilesSum(MONOTYPE_AURA_TAG + 1), 0);
    EXPECT_EQ(CountSprites(), 4);

    MonotypeAuraEnd();
    ResetSpriteData();
    gBattlerSpriteIds[B_BATTLER_0] = gBattlerSpriteIds[B_BATTLER_2] = MAX_SPRITES;
    PutAuraMon(B_BATTLER_1, SPECIES_GYARADOS);
    RunAura(80);
    EXPECT(!HasAura());

    gBattlerSpriteIds[B_BATTLER_1] = MAX_SPRITES;
    gBattleTypeFlags = BATTLE_TYPE_DOUBLE | BATTLE_TYPE_TRAINER | BATTLE_TYPE_MULTI; // the right one is a partner's
    PutAuraMon(B_BATTLER_2, SPECIES_GYARADOS);
    RunAura(80);
    EXPECT(!HasAura());

    gBattleTypeFlags = 0;
    VarSet(VAR_MONOTYPE, TYPE_NONE); // as with MONOTYPE_TEAM_RIM off: no rim
    PutAuraMon(B_BATTLER_0, SPECIES_GYARADOS);
    RunAura(80);
    EXPECT(!HasAura());
    EndAuraTest();
}

// ANI-031, the owner's pick: beside the others, Dark's six little clouds and Rock's seven stones read as specks. Behind
// a Charizard they drew 372 and 236 pixels; the smoke band draws about 1460, the two rows of stones 395.
TEST("Monotype: Dark's aura is a bank of smoke and Rock's has a second row of stones")
{
    u32 dark, rock;

    StartAuraTest();
    SetBadges(6);
    dark = AuraPixels(TYPE_DARK, SPECIES_CHARIZARD);
    rock = AuraPixels(TYPE_ROCK, SPECIES_CHARIZARD);
    EndAuraTest();
    EXPECT_GE(dark, 900);
    EXPECT_GE(rock, 320);
}

// ANI-033, the owner's pick: lightning strikes an Electric Pokemon. A bolt and its burst draw far more than the static
// that is left between two of them; the crackling outline there was before drew about the same at every moment.
TEST("Monotype: Electric's aura is struck by bolts, with only static between them")
{
    u32 frame, drawn, least = 0xFFFFFFFF, most = 0;

    StartAuraTest();
    SetBadges(6);
    VarSet(VAR_MONOTYPE, TYPE_ELECTRIC);
    ResetSpriteData();
    PutAuraMon(B_BATTLER_0, SPECIES_PIKACHU);
    RunAura(80);
    for (frame = 0; frame < 240; frame += 6) // six bolts
    {
        drawn = CountAuraPixels();
        least = min(least, drawn);
        most = max(most, drawn);
        RunAura(6);
    }
    MonotypeAuraLetGo();
    EndAuraTest();
    EXPECT_NE(least, 0);
    EXPECT_GE(most, least * 2);
}

// ANI-032: the pieces that only drifted change shape as they go. How many different pictures one turn of every movement
// (240 frames) draws; without the movements: Flying 3, Poison 3, Rock 3, Water 2. Dark's two clouds already differed
// one from the other, so curling adds no picture: only the eye sees it.
TEST("Monotype: the aura's drifting pieces change shape as they go: ripples, venom, tumbling stones, wobbling drops")
{
    static const u8 types[] = {TYPE_FLYING, TYPE_POISON, TYPE_ROCK, TYPE_WATER};
    u32 i, id, drawn[ARRAY_COUNT(types)] = {0};

    StartAuraTest();
    SetBadges(6);
    for (i = 0; i < ARRAY_COUNT(types); i++)
    {
        VarSet(VAR_MONOTYPE, types[i]);
        ResetSpriteData();
        PutAuraMon(B_BATTLER_0, SPECIES_CHARIZARD);
        gMonotypeAuraPictures = 0;
        RunAura(80 + 240);
        for (id = 0; id < 64; id++)
            drawn[i] += (gMonotypeAuraPictures >> id) & 1;
        MonotypeAuraLetGo();
    }
    EndAuraTest();
    EXPECT_EQ(drawn[0], 5); // a small streak, and two that ripple
    EXPECT_EQ(drawn[1], 4); // a stinger up, one up-left, one sideways, and the drop
    EXPECT_EQ(drawn[2], 6); // three stones, each both ways up
    EXPECT_EQ(drawn[3], 4); // two drops, each squashed too
}

TEST("Monotype: the aura finds its room when the free sprite tiles are in pieces, and still leaves some")
{
    // As in a tag battle: 290 free, in holes of 148 and 142, so nowhere the canvas' 96 and the 64 spare in a row.
    struct SpriteSheet first = {(const void *)ROM_START, 148 * TILE_SIZE_4BPP, 0x7100};
    struct SpriteSheet second = {(const void *)ROM_START, 142 * TILE_SIZE_4BPP, 0x7101};

    StartAuraTest();
    VarSet(VAR_MONOTYPE, TYPE_FIRE);
    SetBadges(6);
    PutAuraMon(B_BATTLER_0, SPECIES_CHARIZARD);
    LoadSpriteSheet(&first);
    AllocSpriteTiles(8);
    LoadSpriteSheet(&second);
    while (AllocSpriteTiles(1) >= 0)
        ;
    FreeSpriteTilesByTag(first.tag);
    FreeSpriteTilesByTag(second.tag);
    RunAura(80);
    EXPECT(HasAura());

    // With no room left for the others, it gives way.
    MonotypeAuraLetGo();
    LoadSpriteSheet(&first);
    AllocSpriteTiles(90);
    FreeSpriteTilesByTag(first.tag);
    RunAura(80);
    EXPECT(!HasAura());
    EndAuraTest();
}

TEST("Monotype: from Badge 3 on the rim flashes at the send-out and then glows, and leaves the palette to others")
{
    u32 index, i, changes = 0, white = 0;
    u16 color, *shown, last;
    struct Sprite *mon;

    StartAuraTest();
    VarSet(VAR_MONOTYPE, TYPE_FIGHTING);
    SetBadges(2);
    PutAuraMon(B_BATTLER_0, SPECIES_MACHAMP);
    color = GetMonotypeRimColor(B_BATTLER_0);
    for (index = 1; index < 16 && gPlttBufferUnfaded[OBJ_PLTT_ID(B_BATTLER_0) + index] != color; index++)
        ;
    ASSUME(index < 16);
    shown = &gPlttBufferFaded[OBJ_PLTT_ID(B_BATTLER_0) + index];
    RunAura(60);
    EXPECT_EQ(*shown, color);

    SetBadges(3);
    ResetSpriteData();
    PutAuraMon(B_BATTLER_0, SPECIES_MACHAMP);
    mon = &gSprites[gBattlerSpriteIds[B_BATTLER_0]];
    mon->callback = SpriteCB_PlayerMonFromBall;
    RunAura(5);
    EXPECT_EQ(*shown, color); // not yet
    mon->callback = SpriteCallbackDummy;
    RunAura(5);
    EXPECT_EQ(*shown, RGB(31, 31, 27));
    RunAura(130);
    for (i = 0, last = *shown; i < 120; i++, last = *shown)
    {
        RunAura(1);
        changes += *shown != last;
        white += *shown == RGB(31, 31, 27);
        EXPECT_EQ(*shown, gPlttBufferUnfaded[OBJ_PLTT_ID(B_BATTLER_0) + index]);
    }
    EXPECT_GT(changes, 10);
    EXPECT_EQ(white, 0);
    EXPECT(!HasAura());

    // A tint of the whole Pokemon stays as it is, and the glow goes on once it is over.
    BlendPalette(OBJ_PLTT_ID(B_BATTLER_0), 16, 16, RGB_RED);
    RunAura(40);
    EXPECT_EQ(*shown, RGB_RED);
    BlendPalette(OBJ_PLTT_ID(B_BATTLER_0), 16, 0, RGB_RED);
    last = *shown;
    RunAura(40);
    EXPECT_NE(*shown, last);

    // Out of sight it does not change.
    mon->invisible = TRUE;
    last = *shown;
    RunAura(40);
    EXPECT_EQ(*shown, last);
    EndAuraTest();
}

// The sign of a critical hit (monotype/feel.c): the burst and its sound, at the blink. These are battles, whose
// PARAMETRIZE is another one than the tests above use: so their header comes here, and they stay at the end.
#include "test/battle.h"

SINGLE_BATTLE_TEST("Monotype: the critical hit's sign shows on the player's own, once a move")
{
    enum Move playerMove, foeMove;
    bool32 playerCrit, foeCrit;
    u32 signs, jolts;

    PARAMETRIZE { playerMove = MOVE_SCRATCH; foeMove = MOVE_CELEBRATE; playerCrit = TRUE; foeCrit = FALSE; signs = 1; jolts = 0; }
    PARAMETRIZE { playerMove = MOVE_SCRATCH; foeMove = MOVE_CELEBRATE; playerCrit = FALSE; foeCrit = FALSE; signs = 0; jolts = 0; }
    PARAMETRIZE { playerMove = MOVE_CELEBRATE; foeMove = MOVE_SCRATCH; playerCrit = FALSE; foeCrit = TRUE; signs = 0; jolts = 0; } // the foe's own
    PARAMETRIZE { playerMove = MOVE_ROCK_BLAST; foeMove = MOVE_CELEBRATE; playerCrit = TRUE; foeCrit = FALSE; signs = 1; jolts = 1; } // every strike is critical
    PARAMETRIZE { playerMove = MOVE_THUNDERBOLT; foeMove = MOVE_CELEBRATE; playerCrit = TRUE; foeCrit = FALSE; signs = 1; jolts = 1; } // and super effective
    FORCE_MOVE_ANIM(TRUE);
    GIVEN {
        PLAYER(SPECIES_GYARADOS);
        OPPONENT(SPECIES_GYARADOS) { HP(9999); MaxHP(9999); }
    } WHEN {
        TURN { MOVE(player, playerMove, criticalHit: playerCrit); MOVE(opponent, foeMove, criticalHit: foeCrit); }
    } SCENE {
    } THEN {
        FORCE_MOVE_ANIM(FALSE);
        EXPECT_EQ(gMonotypeFeel.crits, signs);
        EXPECT_EQ(gMonotypeFeel.critBursts, signs);
        EXPECT_EQ(gMonotypeFeel.jolts, jolts);
        EXPECT_EQ(GetSpriteTileStartByTag(MONOTYPE_CRIT_BURST_TAG), 0xFFFF); // nothing of it stays
        EXPECT_EQ(IndexOfSpritePaletteTag(MONOTYPE_CRIT_BURST_TAG), 0xFF);
    }
}

DOUBLE_BATTLE_TEST("Monotype: the critical hit's sign stands on each foe a spread move hits critically")
{
    FORCE_MOVE_ANIM(TRUE);
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(playerLeft, MOVE_ROCK_SLIDE, criticalHit: TRUE); }
    } SCENE {
    } THEN {
        FORCE_MOVE_ANIM(FALSE);
        EXPECT_EQ(gMonotypeFeel.crits, 1); // one sound
        EXPECT_EQ(gMonotypeFeel.critBursts, 2);
        EXPECT_EQ(GetSpriteTileStartByTag(MONOTYPE_CRIT_BURST_TAG), 0xFFFF);
        EXPECT_EQ(IndexOfSpritePaletteTag(MONOTYPE_CRIT_BURST_TAG), 0xFF);
    }
}

AI_SINGLE_BATTLE_TEST("Monotype: the critical hit's sign is off with BATTLE SCENE off")
{
    GIVEN {
        gBattleTestRunnerState->data.recordedBattle.battleScene = TRUE; // TRUE is "off"
        AI_FLAGS(AI_FLAG_CHECK_BAD_MOVE);
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET) { Moves(MOVE_CELEBRATE); }
    } WHEN {
        TURN { MOVE(player, MOVE_SCRATCH, criticalHit: TRUE); }
    } SCENE {
        MESSAGE("A critical hit!");
    } THEN {
        EXPECT_EQ(gMonotypeFeel.crits, 0);
        EXPECT_EQ(gMonotypeFeel.critBursts, 0);
    }
}

// Each pair is one turn without the sign and one with it. Arm Thrust is the hard case: several strikes, each
// waiting for the sounds before it, under the short sound of a hit that is not very effective.
SINGLE_BATTLE_TEST("Monotype: the critical hit's sign adds no frame to the turn", u32 frames)
{
    enum Move move;
    bool32 fast, sign;

    PARAMETRIZE { move = MOVE_SCRATCH; fast = FALSE; sign = FALSE; }
    PARAMETRIZE { move = MOVE_SCRATCH; fast = FALSE; sign = TRUE; }
    PARAMETRIZE { move = MOVE_SCRATCH; fast = TRUE; sign = FALSE; }
    PARAMETRIZE { move = MOVE_SCRATCH; fast = TRUE; sign = TRUE; }
    PARAMETRIZE { move = MOVE_ARM_THRUST; fast = FALSE; sign = FALSE; }
    PARAMETRIZE { move = MOVE_ARM_THRUST; fast = FALSE; sign = TRUE; }
    PARAMETRIZE { move = MOVE_ARM_THRUST; fast = TRUE; sign = FALSE; }
    PARAMETRIZE { move = MOVE_ARM_THRUST; fast = TRUE; sign = TRUE; }
    FORCE_MOVE_ANIM(TRUE);
    GIVEN {
        gSaveBlock2Ptr->optionsFastBattles = fast;
        gMonotypeNoCritSign = !sign;
        gMonotypeCritFrame = 0;
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_GYARADOS) { HP(9999); MaxHP(9999); }
    } WHEN {
        TURN { MOVE(player, move, criticalHit: TRUE); }
    } SCENE {
    } THEN {
        FORCE_MOVE_ANIM(FALSE);
        gSaveBlock2Ptr->optionsFastBattles = FALSE;
        gMonotypeNoCritSign = FALSE;
        EXPECT_EQ(gMonotypeFeel.crits, sign ? 1 : 0);
        EXPECT_NE(gMonotypeCritFrame, 0);
        results[i].frames = gMain.vblankCounter1 - gMonotypeCritFrame;
    } FINALLY {
        for (u32 j = 0; j < 8; j += 2)
            EXPECT_EQ(results[j + 1].frames, results[j].frames);
    }
}
