// Monotype tests, the exchange, Petalburg's gift and the in-game trades.
#include "monotype_test.h"

static bool32 NextStepSays(const u8 *words)
{
    BufferMonotypeQuestEntry(QUEST_STORY);
    return TextContains(gStringVar4, words) && TextFits(gStringVar4);
}

TEST("Monotype: the exchange list has every type's lines, each once, from its earliest member of the type")
{
    u32 type, n, m, atStart;
    enum Species species, preEvo;

    for (type = 0; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (type == TYPE_NONE || type == TYPE_MYSTERY || type == TYPE_STELLAR)
            continue;
        for (n = 1, atStart = 0; (species = GetMonotypeExchangeSpecies(type, n)) != SPECIES_NONE; n++)
        {
            const struct SpeciesInfo *info = &gSpeciesInfo[species];

            EXPECT(HasType(species, type));
            EXPECT(!info->isRestrictedLegendary && !info->isSubLegendary && !info->isMythical && !info->isUltraBeast && !info->isParadox);
            EXPECT_LE(GetMonotypeExchangeBadges(type, n), NUM_BADGES);
            preEvo = GetSpeciesPreEvolution(species);
            // Hoenn cannot evolve Cubone into Alolan Marowak: for Fire they are two lines (BAL-045)
            EXPECT(preEvo == SPECIES_NONE || !HasType(preEvo, type) || (type == TYPE_FIRE && species == SPECIES_MAROWAK_ALOLA));
            for (m = 1; m < n; m++)
                EXPECT_NE(GetMonotypeExchangeSpecies(type, m), species);
            if (GetMonotypeWildMinLevel(species) > 13) // not before the first Gym
                EXPECT_GT(GetMonotypeExchangeBadges(type, n), 0);
            atStart += GetMonotypeExchangeBadges(type, n) == 0;
        }
        EXPECT_GE(n - 1, 30);
        EXPECT_GE(atStart, 10);
        for (m = 0; m < MONOTYPE_EARLY_PICKS && gMonotypeEarlyWildMons[type][m] != SPECIES_NONE; m++) // what is wild on the first routes is on it
        {
            for (n = 1; (species = GetMonotypeExchangeSpecies(type, n)) != SPECIES_NONE && species != gMonotypeEarlyWildMons[type][m]; n++)
                ;
            EXPECT_NE(species, SPECIES_NONE);
        }
    }
}

static u32 FindExchangeLine(u32 type, enum Species species)
{
    u32 n;

    for (n = 1; GetMonotypeExchangeSpecies(type, n) != species; n++)
        EXPECT_NE(GetMonotypeExchangeSpecies(type, n), SPECIES_NONE);
    return n;
}

// Cubone's line has Fire, and Hoenn cannot turn it into Alolan Marowak: Fire is offered both (BAL-045).
TEST("Monotype: Fire's exchange has Cubone and Alolan Marowak both")
{
    EXPECT_NE(FindExchangeLine(TYPE_FIRE, SPECIES_CUBONE), FindExchangeLine(TYPE_FIRE, SPECIES_MAROWAK_ALOLA));
}

TEST("Monotype: the exchange takes three off-type Pokémon from the PC for the one asked for, once and once more per Badge")
{
    struct Pokemon *party = gParties[B_TRAINER_PLAYER];
    struct Pokemon mon;
    enum Item item = ITEM_ORAN_BERRY;
    bool32 shiny;
    u32 i;

    VarSet(VAR_MONOTYPE, TYPE_FIRE);
    VarSet(VAR_STARTER_MON, 0);
    VarSet(VAR_MONOTYPE_EXCHANGES, 0);
    for (i = 0; i < NUM_BADGES; i++)
        FlagClear(FLAG_BADGE01_GET + i);
    ZeroPlayerPartyMons();
    ResetPokemonStorageSystem();
    ClearBag();
    CreateMon(&party[0], SPECIES_TORCHIC, 20, 0, OTID_STRUCT_PLAYER_ID);
    for (i = 0; i < 4; i++) // three Mudkip, the last shiny, two of them holding a Berry, and a Vulpix the aide won't take
    {
        CreateMon(&mon, i == 3 ? SPECIES_VULPIX : SPECIES_MUDKIP, 10 + 10 * i, 0, OTID_STRUCT_PLAYER_ID);
        if (i < 2)
            SetMonData(&mon, MON_DATA_HELD_ITEM, &item);
        shiny = i == 2;
        SetMonData(&mon, MON_DATA_IS_SHINY, &shiny);
        SetBoxMonAt(0, i, &mon.box);
    }
    EXPECT_EQ(GetMonotypeExchangesLeft(), 1);
    EXPECT_EQ(StartMonotypeExchange(), 3);
    EXPECT(!IsMonotypeExchangeMon(GetBoxedMonPtr(0, 3)));
    EXPECT(!IsMonotypeExchangeMon(GetBoxedMonPtr(0, 4))); // an empty slot
    for (i = 0; i < 3; i++)
    {
        gSpecialVar_MonBoxId = 0;
        gSpecialVar_MonBoxPos = i;
        EXPECT(IsMonotypeExchangeMon(GetBoxedMonPtr(0, i)));
        EXPECT_EQ(RememberMonotypeExchangeMon(), i + 1);
        EXPECT(!IsMonotypeExchangeMon(GetBoxedMonPtr(0, i))); // can't be picked twice
        EXPECT_EQ(IsMonotypeExchangeMonSpecial(), i == 2);
    }
    EXPECT_EQ(DoMonotypeExchange(), MON_CANT_GIVE); // nothing asked for: nothing happens
    gSpecialVar_Result = FindExchangeLine(TYPE_FIRE, SPECIES_CHARMANDER); // a starter line: Badge 5
    SetMonotypeExchangeWanted();
    EXPECT_EQ(DoMonotypeExchange(), MON_CANT_GIVE);
    EXPECT_EQ(GetBoxMonDataAt(0, 0, MON_DATA_SPECIES), SPECIES_MUDKIP);
    gSpecialVar_Result = FindExchangeLine(TYPE_FIRE, SPECIES_GROWLITHE);
    SetMonotypeExchangeWanted();
    EXPECT_EQ(DoMonotypeExchange(), MON_GIVEN_TO_PARTY);
    for (i = 0; i < 3; i++)
        EXPECT_EQ(GetBoxMonDataAt(0, i, MON_DATA_SPECIES), SPECIES_NONE);
    EXPECT_EQ(GetBoxMonDataAt(0, 3, MON_DATA_SPECIES), SPECIES_VULPIX);
    EXPECT_EQ(GetMonData(&party[1], MON_DATA_SPECIES), SPECIES_GROWLITHE);
    EXPECT_EQ(GetMonData(&party[1], MON_DATA_LEVEL), 5);
    EXPECT(GetSetPokedexFlag(SpeciesToNationalPokedexNum(SPECIES_GROWLITHE), FLAG_GET_CAUGHT));
    EXPECT_EQ(gSpecialVar_0x8004, 2);
    EXPECT(CheckBagHasItem(ITEM_ORAN_BERRY, 2)); // what they held is back in the bag
    EXPECT_EQ(StartMonotypeExchange(), 0);
    EXPECT_EQ(GetMonotypeExchangesLeft(), 0);
    FlagSet(FLAG_BADGE01_GET);
    EXPECT_EQ(GetMonotypeExchangesLeft(), 1);
    FlagClear(FLAG_BADGE01_GET);
}

static void SetUpGiftTest(u32 type)
{
    VarSet(VAR_MONOTYPE, type);
    VarSet(VAR_STARTER_MON, 0);
    VarSet(VAR_MONOTYPE_EXCHANGES, 0);
    FlagClear(FLAG_RECEIVED_PETALBURG_GIFT);
    for (u32 i = 0; i < NUM_BADGES; i++)
        FlagClear(FLAG_BADGE01_GET + i);
    ZeroPlayerPartyMons();
    ResetPokemonStorageSystem();
    CreateMon(&gParties[B_TRAINER_PLAYER][0], gMonotypeStarters[type][0], 5, 0, OTID_STRUCT_PLAYER_ID);
    SetMap(MAP_PETALBURG_CITY_POKEMON_CENTER_1F);
}

TEST("Monotype: Petalburg's aide has a gift for the five types that are thin early, before the first Badge, there alone")
{
    for (u32 type = TYPE_NORMAL; type < NUMBER_OF_MON_TYPES; type++)
    {
        bool32 thin = type == TYPE_DRAGON || type == TYPE_FAIRY || type == TYPE_FIRE || type == TYPE_ICE || type == TYPE_STEEL;

        if (!IsValidMonotype(type))
            continue;
        SetUpGiftTest(type);
        EXPECT_EQ(IsMonotypeGiftHere(), thin);
        gSpecialVar_Result = 1; // the first line of a type's list opens without a Badge
        SetMonotypeExchangeWanted();
        if (!thin)
            EXPECT_EQ(DoMonotypeGift(), MON_CANT_GIVE);
        SetMap(MAP_OLDALE_TOWN_POKEMON_CENTER_1F);
        EXPECT(!IsMonotypeGiftHere());
        SetMap(MAP_PETALBURG_CITY_POKEMON_CENTER_1F);
        FlagSet(FLAG_BADGE02_GET); // any Badge
        EXPECT(!IsMonotypeGiftHere());
        EXPECT_EQ(DoMonotypeGift(), MON_CANT_GIVE);
        FlagClear(FLAG_BADGE02_GET);
    }
}

TEST("Monotype: Petalburg's gift is free, comes once, and leaves the exchange as it was")
{
    struct Pokemon *party = gParties[B_TRAINER_PLAYER];
    struct Pokemon mon;

    SetUpGiftTest(TYPE_DRAGON);
    CreateMon(&mon, SPECIES_MUDKIP, 10, 0, OTID_STRUCT_PLAYER_ID);
    SetBoxMonAt(0, 0, &mon.box);
    EXPECT_EQ(DoMonotypeGift(), MON_CANT_GIVE); // nothing chosen: nothing happens
    EXPECT(IsMonotypeGiftHere());
    gSpecialVar_Result = FindExchangeLine(TYPE_DRAGON, SPECIES_DRATINI); // a starter line: not before its Badges
    SetMonotypeExchangeWanted();
    EXPECT_EQ(DoMonotypeGift(), MON_CANT_GIVE);
    gSpecialVar_Result = FindExchangeLine(TYPE_DRAGON, SPECIES_DRUDDIGON);
    SetMonotypeExchangeWanted();
    EXPECT_EQ(DoMonotypeGift(), MON_GIVEN_TO_PARTY);
    EXPECT_EQ(GetMonData(&party[1], MON_DATA_SPECIES), SPECIES_DRUDDIGON);
    EXPECT_EQ(GetMonData(&party[1], MON_DATA_LEVEL), 5);
    EXPECT_EQ(GetBoxMonDataAt(0, 0, MON_DATA_SPECIES), SPECIES_MUDKIP); // nothing was taken for it
    EXPECT(!IsMonotypeGiftHere()); // once
    gSpecialVar_Result = FindExchangeLine(TYPE_DRAGON, SPECIES_DRUDDIGON);
    SetMonotypeExchangeWanted();
    EXPECT_EQ(DoMonotypeGift(), MON_CANT_GIVE);
    EXPECT_EQ(GetMonData(&party[2], MON_DATA_SPECIES), SPECIES_NONE);
    EXPECT_EQ(VarGet(VAR_MONOTYPE_EXCHANGES), 0);
    EXPECT_EQ(GetMonotypeExchangesLeft(), 1); // the exchange is still there
    EXPECT_EQ(StartMonotypeExchange(), 1);
}

TEST("Monotype: the quest log's Next Step tells of Petalburg's gift while it waits, and it fits the message box")
{
    u8 with[1000];

    SetUpGiftTest(TYPE_STEEL);
    FlagSet(FLAG_DEFEATED_RIVAL_ROUTE103);
    FlagSet(FLAG_SYS_POKEDEX_GET);
    FlagClear(FLAG_VISITED_RUSTBORO_CITY);
    VarSet(VAR_PETALBURG_CITY_STATE, 1);
    BufferMonotypeQuestEntry(QUEST_STORY);
    StringCopy(with, gStringVar4);
    EXPECT(TextFits(with));
    FlagSet(FLAG_RECEIVED_PETALBURG_GIFT);
    BufferMonotypeQuestEntry(QUEST_STORY);
    EXPECT_GT(StringLength(with), StringLength(gStringVar4));
    // Still told of in RUSTBORO, with the GYM: the way there first, then the first BADGE.
    FlagClear(FLAG_RECEIVED_PETALBURG_GIFT);
    FlagClear(FLAG_VISITED_RUSTBORO_CITY);
    EXPECT(NextStepSays(COMPOUND_STRING("has a free POKéMON")));
    EXPECT(NextStepSays(COMPOUND_STRING("PETALBURG WOODS")));
    FlagSet(FLAG_VISITED_RUSTBORO_CITY);
    EXPECT(NextStepSays(COMPOUND_STRING("Before that, see the PROFESSOR's aide")));
    FlagSet(FLAG_RECEIVED_PETALBURG_GIFT);
    EXPECT(NextStepSays(COMPOUND_STRING("Earn your first BADGE")));
    EXPECT(!NextStepSays(COMPOUND_STRING("PROFESSOR's aide")));
    FlagClear(FLAG_VISITED_RUSTBORO_CITY);
}

// One evolves into the other.
static bool32 SharesFamily(enum Species a, enum Species b)
{
    return EvolvesInto(a, b) || EvolvesInto(b, a);
}

// The owner's condition (Dec 26): Petalburg's gift doubles nothing the run is given.
TEST("Monotype: Petalburg's gift is never of a family the run is given later, and the exchange still has those")
{
    static const u8 types[] = {TYPE_DRAGON, TYPE_FAIRY, TYPE_FIRE, TYPE_ICE, TYPE_STEEL};

    for (u32 i = 0; i < ARRAY_COUNT(types); i++)
    {
        u32 type = types[i], offered = 0, species;

        for (u32 n = 1; (species = GetMonotypeExchangeSpecies(type, n)) != SPECIES_NONE; n++)
        {
            bool32 doubled = SharesFamily(species, gMonotypeEggMons[type]) || SharesFamily(species, gMonotypeLegendaries[type]);

            for (u32 j = 0; j < 3; j++)
                doubled |= SharesFamily(species, gMonotypeStarters[type][j]);
            for (u32 j = 0; j < MONOTYPE_TRIALS; j++)
                doubled |= SharesFamily(species, GetMonotypeTrialInfo(type, j, 1));
            for (u32 j = 0; j < MONOTYPE_SPOTS; j++)
                doubled |= SharesFamily(species, GetMonotypeSpotLegendary(type, j));
            if (IsMonotypeGiftLine(type, n) && doubled)
                EXPECT_EQ(species, SPECIES_NONE); // prints the species
            if (GetMonotypeExchangeBadges(type, n) == 0 && !doubled)
                EXPECT(IsMonotypeGiftLine(type, n));
            offered += IsMonotypeGiftLine(type, n);
        }
        EXPECT_GE(offered, 10);
    }
    SetUpGiftTest(TYPE_STEEL);
    gSpecialVar_Result = FindExchangeLine(TYPE_STEEL, SPECIES_DURALUDON); // the Egg: not as the gift, chosen some other way
    SetMonotypeExchangeWanted();
    EXPECT_EQ(DoMonotypeGift(), MON_CANT_GIVE);
}

// Nobody should get two of a kind. A run is given its starter, Mr. Stone's Egg, three guardians, the
// Sky Pillar's legendary and the six spots': all of them different families. The early wild kinds are none of them either
// (the owner, Dec 26).
TEST("Monotype: no family is given twice, and no wild pick first appears after the run was given its family")
{
    for (u32 type = TYPE_NORMAL; type < NUMBER_OF_MON_TYPES; type++)
    {
        u16 given[3 + 1 + MONOTYPE_TRIALS + 1 + MONOTYPE_SPOTS];
        u8 stretch[ARRAY_COUNT(given)] = {0}; // from this many badges on
        u32 count = 0;

        if (!IsValidMonotype(type))
            continue;
        for (u32 i = 0; i < 3; i++)
            given[count++] = gMonotypeStarters[type][i];
        stretch[count] = 2;
        given[count++] = gMonotypeEggMons[type];
        for (u32 i = 0; i < MONOTYPE_TRIALS; i++)
        {
            stretch[count] = GetMonotypeTrialBadges(i);
            given[count++] = GetMonotypeTrialInfo(type, i, 1);
        }
        given[count++] = gMonotypeLegendaries[type];
        for (u32 i = 0; i < MONOTYPE_SPOTS; i++)
            given[count++] = GetMonotypeSpotLegendary(type, i);
        for (u32 i = 0; i < count; i++)
        {
            for (u32 j = 0; j < i; j++)
            {
                if (SharesFamily(given[i], given[j]))
                    EXPECT_EQ(given[i], SPECIES_NONE); // prints the species
            }
        }
        for (u32 i = 0; i < count; i++)
        {
            for (u32 j = 0; j < MONOTYPE_EARLY_PICKS; j++)
            {
                enum Species early = gMonotypeEarlyWildMons[type][j];

                if (early != SPECIES_NONE && SharesFamily(given[i], early))
                    EXPECT_EQ(early, SPECIES_NONE);
            }
        }
        for (u32 i = 3; i < 4 + MONOTYPE_TRIALS; i++)
        {
            for (u32 row = stretch[i]; row < NUM_BADGES; row++)
            {
                for (u32 k = 0; k < MONOTYPE_SEGMENT_PICKS && gMonotypeSegmentMons[type][row][k].species != SPECIES_NONE; k++)
                {
                    if (SharesFamily(given[i], gMonotypeSegmentMons[type][row][k].species))
                        EXPECT_EQ(given[i], SPECIES_NONE);
                }
            }
        }
    }
}

TEST("Monotype: the four in-game trades ask for and give Pokémon of the player's type")
{
    u16 give, want;

    VarSet(VAR_MONOTYPE, TYPE_NONE);
    EXPECT(!GetMonotypeTrade(0, &give, &want)); // no type picked: Emerald's own trades
    for (u32 type = 0; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (GetMonotypeMentorName(type) == NULL)
            continue;
        VarSet(VAR_MONOTYPE, type);
        for (u32 trade = 0; trade < 4; trade++)
        {
            EXPECT(GetMonotypeTrade(trade, &give, &want));
            EXPECT(GetSpeciesType(give, 0) == type || GetSpeciesType(give, 1) == type);
            EXPECT(GetSpeciesType(want, 0) == type || GetSpeciesType(want, 1) == type);
        }
    }
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}

// Whether "a" stands right before this species' name in the expanded text and the name begins with a vowel.
static bool32 HasAWithVowelName(const u8 *text, const u8 *name)
{
    u32 length = StringLength(name);
    u8 first = name[0] >= CHAR_a && name[0] <= CHAR_z ? name[0] - CHAR_a + CHAR_A : name[0];

    if (first != CHAR_A && first != CHAR_E && first != CHAR_I && first != CHAR_O && first != CHAR_U)
        return FALSE;
    for (u32 i = 0; text[i] != EOS; i++)
    {
        u8 before = i == 0 ? CHAR_SPACE : text[i - 1];
        u8 after = text[i + 1];

        if ((text[i] == CHAR_a || text[i] == CHAR_A)
         && (before == CHAR_SPACE || before == CHAR_NEWLINE || before == CHAR_PROMPT_SCROLL || before == CHAR_PROMPT_CLEAR)
         && (after == CHAR_SPACE || after == CHAR_NEWLINE || after == CHAR_PROMPT_SCROLL || after == CHAR_PROMPT_CLEAR)
         && StringCompareN(&text[i + 2], name, length) == 0)
            return TRUE;
    }
    return FALSE;
}

TEST("Monotype: no in-game trade line says \"a\" before a vowel, and each fits the message box, for every type")
{
    extern const u8 RustboroCity_House1_Text_IllTradeIfYouWant[], RustboroCity_House1_Text_DoesntLookLikeMonToMe[];
    extern const u8 FortreeCity_House1_Text_YouWillTradeWontYou[], FortreeCity_House1_Text_MonYouTakeCare[], FortreeCity_House1_Text_ThisIsntAMon[];
    extern const u8 PacifidlogTown_House3_Text_WillingToTradeIt[], PacifidlogTown_House3_Text_ItsSubtlyDifferentThankYou[], PacifidlogTown_House3_Text_WontAcceptAnyLessThanRealMon[];
    extern const u8 BattleFrontier_Lounge6_Text_WouldYouLikeToTrade[], BattleFrontier_Lounge6_Text_PromiseIllBeGoodToIt[], BattleFrontier_Lounge6_Text_DontTradeForAnythingButMon[];
    u16 GetInGameTradeSpeciesInfo(void);
    const struct { u32 trade; const u8 *text; } lines[] =
    {
        {INGAME_TRADE_SEEDOT, RustboroCity_House1_Text_IllTradeIfYouWant},
        {INGAME_TRADE_SEEDOT, RustboroCity_House1_Text_DoesntLookLikeMonToMe},
        {INGAME_TRADE_PLUSLE, FortreeCity_House1_Text_YouWillTradeWontYou},
        {INGAME_TRADE_PLUSLE, FortreeCity_House1_Text_MonYouTakeCare},
        {INGAME_TRADE_PLUSLE, FortreeCity_House1_Text_ThisIsntAMon},
        {INGAME_TRADE_HORSEA, PacifidlogTown_House3_Text_WillingToTradeIt},
        {INGAME_TRADE_HORSEA, PacifidlogTown_House3_Text_ItsSubtlyDifferentThankYou},
        {INGAME_TRADE_HORSEA, PacifidlogTown_House3_Text_WontAcceptAnyLessThanRealMon},
        {INGAME_TRADE_MEOWTH, BattleFrontier_Lounge6_Text_WouldYouLikeToTrade},
        {INGAME_TRADE_MEOWTH, BattleFrontier_Lounge6_Text_PromiseIllBeGoodToIt},
        {INGAME_TRADE_MEOWTH, BattleFrontier_Lounge6_Text_DontTradeForAnythingButMon},
    };
    u32 wrong = 0;

    for (u32 type = 0; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (GetMonotypeMentorName(type) == NULL)
            continue;
        VarSet(VAR_MONOTYPE, type);
        for (u32 i = 0; i < ARRAY_COUNT(lines); i++)
        {
            gSpecialVar_0x8005 = lines[i].trade;
            GetInGameTradeSpeciesInfo(); // the two names, as the game fills them in
            StringExpandPlaceholders(gStringVar4, lines[i].text);
            if (HasAWithVowelName(gStringVar4, gStringVar1) || HasAWithVowelName(gStringVar4, gStringVar2))
            {
                Test_MgbaPrintf("line %d says \"a\" before \"%S\" or \"%S\"", i, gStringVar1, gStringVar2);
                wrong++;
            }
            if (!TextFits(lines[i].text))
            {
                Test_MgbaPrintf("line %d is too wide with \"%S\" and \"%S\"", i, gStringVar1, gStringVar2);
                wrong++;
            }
        }
    }
    VarSet(VAR_MONOTYPE, TYPE_NONE);
    EXPECT_EQ(wrong, 0);
}
