// Monotype tests, the late gifts: the Mega Stones by Badge count (monotype/power_ups.c).
#include "monotype_test.h"

extern const u8 Common_Text_PowerUp[];
extern const u8 Common_Text_PowerUpNoRing[];
extern const u8 Common_EventScript_PowerUpGive[];

// The species a line starts with: the one that nothing evolves into.
static enum Species GetFamilyRoot(enum Species species)
{
    for (u32 i = SPECIES_NONE + 1; i < NUM_SPECIES; i++)
    {
        const struct Evolution *evolutions = IsSpeciesEnabled(i) ? GetSpeciesEvolutions(i) : NULL;

        for (u32 j = 0; evolutions != NULL && evolutions[j].method != EVOLUTIONS_END; j++)
        {
            if (evolutions[j].targetSpecies == species && i != species)
            {
                species = i;
                i = SPECIES_NONE; // from the start again, for what evolves into this one
                break;
            }
        }
    }
    return species;
}

static bool32 CanBeHad(u32 type, u32 badges, enum Species species)
{
    u16 pool[MONOTYPE_POOL_SIZE];
    u32 count = GetMonotypePool(type, min(badges, NUM_BADGES), pool);

    for (u32 i = 0; i < count; i++)
    {
        if (EvolvesInto(pool[i], species))
            return TRUE;
    }
    for (u32 i = 0; i < 3; i++)
    {
        if (EvolvesInto(gMonotypeStarters[type][i], species))
            return TRUE;
    }
    for (u32 stage = 0; stage < MONOTYPE_TRIALS; stage++)
    {
        if (badges >= GetMonotypeTrialBadges(stage) && EvolvesInto(GetMonotypeTrialInfo(type, stage, 1), species))
            return TRUE;
    }
    return EvolvesInto(gMonotypeEggMons[type], species);
}

TEST("Monotype: each late Mega Stone is for a Pokemon of the type that the player can have by then")
{
    u32 type = TYPE_NONE;

    for (u32 i = TYPE_NORMAL; i < NUMBER_OF_MON_TYPES; i++)
    {
        if (gMonotypeStarters[i][0] != SPECIES_NONE)
            PARAMETRIZE { type = i; }
    }
    enum Species roots[MONOTYPE_POWER_UP_COLUMNS + 1];

    roots[MONOTYPE_POWER_UP_COLUMNS] = GetFamilyRoot(GetMonotypeTrialInfo(type, 1, 1)); // the second guardian's
    for (u32 column = 0; column < MONOTYPE_POWER_UP_COLUMNS; column++)
    {
        enum Item stone = GetMonotypePowerUpStone(type, column);
        enum Species species = GetMonotypePowerUpSpecies(type, column);
        const struct FormChange *changes = GetSpeciesFormChanges(species);
        enum Species mega = SPECIES_NONE;

        for (u32 i = 0; changes != NULL && changes[i].method != FORM_CHANGE_TERMINATOR; i++)
        {
            if (changes[i].method == FORM_CHANGE_BATTLE_MEGA_EVOLUTION_ITEM && changes[i].param1 == stone)
                mega = changes[i].targetSpecies;
        }
        if (mega == SPECIES_NONE || !HasType(species, type) || !HasType(mega, type) || !CanBeHad(type, GetMonotypePowerUpBadges(column), species))
            Test_MgbaPrintf("type %d column %d: %S", type, column, GetSpeciesName(species));
        EXPECT_NE(mega, SPECIES_NONE);
        EXPECT(HasType(species, type));
        EXPECT(HasType(mega, type));
        EXPECT(CanBeHad(type, GetMonotypePowerUpBadges(column), species));
        roots[column] = GetFamilyRoot(species);
    }
    for (u32 i = 0; i <= MONOTYPE_POWER_UP_COLUMNS; i++)
    {
        for (u32 j = i + 1; j <= MONOTYPE_POWER_UP_COLUMNS; j++)
            EXPECT_NE(roots[i], roots[j]);
    }
}

TEST("Monotype: the mentor owes no Mega Stone at 7 Badges, one from 8 and two at 14")
{
    EXPECT_EQ(GetMonotypePowerUpBadges(0), 8);
    EXPECT_EQ(GetMonotypePowerUpBadges(1), 10); // the Totem Den's
    EXPECT_EQ(GetMonotypePowerUpBadges(2), 14);
    for (u32 badges = 0; badges <= 14; badges++)
    {
        u32 columns = GetMonotypeMentorPowerUps(badges);

        EXPECT_EQ(columns, badges < 8 ? 0 : badges < 14 ? (1 << 0) : (1 << 0 | 1 << 2));
    }
}

TEST("Monotype: with eight Badges the mentor's stone comes once")
{
    VarSet(VAR_MONOTYPE, TYPE_FIRE);
    VarSet(VAR_MONOTYPE_POWER_UPS, 0);
    SetBadges(7);
    EXPECT(!BufferMonotypePowerUp());
    SetBadges(NUM_BADGES);
    EXPECT(BufferMonotypePowerUp());
    EXPECT_EQ(gSpecialVar_0x8005, ITEM_CAMERUPTITE);
    EXPECT_EQ(StringCompare(gStringVar2, COMPOUND_STRING("CAMERUPT")), 0);
    SetMonotypePowerUpGiven();
    EXPECT_EQ(VarGet(VAR_MONOTYPE_POWER_UPS), 1 << 0);
    EXPECT(!BufferMonotypePowerUp()); // a second talk
    SetMonotypePowerUpGiven();
    EXPECT_EQ(VarGet(VAR_MONOTYPE_POWER_UPS), 1 << 0);

    VarSet(VAR_MONOTYPE, TYPE_NONE); // no type, no mentor
    VarSet(VAR_MONOTYPE_POWER_UPS, 0);
    EXPECT(!BufferMonotypePowerUp());
    SetBadges(0);
}

// The script's own step, so that it is the Bag's answer that decides. (A stone that fits shows messages, which a test
// cannot answer: tests/play/story_check.py takes it.)
TEST("Monotype: with a full Bag the mentor's stone stays owed")
{
    VarSet(VAR_MONOTYPE, TYPE_FIRE);
    VarSet(VAR_MONOTYPE_POWER_UPS, 0);
    SetBadges(NUM_BADGES);
    for (u32 item = ITEM_NONE + 1; item < ITEMS_COUNT && CheckBagHasSpace(ITEM_CAMERUPTITE, 1); item++)
    {
        if (item != ITEM_CAMERUPTITE && GetItemPocket(item) == POCKET_ITEMS)
            AddBagItem(item, 1);
    }
    ASSUME(!CheckBagHasSpace(ITEM_CAMERUPTITE, 1));
    EXPECT(BufferMonotypePowerUp());
    RUN_OVERWORLD_SCRIPT(
        call Common_EventScript_PowerUpGive;
    );
    EXPECT_EQ(gSpecialVar_Result, FALSE);
    EXPECT_EQ(VarGet(VAR_MONOTYPE_POWER_UPS), 0);
    EXPECT(BufferMonotypePowerUp());
    SetBadges(0);
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}

TEST("Monotype: the mentor's words for a Mega Stone fit the message box for every type")
{
    for (u32 type = TYPE_NORMAL; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (gMonotypeStarters[type][0] == SPECIES_NONE)
            continue;
        StringCopy(gStringVar1, GetMonotypeMentorName(type));
        for (u32 column = 0; column < MONOTYPE_POWER_UP_COLUMNS; column++)
        {
            BufferMonotypeCapitals(gStringVar2, GetSpeciesName(GetMonotypePowerUpSpecies(type, column)));
            EXPECT(TextFits(Common_Text_PowerUp));
            EXPECT(TextContains(gStringVar4, gStringVar2));
        }
        EXPECT(TextFits(Common_Text_PowerUpNoRing));
    }
    EXPECT(TextContains(Common_Text_PowerUp, COMPOUND_STRING("one MEGA EVOLUTION\na battle")));
}

// Whether the mentor's entry says `words`, whatever lines they fall on.
static bool32 MentorEntrySays(const u8 *words)
{
    BufferMonotypeQuestEntry(QUEST_MENTOR);
    for (u8 *c = gStringVar4; *c != EOS; c++)
    {
        if (*c == CHAR_NEWLINE || *c == CHAR_PROMPT_SCROLL || *c == CHAR_PROMPT_CLEAR)
            *c = CHAR_SPACE;
    }
    return TextContains(gStringVar4, words);
}

TEST("Monotype: the quest log says where an owed Mega Stone waits")
{
    static const u8 sDen[] = _("TOTEM DEN");
    static const u8 sGift[] = _("and a gift");

    VarSet(VAR_MONOTYPE, TYPE_FIRE);
    VarSet(VAR_MONOTYPE_TRIALS, 3);
    VarSet(VAR_MONOTYPE_GYM_TIPS, 0xFFFF);
    FlagSet(FLAG_KYOGRE_ESCAPED_SEAFLOOR_CAVERN);
    FlagSet(FLAG_HIDE_SOOTOPOLIS_CITY_LEADERS);
    SetBadges(NUM_BADGES);
    // A visit waits: Ever Grande's, before and after the first meeting.
    for (u32 seen = 0; seen <= 5; seen += 5)
    {
        VarSet(VAR_MONOTYPE_MENTOR, seen);
        VarSet(VAR_MONOTYPE_POWER_UPS, 0);
        EXPECT(MentorEntrySays(sGift));
        EXPECT(!MentorEntrySays(sDen));
    }
    // No visit waits.
    VarSet(VAR_MONOTYPE_MENTOR, 6);
    EXPECT(MentorEntrySays(COMPOUND_STRING("A gift waits: see BLAINE in the TOTEM DEN")));
    VarSet(VAR_MONOTYPE_POWER_UPS, 1 << 0);
    EXPECT(!MentorEntrySays(sDen));

    SetBadges(0);
    VarSet(VAR_MONOTYPE, TYPE_NONE);
    VarSet(VAR_MONOTYPE_MENTOR, 0);
    VarSet(VAR_MONOTYPE_TRIALS, 0);
    VarSet(VAR_MONOTYPE_GYM_TIPS, 0);
    VarSet(VAR_MONOTYPE_POWER_UPS, 0);
    FlagClear(FLAG_KYOGRE_ESCAPED_SEAFLOOR_CAVERN);
    FlagClear(FLAG_HIDE_SOOTOPOLIS_CITY_LEADERS);
}
