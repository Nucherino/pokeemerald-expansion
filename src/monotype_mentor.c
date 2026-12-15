#include "global.h"
#include "battle_main.h"
#include "event_data.h"
#include "monotype.h"
#include "overworld.h"
#include "region_map.h"
#include "pokemon.h"
#include "string_util.h"
#include "constants/event_objects.h"
#include "constants/flags.h"
#include "constants/items.h"

// The type mentor: a specialist of the player's type who waits in a Pokémon Center before each rival fight with
// advice and a gift. VAR_MONOTYPE_MENTOR counts the scenes already seen, so each plays once and in order.
// The dialogue is generated: dev_scripts/monotype_mentor_text.py writes src/data/monotype_mentor_text.h.

#define MENTOR_SCENES 6

#include "data/monotype_mentor_text.h"

struct Mentor
{
    const u8 *name;
    const u8 *const *scenes; // MENTOR_SCENES texts, each ending just before the gift
    u16 gfx;
    // Scene 1: the early STAB TM. 2: the type's held item. 3: the 75+ power STAB TM, a badge early.
    // 4 and 5: TMs that are super effective against the rival's type (test/monotype.c checks that). Ground is the
    // exception: none of its Pokémon learn a TM that beats Water, so it gets Rock Slide and Swords Dance.
    u16 gifts[MENTOR_SCENES - 1];
};

// The badges each scene needs: it plays in the Center before that rival fight, not earlier.
// Oldale, Rustboro, Slateport, Mauville (for Route 119), Lilycove, Ever Grande.
static const u8 sSceneBadges[MENTOR_SCENES] = {0, 1, 2, 5, 6, 8};

#define MENTOR(type, mentorGfx, ...) {.name = COMPOUND_STRING(MENTOR_NAME_##type), .scenes = sMentorScenes_##type, .gfx = mentorGfx, .gifts = {__VA_ARGS__}}
static const struct Mentor sMentors[NUMBER_OF_MON_TYPES] =
{
    [TYPE_NORMAL] = MENTOR(NORMAL, OBJ_EVENT_GFX_LASS,
        ITEM_TM_SWIFT, ITEM_SILK_SCARF, ITEM_TM_BODY_SLAM, ITEM_TM_ZEN_HEADBUTT, ITEM_TM_PLAY_ROUGH),
    [TYPE_FIGHTING] = MENTOR(FIGHTING, OBJ_EVENT_GFX_BLACK_BELT,
        ITEM_TM_LOW_SWEEP, ITEM_BLACK_BELT, ITEM_TM_DRAIN_PUNCH, ITEM_TM_POISON_JAB, ITEM_TM_IRON_HEAD),
    [TYPE_FLYING] = MENTOR(FLYING, OBJ_EVENT_GFX_MAN_3,
        ITEM_TM_AERIAL_ACE, ITEM_SHARP_BEAK, ITEM_TM_DUAL_WINGBEAT, ITEM_TM_DIG, ITEM_TM_EARTH_POWER),
    [TYPE_POISON] = MENTOR(POISON, OBJ_EVENT_GFX_NINJA_BOY,
        ITEM_TM_VENOSHOCK, ITEM_POISON_BARB, ITEM_TM_SLUDGE_BOMB, ITEM_TM_SHADOW_BALL, ITEM_TM_DARK_PULSE),
    [TYPE_GROUND] = MENTOR(GROUND, OBJ_EVENT_GFX_GENTLEMAN,
        ITEM_TM_MUD_SHOT, ITEM_SOFT_SAND, ITEM_TM_DIG, ITEM_TM_ROCK_SLIDE, ITEM_TM_SWORDS_DANCE),
    [TYPE_ROCK] = MENTOR(ROCK, OBJ_EVENT_GFX_HIKER,
        ITEM_TM_ROCK_TOMB, ITEM_HARD_STONE, ITEM_TM_ROCK_SLIDE, ITEM_TM_DIG, ITEM_TM_EARTH_POWER),
    [TYPE_BUG] = MENTOR(BUG, OBJ_EVENT_GFX_BUG_CATCHER,
        ITEM_TM_BUG_BITE, ITEM_SILVER_POWDER, ITEM_TM_SIGNAL_BEAM, ITEM_TM_ROCK_SLIDE, ITEM_TM_VOLT_SWITCH),
    [TYPE_GHOST] = MENTOR(GHOST, OBJ_EVENT_GFX_PSYCHIC_M,
        ITEM_TM_HEX, ITEM_SPELL_TAG, ITEM_TM_SHADOW_BALL, ITEM_TM_DAZZLING_GLEAM, ITEM_TM_BRICK_BREAK),
    [TYPE_STEEL] = MENTOR(STEEL, OBJ_EVENT_GFX_WOMAN_5,
        ITEM_TM_METAL_CLAW, ITEM_METAL_COAT, ITEM_TM_FLASH_CANNON, ITEM_TM_ROCK_SLIDE, ITEM_TM_DIG),
    [TYPE_FIRE] = MENTOR(FIRE, OBJ_EVENT_GFX_SCIENTIST_1,
        ITEM_TM_FLAME_CHARGE, ITEM_CHARCOAL, ITEM_TM_FLAMETHROWER, ITEM_TM_DIG, ITEM_TM_BRICK_BREAK),
    [TYPE_WATER] = MENTOR(WATER, OBJ_EVENT_GFX_SWIMMER_F,
        ITEM_TM_WATER_PULSE, ITEM_MYSTIC_WATER, ITEM_TM_SCALD, ITEM_TM_ICE_BEAM, ITEM_TM_SIGNAL_BEAM),
    [TYPE_GRASS] = MENTOR(GRASS, OBJ_EVENT_GFX_BEAUTY,
        ITEM_TM_MAGICAL_LEAF, ITEM_MIRACLE_SEED, ITEM_TM_ENERGY_BALL, ITEM_TM_AERIAL_ACE, ITEM_TM_ROCK_SLIDE),
    [TYPE_ELECTRIC] = MENTOR(ELECTRIC, OBJ_EVENT_GFX_SAILOR,
        ITEM_TM_SHOCK_WAVE, ITEM_MAGNET, ITEM_TM_THUNDERBOLT, ITEM_TM_ICE_FANG, ITEM_TM_SCALD),
    [TYPE_PSYCHIC] = MENTOR(PSYCHIC, OBJ_EVENT_GFX_HEX_MANIAC,
        ITEM_TM_PSYBEAM, ITEM_TWISTED_SPOON, ITEM_TM_PSYSHOCK, ITEM_TM_SHADOW_BALL, ITEM_TM_DARK_PULSE),
    [TYPE_ICE] = MENTOR(ICE, OBJ_EVENT_GFX_OLD_MAN,
        ITEM_TM_ICY_WIND, ITEM_NEVER_MELT_ICE, ITEM_TM_ICE_BEAM, ITEM_TM_DIG, ITEM_TM_BRICK_BREAK),
    [TYPE_DRAGON] = MENTOR(DRAGON, OBJ_EVENT_GFX_WOMAN_2,
        ITEM_TM_BREAKING_SWIPE, ITEM_DRAGON_FANG, ITEM_TM_DRAGON_CLAW, ITEM_TM_ROCK_SLIDE, ITEM_TM_IRON_HEAD),
    [TYPE_DARK] = MENTOR(DARK, OBJ_EVENT_GFX_EXPERT_F,
        ITEM_TM_SNARL, ITEM_BLACK_GLASSES, ITEM_TM_DARK_PULSE, ITEM_TM_AERIAL_ACE, ITEM_TM_PLAY_ROUGH),
    [TYPE_FAIRY] = MENTOR(FAIRY, OBJ_EVENT_GFX_GIRL_3,
        ITEM_TM_DRAINING_KISS, ITEM_FAIRY_FEATHER, ITEM_TM_DAZZLING_GLEAM, ITEM_TM_PSYCHIC, ITEM_TM_DIG),
};

// The scene the mentor has for the player in Center `site` right now, or MENTOR_SCENES if none.
static u32 GetMentorScene(u32 site)
{
    u32 type = VarGet(VAR_MONOTYPE), scene = VarGet(VAR_MONOTYPE_MENTOR), badges = 0;

    for (u32 i = 0; i < NUM_BADGES; i++)
        badges += FlagGet(FLAG_BADGE01_GET + i);
    if (type >= NUMBER_OF_MON_TYPES || sMentors[type].name == NULL || scene != site || scene >= MENTOR_SCENES
     || badges < sSceneBadges[scene])
        return MENTOR_SCENES;
    return scene;
}

// Special, on entering a Center (VAR_0x8004: which one): TRUE if the mentor is waiting there, with their sprite set.
bool8 SetUpMonotypeMentor(void)
{
    if (GetMentorScene(gSpecialVar_0x8004) == MENTOR_SCENES)
        return FALSE;
    VarSet(VAR_OBJ_GFX_ID_4, sMentors[VarGet(VAR_MONOTYPE)].gfx);
    return TRUE;
}

// Special, on talking to the mentor: the scene's text goes to gStringVar4 and its gift to VAR_0x8005
// (the send-off has none: the script gives Full Restores).
void BufferMonotypeMentorScene(void)
{
    u32 type = VarGet(VAR_MONOTYPE), scene = GetMentorScene(gSpecialVar_0x8004);
    const struct Mentor *mentor = &sMentors[type];

    StringCopy(gStringVar1, mentor->name);
    StringExpandPlaceholders(gStringVar4, mentor->scenes[scene]);
    gSpecialVar_0x8005 = scene < MENTOR_SCENES - 1 ? mentor->gifts[scene] : ITEM_NONE;
}

// For the tests: the mentor's gift in each scene.
u32 GetMonotypeMentorGift(u32 type, u32 scene)
{
    return sMentors[type].gifts[scene];
}

// Special, for the mentor's phone call about a trial (after badges 3, 5 and 7, or when one trial ends with the
// next already open): STR_VAR_1 the mentor, STR_VAR_2 the place, STR_VAR_3 the guardian. FALSE if no trial is open.
// shortcut: the call is the only pointer to the trial, there is no way to hear it again; the planned quest log should list it.
bool8 BufferMonotypeTrialCall(void)
{
    u32 map, species;

    if (!GetMonotypeOpenTrial(&map, &species))
        return FALSE;
    StringCopy(gStringVar1, sMentors[VarGet(VAR_MONOTYPE)].name);
    GetMapNameGeneric(gStringVar2, Overworld_GetMapHeaderByGroupAndId(map >> 8, map & 0xFF)->regionMapSectionId);
    StringCopy(gStringVar3, GetSpeciesName(species));
    return TRUE;
}

// For the tests: a scene's text, before {PLAYER} is filled in.
const u8 *GetMonotypeMentorSceneText(u32 type, u32 scene)
{
    return sMentors[type].scenes[scene];
}
