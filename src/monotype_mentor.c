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
// shortcut: the six scenes are shared templates plus one greeting per type; per-type scenes are P6's later steps.

#define MENTOR_SCENES 6

struct Mentor
{
    const u8 *name;
    const u8 *greeting;
    u16 gfx;
    // Scene 1: the early STAB TM. 2: the type's held item. 3: the 75+ power STAB TM, a badge early.
    // 4 and 5: TMs that are super effective against the rival's type (test/monotype.c checks that). Ground is the
    // exception: none of its Pokémon learn a TM that beats Water, so it gets Rock Slide and Swords Dance.
    u16 gifts[MENTOR_SCENES - 1];
};

// The badges each scene needs: it plays in the Center before that rival fight, not earlier.
// Oldale, Rustboro, Slateport, Mauville (for Route 119), Lilycove, Ever Grande.
static const u8 sSceneBadges[MENTOR_SCENES] = {0, 1, 2, 5, 6, 8};

#define MENTOR(mentorName, mentorGfx, text, ...) {.name = COMPOUND_STRING(mentorName), .greeting = COMPOUND_STRING(text), .gfx = mentorGfx, .gifts = {__VA_ARGS__}}
static const struct Mentor sMentors[NUMBER_OF_MON_TYPES] =
{
    [TYPE_NORMAL] = MENTOR("WHITNEY", OBJ_EVENT_GFX_LASS,
        "People call NORMAL types plain.\nThey stop when they lose to one.\p",
        ITEM_TM_SWIFT, ITEM_SILK_SCARF, ITEM_TM_BODY_SLAM, ITEM_TM_ZEN_HEADBUTT, ITEM_TM_PLAY_ROUGH),
    [TYPE_FIGHTING] = MENTOR("CHUCK", OBJ_EVENT_GFX_BLACK_BELT,
        "FIGHTING types don't need tricks.\nThey need training! Wahaha!\p",
        ITEM_TM_LOW_SWEEP, ITEM_BLACK_BELT, ITEM_TM_DRAIN_PUNCH, ITEM_TM_POISON_JAB, ITEM_TM_IRON_HEAD),
    [TYPE_FLYING] = MENTOR("FALKNER", OBJ_EVENT_GFX_MAN_3,
        "FLYING types strike first and\nfrom above. Keep it that way.\p",
        ITEM_TM_AERIAL_ACE, ITEM_SHARP_BEAK, ITEM_TM_DUAL_WINGBEAT, ITEM_TM_DIG, ITEM_TM_EARTH_POWER),
    [TYPE_POISON] = MENTOR("JANINE", OBJ_EVENT_GFX_NINJA_BOY,
        "POISON types win slowly.\nBe patient, and let it work.\p",
        ITEM_TM_VENOSHOCK, ITEM_POISON_BARB, ITEM_TM_SLUDGE_BOMB, ITEM_TM_SHADOW_BALL, ITEM_TM_DARK_PULSE),
    [TYPE_GROUND] = MENTOR("CLAY", OBJ_EVENT_GFX_GENTLEMAN,
        "GROUND types hit hard and fear\nno thunder. Dig in, kid.\p",
        ITEM_TM_MUD_SHOT, ITEM_SOFT_SAND, ITEM_TM_DIG, ITEM_TM_ROCK_SLIDE, ITEM_TM_SWORDS_DANCE),
    [TYPE_ROCK] = MENTOR("BROCK", OBJ_EVENT_GFX_HIKER,
        "ROCK types take a hit and stay\nstanding. So should you.\p",
        ITEM_TM_ROCK_TOMB, ITEM_HARD_STONE, ITEM_TM_ROCK_SLIDE, ITEM_TM_DIG, ITEM_TM_EARTH_POWER),
    [TYPE_BUG] = MENTOR("BUGSY", OBJ_EVENT_GFX_BUG_CATCHER,
        "BUG types grow up fast. Nobody\nexpects how strong they get.\p",
        ITEM_TM_BUG_BITE, ITEM_SILVER_POWDER, ITEM_TM_SIGNAL_BEAM, ITEM_TM_ROCK_SLIDE, ITEM_TM_VOLT_SWITCH),
    [TYPE_GHOST] = MENTOR("MORTY", OBJ_EVENT_GFX_PSYCHIC_M,
        "GHOST types can't be hit by what\nthey don't believe in.\p",
        ITEM_TM_HEX, ITEM_SPELL_TAG, ITEM_TM_SHADOW_BALL, ITEM_TM_DAZZLING_GLEAM, ITEM_TM_BRICK_BREAK),
    [TYPE_STEEL] = MENTOR("JASMINE", OBJ_EVENT_GFX_WOMAN_5,
        "STEEL types resist almost\neverything. Be kind to them.\p",
        ITEM_TM_METAL_CLAW, ITEM_METAL_COAT, ITEM_TM_FLASH_CANNON, ITEM_TM_ROCK_SLIDE, ITEM_TM_DIG),
    [TYPE_FIRE] = MENTOR("BLAINE", OBJ_EVENT_GFX_SCIENTIST_1,
        "FIRE types burn through plans.\nHah! Keep the heat on.\p",
        ITEM_TM_FLAME_CHARGE, ITEM_CHARCOAL, ITEM_TM_FLAMETHROWER, ITEM_TM_DIG, ITEM_TM_BRICK_BREAK),
    [TYPE_WATER] = MENTOR("MISTY", OBJ_EVENT_GFX_SWIMMER_F,
        "WATER types are steady. They\nrarely have a bad day.\p",
        ITEM_TM_WATER_PULSE, ITEM_MYSTIC_WATER, ITEM_TM_SCALD, ITEM_TM_ICE_BEAM, ITEM_TM_SIGNAL_BEAM),
    [TYPE_GRASS] = MENTOR("ERIKA", OBJ_EVENT_GFX_BEAUTY,
        "GRASS types heal, drain and\noutlast. Do not rush them.\p",
        ITEM_TM_MAGICAL_LEAF, ITEM_MIRACLE_SEED, ITEM_TM_ENERGY_BALL, ITEM_TM_AERIAL_ACE, ITEM_TM_ROCK_SLIDE),
    [TYPE_ELECTRIC] = MENTOR("LT. SURGE", OBJ_EVENT_GFX_SAILOR,
        "ELECTRIC types have one weakness.\nOne! Learn to cover it.\p",
        ITEM_TM_SHOCK_WAVE, ITEM_MAGNET, ITEM_TM_THUNDERBOLT, ITEM_TM_ICE_FANG, ITEM_TM_SCALD),
    [TYPE_PSYCHIC] = MENTOR("SABRINA", OBJ_EVENT_GFX_HEX_MANIAC,
        "I knew you would choose PSYCHIC\ntypes. I saw it.\p",
        ITEM_TM_PSYBEAM, ITEM_TWISTED_SPOON, ITEM_TM_PSYSHOCK, ITEM_TM_SHADOW_BALL, ITEM_TM_DARK_PULSE),
    [TYPE_ICE] = MENTOR("PRYCE", OBJ_EVENT_GFX_OLD_MAN,
        "ICE types have many weaknesses.\nEndure, and strike once.\p",
        ITEM_TM_ICY_WIND, ITEM_NEVER_MELT_ICE, ITEM_TM_ICE_BEAM, ITEM_TM_DIG, ITEM_TM_BRICK_BREAK),
    [TYPE_DRAGON] = MENTOR("CLAIR", OBJ_EVENT_GFX_WOMAN_2,
        "DRAGON types are slow to raise.\nNothing is stronger once grown.\p",
        ITEM_TM_BREAKING_SWIPE, ITEM_DRAGON_FANG, ITEM_TM_DRAGON_CLAW, ITEM_TM_ROCK_SLIDE, ITEM_TM_IRON_HEAD),
    [TYPE_DARK] = MENTOR("KAREN", OBJ_EVENT_GFX_EXPERT_F,
        "DARK types fight dirty. I like\nthat about them.\p",
        ITEM_TM_SNARL, ITEM_BLACK_GLASSES, ITEM_TM_DARK_PULSE, ITEM_TM_AERIAL_ACE, ITEM_TM_PLAY_ROUGH),
    [TYPE_FAIRY] = MENTOR("VALERIE", OBJ_EVENT_GFX_GIRL_3,
        "FAIRY types look gentle.\nDRAGONS know better.\p",
        ITEM_TM_DRAINING_KISS, ITEM_FAIRY_FEATHER, ITEM_TM_DAZZLING_GLEAM, ITEM_TM_PSYCHIC, ITEM_TM_DIG),
};

// {STR_VAR_1}: the mentor's name. {STR_VAR_2}: the player's type. {STR_VAR_3}: the rival's type.
static const u8 *const sSceneTexts[MENTOR_SCENES] =
{
    COMPOUND_STRING("Your rival is waiting on ROUTE 103.\nIt's a friendly match. Don't worry.\pTake this TM. It teaches a\n{STR_VAR_2}-type move."),
    COMPOUND_STRING("{STR_VAR_1}: Your first BADGE!\nWell done, {PLAYER}.\pYour rival trains {STR_VAR_3} types.\nThey picked the type that beats\lours, to test you.\pSo make every hit count. Hold this,\nand {STR_VAR_2}-type moves hit harder."),
    COMPOUND_STRING("{STR_VAR_1}: Your rival is up on\nROUTE 110, and it's no lesson now.\pTMs, held items, the lot.\pThis TM is the best {STR_VAR_2}-type\nmove I can give you this early."),
    COMPOUND_STRING("{STR_VAR_1}: Five BADGES already!\pYour rival's {STR_VAR_3} types are\nwaiting on ROUTE 119.\pYou won't win that one with\n{STR_VAR_2}-type moves alone.\pThis TM covers what our own moves\ncan't. See who can learn it."),
    COMPOUND_STRING("{STR_VAR_1}: LILYCOVE at last.\nYour rival is in town too.\pHere's one more move for the\n{STR_VAR_3} types. Use it well."),
    COMPOUND_STRING("{STR_VAR_1}: The POKéMON LEAGUE.\nI knew you'd get here, {PLAYER}.\pYour rival is at the door for one\nlast match: six POKéMON, and a\lMEGA STONE.\pI have nothing left to teach a\n{STR_VAR_2}-type TRAINER like you.\pTake these, and go win."),
};
static const u8 sText_FirstMeeting[] = _("{STR_VAR_1}: You must be {PLAYER}!\nPROF. BIRCH told me about you.\pI'm {STR_VAR_1}. I've trained\n{STR_VAR_2}-type POKéMON all my life.\p");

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
    u8 *end;

    StringCopy(gStringVar1, mentor->name);
    StringCopy(gStringVar2, gTypesInfo[type].name);
    StringCopy(gStringVar3, gTypesInfo[GetMonotypeRivalType(type)].name);
    if (scene == 0)
    {
        end = StringExpandPlaceholders(gStringVar4, sText_FirstMeeting);
        end = StringExpandPlaceholders(end, mentor->greeting);
        StringExpandPlaceholders(end, sSceneTexts[scene]);
    }
    else
    {
        StringExpandPlaceholders(gStringVar4, sSceneTexts[scene]);
    }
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
