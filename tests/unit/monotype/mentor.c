// Monotype tests, the mentor: gifts, scenes, dialogue, advice, the quest log's Mentor entry.
#include "monotype_test.h"

// Mentor gifts: scenes 1, 3, 4 and 5 give TMs. The first and third teach a move of the player's type (the third one of
// 75 power or more), the second is the type's held item; for Dragon and Fairy the second and third change places, so that
// the strong TM comes before Brawly (the owner, Dec 26). The last two teach a move that is super effective against the
// rival's type (Ground has none it can learn: see src/monotype/mentor.c).
TEST("Monotype: mentor gifts are STAB TMs, a held item, then TMs that beat the rival's type")
{
    for (u32 type = TYPE_NORMAL; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (gMonotypeStarters[type][0] == SPECIES_NONE)
            continue;
        for (u32 scene = 0; scene < 5; scene++)
        {
            enum Item gift = GetMonotypeMentorGift(type, scene);
            enum Type moveType = GetMoveType(GetItemTMHMMoveId(gift));
            bool32 strongFirst = type == TYPE_DRAGON || type == TYPE_FAIRY;

            if (scene == (strongFirst ? 2 : 1))
            {
                EXPECT_EQ(GetItemSecondaryId(gift), type); // the type's boosting item
                continue;
            }
            EXPECT_EQ(GetItemPocket(gift), POCKET_TM_HM);
            if (scene < 3)
            {
                EXPECT_EQ(moveType, type);
                if (scene != 0)
                    EXPECT_GE(EffectivePower(GetItemTMHMMoveId(gift)), 75); // Dual Wingbeat hits twice
            }
            else if (type != TYPE_GROUND)
                EXPECT_GT(GetTypeModifier(moveType, GetMonotypeRivalType(type)), UQ_4_12(1.0));
        }
    }
}

// The mentor waits in one Center at a time: the next scene's, once the player has the badges for it.
TEST("Monotype: the mentor's scenes play in order, each once its badges are won")
{
    VarSet(VAR_MONOTYPE, TYPE_FIRE);
    VarSet(VAR_MONOTYPE_MENTOR, 0);
    gSpecialVar_0x8004 = 0; // Oldale
    EXPECT(SetUpMonotypeMentor());
    BufferMonotypeMentorScene();
    EXPECT_EQ(gSpecialVar_0x8005, ITEM_TM_FLAME_CHARGE);
    gSpecialVar_0x8004 = 1; // Rustboro: not before the Oldale scene
    EXPECT(!SetUpMonotypeMentor());
    VarSet(VAR_MONOTYPE_MENTOR, 1);
    EXPECT(!SetUpMonotypeMentor()); // nor before the first badge
    FlagSet(FLAG_BADGE01_GET);
    EXPECT(SetUpMonotypeMentor());
    gSpecialVar_0x8004 = 0;
    EXPECT(!SetUpMonotypeMentor()); // Oldale's scene is over
    VarSet(VAR_MONOTYPE, TYPE_NONE);
    EXPECT(!SetUpMonotypeMentor()); // no type, no mentor
    FlagClear(FLAG_BADGE01_GET);
    VarSet(VAR_MONOTYPE_MENTOR, 0);
}

// The owner, playing 1.0: the log named a mentor and THREE TRIALS that nobody had spoken of (TXT-031).
TEST("Monotype: the quest log says who the mentor is until they are met, and lists the trials from the first one on")
{
    u32 i;

    VarSet(VAR_MONOTYPE, TYPE_FIRE);
    VarSet(VAR_MONOTYPE_MENTOR, 0);
    VarSet(VAR_MONOTYPE_TRIALS, 0);
    for (i = 0; i < NUM_BADGES; i++)
        FlagClear(gBadgeFlags[i]);
    EXPECT_EQ(BufferMonotypeQuestEntry(QUEST_MENTOR), 1);
    EXPECT_EQ(StringCompareN(gStringVar4, COMPOUND_STRING("BLAINE has trained FIRE"), 23), 0);
    EXPECT_EQ(BufferMonotypeQuestEntry(QUEST_TRIALS), 0);
    FlagSet(FLAG_BADGE01_GET);
    FlagSet(FLAG_BADGE02_GET);
    EXPECT_EQ(BufferMonotypeQuestEntry(QUEST_TRIALS), 0);
    VarSet(VAR_MONOTYPE_MENTOR, 2);
    EXPECT_EQ(BufferMonotypeQuestEntry(QUEST_MENTOR), 1);
    EXPECT_EQ(StringCompareN(gStringVar4, COMPOUND_STRING("BLAINE is waiting"), 17), 0);
    FlagSet(FLAG_BADGE03_GET); // the first trial opens, and the mentor phones
    EXPECT_EQ(BufferMonotypeQuestEntry(QUEST_TRIALS), 1);
    VarSet(VAR_MONOTYPE_TRIALS, 1); // passed: the entry stays while the next one waits for its Badges
    EXPECT_EQ(BufferMonotypeQuestEntry(QUEST_TRIALS), 1);
    for (i = 0; i < NUM_BADGES; i++)
        FlagClear(gBadgeFlags[i]);
    VarSet(VAR_MONOTYPE_MENTOR, 0);
    VarSet(VAR_MONOTYPE_TRIALS, 0);
}

// A player who walks past visits (agents, Dec 24: the first Badge's talk with eight) gets the latest one the Badges have
// opened, after the gifts of those passed.
TEST("Monotype: the mentor skips the visits the player walked past and still owes their gifts")
{
    u32 i;

    VarSet(VAR_MONOTYPE, TYPE_FIRE);
    VarSet(VAR_MONOTYPE_MENTOR, 0);
    for (i = 0; i < NUM_BADGES; i++)
        FlagSet(gBadgeFlags[i]);
    for (i = 0; i < 5; i++) // Ever Grande's is the only one left
    {
        gSpecialVar_0x8004 = i;
        EXPECT(!SetUpMonotypeMentor());
    }
    gSpecialVar_0x8004 = 5;
    EXPECT(SetUpMonotypeMentor());
    for (i = 0; i < 5; i++)
    {
        EXPECT(BufferMonotypeMentorOwedGift());
        EXPECT_EQ(gSpecialVar_0x8005, GetMonotypeMentorGift(TYPE_FIRE, i));
        VarSet(VAR_MONOTYPE_MENTOR, i + 1); // as the script does
        EXPECT(SetUpMonotypeMentor());
    }
    EXPECT(!BufferMonotypeMentorOwedGift());
    for (i = 0; i < NUM_BADGES; i++)
        FlagClear(gBadgeFlags[i]);
    VarSet(VAR_MONOTYPE_MENTOR, 0);
}

// What a text says once its scene's rival fight is won is checked by the place the rival waited at.
static bool32 SaysNumber(const u8 *text, const u8 *number)
{
    for (; *text != EOS; text++)
    {
        if (StringCompareN(text, number, 3) == 0)
            return TRUE;
    }
    return FALSE;
}

TEST("Monotype: the mentor doesn't send the player to a rival they have beaten")
{
    static const u8 *const sRoutes[] = {COMPOUND_STRING("103"), NULL, COMPOUND_STRING("110"), COMPOUND_STRING("119")};
    static const u8 sBadges[] = {0, 1, 2, 5};
    u32 type, scene, i, fullLength;

    for (scene = 0; scene < ARRAY_COUNT(sRoutes); scene++)
    {
        if (sRoutes[scene] == NULL)
            continue;
        for (i = 0; i < NUM_BADGES; i++)
        {
            if (i < sBadges[scene])
                FlagSet(gBadgeFlags[i]);
            else
                FlagClear(gBadgeFlags[i]);
        }
        for (type = TYPE_NORMAL; type < NUMBER_OF_MON_TYPES; type++)
        {
            if (GetMonotypeMentorName(type) == NULL)
                continue;
            VarSet(VAR_MONOTYPE, type);
            VarSet(VAR_MONOTYPE_MENTOR, scene);
            gSpecialVar_0x8004 = scene;
            FlagClear(FLAG_DEFEATED_RIVAL_ROUTE103);
            VarSet(VAR_ROUTE110_STATE, 0);
            VarSet(VAR_ROUTE119_STATE, 0);
            BufferMonotypeMentorScene();
            EXPECT(SaysNumber(gStringVar4, sRoutes[scene]));
            fullLength = StringLength(gStringVar4);

            FlagSet(FLAG_DEFEATED_RIVAL_ROUTE103);
            VarSet(VAR_ROUTE110_STATE, 1);
            VarSet(VAR_ROUTE119_STATE, 1);
            BufferMonotypeMentorScene();
            EXPECT(!SaysNumber(gStringVar4, sRoutes[scene]));
            EXPECT_LT(StringLength(gStringVar4), fullLength);
            EXPECT_EQ(gSpecialVar_0x8005, GetMonotypeMentorGift(type, scene));
        }
    }
    for (i = 0; i < NUM_BADGES; i++)
        FlagClear(gBadgeFlags[i]);
    FlagClear(FLAG_DEFEATED_RIVAL_ROUTE103);
    VarSet(VAR_ROUTE110_STATE, 0);
    VarSet(VAR_ROUTE119_STATE, 0);
    VarSet(VAR_MONOTYPE_MENTOR, 0);
}

TEST("Monotype: every line of the mentors' dialogue fits the message box")
{
    StringCopy(gSaveBlock2Ptr->playerName, COMPOUND_STRING("WWWWWWW"));
    for (u32 type = TYPE_NORMAL; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (gMonotypeStarters[type][0] == SPECIES_NONE)
            continue;
        for (u32 scene = 0; scene < 6; scene++)
            EXPECT(TextFits(GetMonotypeMentorSceneText(type, scene)));
    }
}

// ANI-037: the player learns of the speed options at the mentor's first meeting. The visit still says it once the
// rival on Route 103 is beaten, when it is cut short (ShortenMentorScene).
TEST("Monotype: every mentor's first meeting names TEXT SPEED and BATTLE SPEED")
{
    static const u8 sTextSpeed[] = _("TEXT SPEED"), sBattleSpeed[] = _("BATTLE SPEED"), sRoute[] = _("103"); // ROUTE 103 may wrap in two

    for (u32 type = TYPE_NORMAL; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (gMonotypeStarters[type][0] == SPECIES_NONE)
            continue;
        VarSet(VAR_MONOTYPE, type);
        VarSet(VAR_MONOTYPE_MENTOR, 0);
        gSpecialVar_0x8004 = 0; // Oldale
        for (u32 won = 0; won < 2; won++)
        {
            if (won)
                FlagSet(FLAG_DEFEATED_RIVAL_ROUTE103);
            else
                FlagClear(FLAG_DEFEATED_RIVAL_ROUTE103);
            BufferMonotypeMentorScene();
            EXPECT(TextContains(gStringVar4, sTextSpeed));
            EXPECT(TextContains(gStringVar4, sBattleSpeed));
            EXPECT_EQ(TextContains(gStringVar4, sRoute), !won); // the short visit was the one read
        }
    }
    FlagClear(FLAG_DEFEATED_RIVAL_ROUTE103);
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}

// The owner, Dec 28 (TXT-032): the log points to every meeting in turn, never only "will look for you again".
TEST("Monotype: the quest log's Mentor entry names every meeting of the game in order, with its place")
{
    static const struct
    {
        u8 badges, scenes, trials;
        u8 heard;          // advice heard for the Gyms up to this one
        bool8 cavern, shore, champion, goodbye;
        const u8 *words[2];
    } sStages[] =
    {
        {0, 0, 0, 0, .words = {COMPOUND_STRING("BLAINE has trained FIRE"), COMPOUND_STRING("OLDALE TOWN's")}},
        {0, 1, 0, 0, .words = {COMPOUND_STRING("ROXANNE's BADGE"), COMPOUND_STRING("RUSTBORO CITY's")}},
        {1, 1, 0, 0, .words = {COMPOUND_STRING("is waiting"), COMPOUND_STRING("RUSTBORO CITY")}},
        {1, 2, 0, 0, .words = {COMPOUND_STRING("DEWFORD TOWN"), COMPOUND_STRING("before BRAWLY")}},
        {1, 2, 0, 1, .words = {COMPOUND_STRING("BRAWLY's BADGE"), COMPOUND_STRING("SLATEPORT CITY's")}},
        {2, 2, 0, 1, .words = {COMPOUND_STRING("SLATEPORT CITY"), COMPOUND_STRING("ROUTE 110")}},
        {2, 3, 0, 1, .words = {COMPOUND_STRING("MAUVILLE CITY"), COMPOUND_STRING("before WATTSON")}},
        {2, 3, 0, 2, .words = {COMPOUND_STRING("will phone you"), COMPOUND_STRING("WATTSON's BADGE")}},
        {3, 3, 0, 2, .words = {COMPOUND_STRING("LAVARIDGE TOWN"), COMPOUND_STRING("before FLANNERY")}},
        {3, 3, 1, 3, .words = {COMPOUND_STRING("FLANNERY's BADGE"), COMPOUND_STRING("PETALBURG CITY's")}},
        {4, 3, 1, 3, .words = {COMPOUND_STRING("is waiting"), COMPOUND_STRING("before NORMAN")}},
        {4, 3, 1, 4, .words = {COMPOUND_STRING("will phone you"), COMPOUND_STRING("NORMAN's BADGE")}},
        {5, 3, 1, 4, .words = {COMPOUND_STRING("MAUVILLE CITY"), COMPOUND_STRING("ROUTE 119")}},
        {5, 4, 1, 4, .words = {COMPOUND_STRING("FORTREE CITY"), COMPOUND_STRING("before WINONA")}},
        {5, 4, 1, 5, .words = {COMPOUND_STRING("second trial"), COMPOUND_STRING("MEGA EVOLUTION")}},
        {5, 4, 2, 5, .words = {COMPOUND_STRING("WINONA's BADGE"), COMPOUND_STRING("LILYCOVE CITY's")}},
        {6, 4, 2, 5, .words = {COMPOUND_STRING("is waiting"), COMPOUND_STRING("LILYCOVE CITY")}},
        {6, 5, 2, 5, .words = {COMPOUND_STRING("MOSSDEEP CITY"), COMPOUND_STRING("before TATE AND LIZA")}},
        {6, 5, 2, 6, .words = {COMPOUND_STRING("will phone you"), COMPOUND_STRING("TATE AND LIZA's BADGE")}},
        {7, 5, 2, 6, .words = {COMPOUND_STRING("will be on SOOTOPOLIS"), COMPOUND_STRING("SEAFLOOR CAVERN")}},
        {7, 5, 3, 6, .cavern = TRUE, .shore = TRUE, .words = {COMPOUND_STRING("east shore"), COMPOUND_STRING("four GYM LEADERS")}},
        {7, 5, 3, 6, .cavern = TRUE, .words = {COMPOUND_STRING("SOOTOPOLIS CITY"), COMPOUND_STRING("before JUAN")}},
        {7, 5, 3, 7, .cavern = TRUE, .words = {COMPOUND_STRING("JUAN's BADGE"), COMPOUND_STRING("EVER GRANDE CITY's")}},
        {8, 5, 3, 7, .cavern = TRUE, .words = {COMPOUND_STRING("is waiting"), COMPOUND_STRING("EVER GRANDE CITY")}},
        {8, 6, 3, 7, .cavern = TRUE, .words = {COMPOUND_STRING("will be in LITTLEROOT"), COMPOUND_STRING("once you are the CHAMPION")}},
        {8, 6, 3, 7, .cavern = TRUE, .champion = TRUE, .words = {COMPOUND_STRING("waits in LITTLEROOT"), COMPOUND_STRING("say goodbye")}},
        {8, 6, 3, 7, .cavern = TRUE, .champion = TRUE, .goodbye = TRUE, .words = {COMPOUND_STRING("has taught you"), COMPOUND_STRING("up to you")}},
    };
    u8 *text = Alloc(1000), *before = AllocZeroed(1000);
    u32 state;

    VarSet(VAR_MONOTYPE, TYPE_FIRE);
    before[0] = EOS;
    for (u32 i = 0; i < ARRAY_COUNT(sStages); i++)
    {
        SetBadges(sStages[i].badges);
        VarSet(VAR_MONOTYPE_MENTOR, sStages[i].scenes);
        VarSet(VAR_MONOTYPE_TRIALS, sStages[i].trials);
        VarSet(VAR_MONOTYPE_GYM_TIPS, sStages[i].heard == 0 ? 0 : ((2 << sStages[i].heard) - 2) << 8);
        sStages[i].cavern ? FlagSet(FLAG_KYOGRE_ESCAPED_SEAFLOOR_CAVERN) : FlagClear(FLAG_KYOGRE_ESCAPED_SEAFLOOR_CAVERN);
        sStages[i].shore ? FlagClear(FLAG_HIDE_SOOTOPOLIS_CITY_LEADERS) : FlagSet(FLAG_HIDE_SOOTOPOLIS_CITY_LEADERS);
        sStages[i].champion ? FlagSet(FLAG_SYS_GAME_CLEAR) : FlagClear(FLAG_SYS_GAME_CLEAR);
        sStages[i].goodbye ? FlagSet(FLAG_MENTOR_SAID_GOODBYE) : FlagClear(FLAG_MENTOR_SAID_GOODBYE);
        state = BufferMonotypeQuestEntry(QUEST_MENTOR);
        EXPECT_EQ(state, sStages[i].goodbye ? 2 : 1);
        StringCopy(text, gStringVar4);
        EXPECT(TextFits(text));
        for (u8 *c = text; *c != EOS; c++)
        {
            if (*c == CHAR_NEWLINE || *c == CHAR_PROMPT_SCROLL || *c == CHAR_PROMPT_CLEAR)
                *c = CHAR_SPACE;
        }
        EXPECT_NE(StringCompare(text, before), 0); // its own line
        EXPECT(TextContains(text, sStages[i].words[0]));
        EXPECT(TextContains(text, sStages[i].words[1]));
        StringCopy(before, text);
    }
    Free(text);
    Free(before);
    SetBadges(0);
    VarSet(VAR_MONOTYPE_MENTOR, 0);
    VarSet(VAR_MONOTYPE_TRIALS, 0);
    VarSet(VAR_MONOTYPE_GYM_TIPS, 0);
    FlagClear(FLAG_KYOGRE_ESCAPED_SEAFLOOR_CAVERN);
    FlagClear(FLAG_SYS_GAME_CLEAR);
    FlagClear(FLAG_MENTOR_SAID_GOODBYE);
}

TEST("Monotype: the mentor's TMs for a lost Gym fight are all different attacks, and a party that can't learn one gets another")
{
    ZeroPlayerPartyMons(); // with nobody to teach, each Gym's first TM: those are all different
    for (u32 type = 0; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (GetMonotypeMentorName(type) == NULL)
            continue; // not a type to pick
        for (u32 gym = 0; gym < NUM_BADGES; gym++)
        {
            u32 tm = GetMonotypeGymTm(type, gym);
            EXPECT(GetItemPocket(tm) == POCKET_TM_HM);
            EXPECT(GetMovePower(GetItemTMHMMoveId(tm)) != 0);
            for (u32 other = 0; other < gym; other++)
                EXPECT_NE(tm, GetMonotypeGymTm(type, other));
            for (u32 scene = 0; scene < 5; scene++)
                EXPECT_NE(tm, GetMonotypeMentorGift(type, scene));
        }
    }
    // A party that can't learn the first TM gets a spare it can learn (Ralts: no Water Pulse).
    EXPECT(!CanLearnTeachableMove(SPECIES_RALTS, GetItemTMHMMoveId(GetMonotypeGymTm(TYPE_FAIRY, 0))));
    CreateMon(&gParties[B_TRAINER_PLAYER][0], SPECIES_RALTS, 10, 0, OTID_STRUCT_PLAYER_ID);
    EXPECT(CanLearnTeachableMove(SPECIES_RALTS, GetItemTMHMMoveId(GetMonotypeGymTm(TYPE_FAIRY, 0))));
    ZeroPlayerPartyMons();
}

// The owner, Dec 28 (TXT-032): before a Gym the mentor advises, and hands over nothing.
TEST("Monotype: the mentor advises once before Gyms 2 to 8, while that Gym is the next one, and still has the TM for a loss")
{
    bool8 SetUpMonotypeGymTip(void);
    void SetMonotypeGymAdviceHeard(void);
    u32 gym;

    VarSet(VAR_MONOTYPE, TYPE_WATER);
    VarSet(VAR_MONOTYPE_GYM_TIPS, 0);
    SetBadges(0);
    for (gym = 0; gym < NUM_BADGES; gym++) // Roxanne's is part of Oldale's scene
    {
        gSpecialVar_0x8004 = gym;
        EXPECT(!SetUpMonotypeGymTip());
    }
    for (gym = 1; gym < NUM_BADGES; gym++)
    {
        SetBadges(gym);
        gSpecialVar_0x8004 = gym == 7 ? 1 : gym + 1; // the Gym after it, or one already won
        EXPECT(!SetUpMonotypeGymTip());
        gSpecialVar_0x8004 = gym;
        EXPECT(SetUpMonotypeGymTip());
        SetMonotypeGymAdviceHeard();
        EXPECT(!SetUpMonotypeGymTip()); // once
        EXPECT_EQ(VarGet(VAR_MONOTYPE_GYM_TIPS) & 0xFF, 0); // no TM is counted as handed over
    }
    // Having heard the advice doesn't cost the TM after a loss.
    ZeroPlayerPartyMons();
    ResetPokemonStorageSystem();
    EXPECT_EQ(BufferMonotypeLossAnswerFor(4, SPECIES_SNORLAX, ABILITY_THICK_FAT), MONOTYPE_ANSWER_TM_GIVE);
    SetBadges(0);
    VarSet(VAR_MONOTYPE_GYM_TIPS, 0);
}

static bool32 IsAdvisedMonOfType(u32 type, u32 gym, enum Species species)
{
    for (u32 i = 0; i < MONOTYPE_EARLY_PICKS; i++)
    {
        if (gMonotypeEarlyWildMons[type][i] == species || (gym == 0 && i < 3 && gMonotypeStarters[type][i] == species))
            return TRUE;
    }
    for (u32 stretch = 0; stretch < gym; stretch++)
    {
        for (u32 i = 0; i < MONOTYPE_SEGMENT_PICKS; i++)
        {
            if (gMonotypeSegmentMons[type][stretch][i].species == species)
                return TRUE;
        }
    }
    return FALSE;
}

static bool32 LearnsBy(enum Species species, enum Move move, u32 level)
{
    const struct LevelUpMove *learnset = GetSpeciesLevelUpLearnset(species);

    for (u32 i = 0; learnset[i].move != LEVEL_UP_MOVE_END; i++)
    {
        if (learnset[i].level <= level && learnset[i].move == move)
            return TRUE;
    }
    return FALSE;
}

TEST("Monotype: the mentor's advice before a Gym holds for every type: catchable by then, on sale by then, learnable")
{
    for (u32 type = 0; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (GetMonotypeMentorName(type) == NULL)
            continue;
        VarSet(VAR_MONOTYPE, type);
        for (u32 gym = 0; gym < NUM_BADGES; gym++)
        {
            const struct MonotypeGymAdvice *advice = GetMonotypeGymAdvice(type, gym);

            // Two or three. But before ROXANNE Clay names one to buy for (TXT-048): SANDSHREW learns its move by itself.
            if (gym == 0 && type == TYPE_GROUND)
            {
                EXPECT_EQ(advice[1].species, SPECIES_NONE);
                EXPECT(LearnsBy(SPECIES_SANDSHREW, GetItemTMHMMoveId(advice[0].tm), 12));
            }
            else
            {
                EXPECT_NE(advice[1].species, SPECIES_NONE);
            }
            for (u32 i = 0; i < MONOTYPE_ADVICE_PICKS && advice[i].species != SPECIES_NONE; i++)
            {
                enum Move move = GetItemTMHMMoveId(advice[i].tm);

                EXPECT(IsAdvisedMonOfType(type, gym, advice[i].species));
                EXPECT_EQ(GetItemPocket(advice[i].tm), POCKET_TM_HM);
                EXPECT_LE(GetItemTMHMIndex(advice[i].tm), gTMsForSaleByBadges[gym]);
                EXPECT(CanLearnTeachableMove(advice[i].species, move));
                EXPECT_NE(GetMovePower(move), 0);
                if (gym != 0)
                    EXPECT_NE(advice[i].map, 0);
                if (advice[i].map != 0)
                    EXPECT(IsPickOf(advice[i].map, advice[i].species));
                for (u32 scene = 0; scene < 5; scene++) // never one the mentor has given by then
                {
                    static const u8 sBadges[] = {0, 1, 2, 5, 6};

                    if (sBadges[scene] <= gym)
                        EXPECT_NE(advice[i].tm, GetMonotypeMentorGift(type, scene));
                }
            }
        }
    }
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}

// TXT-046, TXT-048: Sandshrew learns Metal Claw by level at 12, the level players reach ROXANNE with
// (monotype_gym_advice.py, ARRIVE), so the mentor neither sends anyone to buy it nor sells it another TM instead: no
// Pokémon of a row learns by itself by then any TM of that row.
TEST("Monotype: before Roxanne the mentor advises no TM for a move the Pokémon learns by itself by then")
{
    for (u32 type = 0; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (GetMonotypeMentorName(type) == NULL)
            continue;

        const struct MonotypeGymAdvice *advice = GetMonotypeGymAdvice(type, 0);

        for (u32 i = 0; i < MONOTYPE_ADVICE_PICKS && advice[i].species != SPECIES_NONE; i++)
        {
            for (u32 j = 0; j < MONOTYPE_ADVICE_PICKS && advice[j].species != SPECIES_NONE; j++)
                EXPECT(!LearnsBy(advice[i].species, GetItemTMHMMoveId(advice[j].tm), 12));
        }
    }
}

static bool32 TakesDoubleFromRock(enum Species species)
{
    enum Type first = GetSpeciesType(species, 0), second = GetSpeciesType(species, 1);
    uq4_12_t modifier = GetTypeModifier(TYPE_ROCK, first);

    if (second != first)
        modifier = uq4_12_multiply(modifier, GetTypeModifier(TYPE_ROCK, second));
    return modifier >= UQ_4_12(2.0);
}

// TXT-048: BAL-045 made Snubbull Fairy/Fire, and the Fairy mentor still sent it against ROXANNE. "Another pick": two
// that Rock doesn't hit doubly can be had by then, from the grass and the three starters (only one of those).
TEST("Monotype: before Roxanne the mentor advises no Pokémon that Rock hits doubly where the type has two others")
{
    for (u32 type = 0; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (GetMonotypeMentorName(type) == NULL)
            continue;

        const struct MonotypeGymAdvice *advice = GetMonotypeGymAdvice(type, 0);
        u32 others = 0;

        for (u32 i = 0; i < MONOTYPE_EARLY_PICKS; i++)
            others += gMonotypeEarlyWildMons[type][i] != SPECIES_NONE && !TakesDoubleFromRock(gMonotypeEarlyWildMons[type][i]);
        for (u32 i = 0; i < 3; i++)
        {
            if (!TakesDoubleFromRock(gMonotypeStarters[type][i]))
            {
                others++;
                break;
            }
        }
        for (u32 i = 0; others >= 2 && i < MONOTYPE_ADVICE_PICKS && advice[i].species != SPECIES_NONE; i++)
            EXPECT(!TakesDoubleFromRock(advice[i].species));
    }
}

TEST("Monotype: the mentor's words before a Gym name the table's Pokémon, places and TMs, and fit the message box")
{
    void BufferMonotypeGymTip(void);
    u32 type, first = 0;
    u8 *text, name[40];

    PARAMETRIZE { first = 0; } // in sixths: all types at once passes the test's time limit
    PARAMETRIZE { first = 4; }
    PARAMETRIZE { first = 8; }
    PARAMETRIZE { first = 12; }
    PARAMETRIZE { first = 16; }
    PARAMETRIZE { first = 20; }
    text = Alloc(1000);
    StringCopy(gSaveBlock2Ptr->playerName, COMPOUND_STRING("WWWWWWW"));
    ZeroPlayerPartyMons(); // no team: the wild Pokémon are the table's own forms
    for (type = first; type < min(first + 4, NUMBER_OF_MON_TYPES); type++)
    {
        if (GetMonotypeMentorName(type) == NULL)
            continue;
        VarSet(VAR_MONOTYPE, type);
        for (u32 gym = 1; gym < NUM_BADGES; gym++)
        {
            const struct MonotypeGymAdvice *advice = GetMonotypeGymAdvice(type, gym);
            u32 picks = 0, said = 0;

            SetBadges(gym);
            gSpecialVar_0x8004 = gym;
            BufferMonotypeGymTip();
            EXPECT_LT(StringLength(gStringVar4), 1000);
            StringCopy(text, gStringVar4);
            EXPECT(TextFits(text));
            // the sentences may break anywhere: spaces for the breaks
            for (u8 *c = text; *c != EOS; c++)
            {
                if (*c == CHAR_NEWLINE || *c == CHAR_PROMPT_SCROLL || *c == CHAR_PROMPT_CLEAR)
                    *c = CHAR_SPACE;
            }
            for (; picks < MONOTYPE_ADVICE_PICKS && advice[picks].species != SPECIES_NONE; picks++)
            {
                u8 *end = StringCopy(name, COMPOUND_STRING("can learn "));

                BufferMonotypeCapitals(end, GetMoveName(GetItemTMHMMoveId(advice[picks].tm)));
                EXPECT(TextContains(text, name));
                BufferMonotypeCapitals(name, GetSpeciesName(advice[picks].species));
                EXPECT(TextContains(text, name));
                GetMapNameGeneric(name, Overworld_GetMapHeaderByGroupAndId(MAP_GROUP(advice[picks].map), MAP_NUM(advice[picks].map))->regionMapSectionId);
                EXPECT(TextContains(text, name));
            }
            for (u8 *c = text; *c != EOS; c++)
                said += StringCompareN(c, COMPOUND_STRING("can learn "), 10) == 0;
            EXPECT_EQ(said, picks); // and no others
            EXPECT(TextContains(text, COMPOUND_STRING("sells")));
        }
    }
    Free(text);
    SetBadges(0);
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}

// BAL-053: the Mart's new battle item has a box of its own, from the Badge count it is first sold at.
TEST("Monotype: the mentor names the Focus Sash before a Gym at 7 Badges, not at 6, in every mentor's advice")
{
    void BufferMonotypeGymTip(void);
    u32 first = 0;
    u8 *text;

    PARAMETRIZE { first = 0; } // in halves: all types at once passes the test's time limit
    PARAMETRIZE { first = 12; }
    text = Alloc(1000);
    StringCopy(gSaveBlock2Ptr->playerName, COMPOUND_STRING("WWWWWWW"));
    ZeroPlayerPartyMons();
    for (u32 type = first; type < min(first + 12, NUMBER_OF_MON_TYPES); type++)
    {
        if (GetMonotypeMentorName(type) == NULL)
            continue;
        VarSet(VAR_MONOTYPE, type);
        for (u32 badges = 6; badges <= 7; badges++)
        {
            SetBadges(badges);
            gSpecialVar_0x8004 = badges; // the Gym that is next
            BufferMonotypeGymTip();
            EXPECT_LT(StringLength(gStringVar4), 1000);
            StringCopy(text, gStringVar4);
            EXPECT(TextFits(text));
            for (u8 *c = text; *c != EOS; c++)
            {
                if (*c == CHAR_NEWLINE || *c == CHAR_PROMPT_SCROLL || *c == CHAR_PROMPT_CLEAR)
                    *c = CHAR_SPACE;
            }
            EXPECT_EQ(TextContains(text, COMPOUND_STRING("the POKé MART sells the FOCUS SASH now.")), badges == 7);
            EXPECT_EQ(TextContains(text, COMPOUND_STRING("FOCUS SASH")), badges == 7);
        }
    }
    Free(text);
    SetBadges(0);
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}

// BUG-026: a made-up road with one more Gym between Flannery and Norman.
static const struct MonotypeRoadGym sLongerRoad[] =
{
    {MONOTYPE_MEMORY_ROXANNE, 0}, {MONOTYPE_MEMORY_BRAWLY, 1}, {MONOTYPE_MEMORY_WATTSON, 2}, {MONOTYPE_MEMORY_FLANNERY, 3},
    {MONOTYPE_MEMORY_LATER_GYMS, 4}, {MONOTYPE_MEMORY_NORMAN, 4}, {MONOTYPE_MEMORY_WINONA, 5},
    {MONOTYPE_MEMORY_TATE_AND_LIZA, 6}, {MONOTYPE_MEMORY_JUAN, 7},
};

TEST("Monotype: the mentor's visits stay after their Leaders when a Gym is added before Norman")
{
    static const u8 sOpensAt[] = {0, 1, 2, 6, 7, 9}; // 0, 1, 2, 5, 6 and 8 today

    gMonotypeTestRoad = sLongerRoad;
    gMonotypeTestRoadGyms = ARRAY_COUNT(sLongerRoad);
    VarSet(VAR_MONOTYPE, TYPE_FIRE);
    for (u32 scene = 0; scene < ARRAY_COUNT(sOpensAt); scene++)
    {
        VarSet(VAR_MONOTYPE_MENTOR, scene); // the ones before it are behind the player
        gSpecialVar_0x8004 = scene;
        for (u32 badges = 0; badges <= NUM_BADGES; badges++)
        {
            bool32 waits = badges >= sOpensAt[scene] && (scene + 1 == ARRAY_COUNT(sOpensAt) || badges < sOpensAt[scene + 1]);

            SetBadges(badges);
            EXPECT_EQ(SetUpMonotypeMentor(), waits);
        }
    }

    // What the quest log says of the next meeting, with every talk of these Badges heard.
    VarSet(VAR_MONOTYPE_GYM_TIPS, 0xFFFF);
    VarSet(VAR_MONOTYPE_GYM_TIPS_LATER, 0xFFFF);
    FlagSet(FLAG_KYOGRE_ESCAPED_SEAFLOOR_CAVERN);
    FlagSet(FLAG_HIDE_SOOTOPOLIS_CITY_LEADERS);
    FlagClear(FLAG_SYS_GAME_CLEAR);
    for (u32 badges = 0; badges <= NUM_BADGES; badges++)
    {
        u32 heard = 0;

        while (heard < ARRAY_COUNT(sOpensAt) && badges >= sOpensAt[heard])
            heard++;
        SetBadges(badges);
        VarSet(VAR_MONOTYPE_MENTOR, heard);
        VarSet(VAR_MONOTYPE_TRIALS, 3);
        BufferMonotypeQuestEntry(QUEST_MENTOR);
        EXPECT_EQ(TextContains(gStringVar4, COMPOUND_STRING("will phone you")), badges == 2 || badges == 5 || badges == 7);
        EXPECT_EQ(TextContains(gStringVar4, COMPOUND_STRING("with advice\lbefore")), badges == 3 || badges == 4);
        VarSet(VAR_MONOTYPE_TRIALS, 1);
        BufferMonotypeQuestEntry(QUEST_MENTOR);
        EXPECT_EQ(TextContains(gStringVar4, COMPOUND_STRING("your second trial")), badges >= 6);
        FlagClear(FLAG_KYOGRE_ESCAPED_SEAFLOOR_CAVERN);
        BufferMonotypeQuestEntry(QUEST_MENTOR);
        EXPECT_EQ(TextContains(gStringVar4, COMPOUND_STRING("will be on SOOTOPOLIS")), badges == 8);
        FlagSet(FLAG_KYOGRE_ESCAPED_SEAFLOOR_CAVERN);
    }
    gMonotypeTestRoad = NULL;
    SetBadges(0);
    FlagClear(FLAG_KYOGRE_ESCAPED_SEAFLOOR_CAVERN);
    VarSet(VAR_MONOTYPE_MENTOR, 0);
    VarSet(VAR_MONOTYPE_TRIALS, 0);
    VarSet(VAR_MONOTYPE_GYM_TIPS, 0);
    VarSet(VAR_MONOTYPE_GYM_TIPS_LATER, 0);
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}

TEST("Monotype: with a Gym added before Norman the advice and the TM are still noted for the Leader they were for")
{
    bool8 SetUpMonotypeGymTip(void);
    void SetMonotypeGymAdviceHeard(void);
    void SetMonotypeGymTipGiven(void);

    gMonotypeTestRoad = sLongerRoad;
    gMonotypeTestRoadGyms = ARRAY_COUNT(sLongerRoad);
    VarSet(VAR_MONOTYPE, TYPE_WATER);
    VarSet(VAR_MONOTYPE_GYM_TIPS, 0);
    VarSet(VAR_MONOTYPE_GYM_TIPS_LATER, 0);
    SetBadges(4); // the new Gym is the next one
    gSpecialVar_0x8004 = MONOTYPE_MEMORY_NORMAN; // as Petalburg's Center asks
    EXPECT(!SetUpMonotypeGymTip());
    gSpecialVar_0x8004 = MONOTYPE_MEMORY_LATER_GYMS;
    EXPECT(SetUpMonotypeGymTip());
    SetMonotypeGymAdviceHeard();
    EXPECT(!SetUpMonotypeGymTip());
    EXPECT_EQ(VarGet(VAR_MONOTYPE_GYM_TIPS), 0);
    EXPECT_EQ(VarGet(VAR_MONOTYPE_GYM_TIPS_LATER), 1 << 8);
    SetBadges(5); // now Norman's
    gSpecialVar_0x8004 = MONOTYPE_MEMORY_NORMAN;
    EXPECT(SetUpMonotypeGymTip());
    SetMonotypeGymAdviceHeard();
    EXPECT(!SetUpMonotypeGymTip());
    SetMonotypeGymTipGiven();
    EXPECT_EQ(VarGet(VAR_MONOTYPE_GYM_TIPS), (1 << 12) | (1 << 4)); // his bits of today
    EXPECT_EQ(VarGet(VAR_MONOTYPE_GYM_TIPS_LATER), 1 << 8);
    gMonotypeTestRoad = NULL;
    SetBadges(0);
    VarSet(VAR_MONOTYPE_GYM_TIPS, 0);
    VarSet(VAR_MONOTYPE_GYM_TIPS_LATER, 0);
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}
