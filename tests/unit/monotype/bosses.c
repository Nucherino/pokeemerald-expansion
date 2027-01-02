// Monotype tests, boss teams: the rival and Wally, rematches, levels per type.
#include "monotype_test.h"

static enum Species BaseForm(enum Species species)
{
    while (GetSpeciesPreEvolution(species) != SPECIES_NONE)
        species = GetSpeciesPreEvolution(species);
    return species;
}

TEST("Monotype: the rival's team beats your type and keeps its early catches; Wally's is your type, led by his Petalburg catch")
{
    struct Pokemon *party = gParties[B_TRAINER_OPPONENT_A];
    u32 megaStones, megaTeams = 0, rivalMegaTeams = 0, strongAttacks;

    VarSet(VAR_MONOTYPE, TYPE_NONE);
    EXPECT_EQ(MonotypeBuildGeneratedBoss(party, GetTrainerStructFromId(TRAINER_MAY_LILYCOVE_TORCHIC)), 0);
    for (enum Type type = TYPE_NONE + 1; type < NUMBER_OF_MON_TYPES; type++)
    {
        enum Species earlier[3];

        if (!IsValidMonotype(type))
            continue;
        VarSet(VAR_MONOTYPE, type);
        gSaveBlock2Ptr->playerTrainerId[0] = type; // another save file, another team
        EXPECT_EQ(MonotypeBuildGeneratedBoss(party, GetTrainerStructFromId(TRAINER_ROXANNE_1)), 0);

        // The first fight is a lesson: one Pokémon with the moves it learned by level.
        EXPECT_EQ(MonotypeBuildGeneratedBoss(party, GetTrainerStructFromId(TRAINER_BRENDAN_ROUTE_103_MUDKIP)), 1);
        EXPECT_NE(GetMonData(&party[0], MON_DATA_MOVE1), MOVE_NONE);
        EXPECT_EQ(GetMonData(&party[0], MON_DATA_HELD_ITEM), ITEM_NONE);
        strongAttacks = 0; // and it holds back what is super effective against you
        for (u32 i = 0; i < MAX_MON_MOVES; i++)
        {
            enum Move move = GetMonData(&party[0], MON_DATA_MOVE1 + i);
            if (move != MOVE_NONE && GetMoveCategory(move) != DAMAGE_CATEGORY_STATUS)
            {
                if (GetTypeModifier(GetMoveType(move), type) > UQ_4_12(1.0))
                    strongAttacks++;
            }
        }
        EXPECT_EQ(strongAttacks, 0);

        EXPECT_EQ(MonotypeBuildGeneratedBoss(party, GetTrainerStructFromId(TRAINER_BRENDAN_ROUTE_110_MUDKIP)), 3);
        for (u32 i = 0; i < 3; i++)
            earlier[i] = BaseForm(GetMonData(&party[i], MON_DATA_SPECIES));
        EXPECT_EQ(MonotypeBuildGeneratedBoss(party, GetTrainerStructFromId(TRAINER_MAY_LILYCOVE_TORCHIC)), 4);
        EXPECT_EQ(BaseForm(GetMonData(&party[3], MON_DATA_SPECIES)), earlier[2]); // the starter is still the ace
        EXPECT_GT(GetMonData(&party[3], MON_DATA_LEVEL), GetMonData(&party[0], MON_DATA_LEVEL));
        for (u32 i = 0; i < 4; i++)
        {
            enum Species species = GetMonData(&party[i], MON_DATA_SPECIES);
            EXPECT(GetTypeModifier(GetSpeciesType(species, 0), type) > UQ_4_12(1.0)
                || GetTypeModifier(GetSpeciesType(species, 1), type) > UQ_4_12(1.0));
        }
        for (u32 i = 0; i < 3; i++)
            EXPECT_NE(BaseForm(GetMonData(&party[i], MON_DATA_SPECIES)), earlier[2]); // and there is only one of it
        for (u32 i = 0; i < 2; i++) // the two caught before Route 110 are still there
        {
            bool32 kept = FALSE;
            for (u32 j = 0; j < 4; j++)
                kept |= BaseForm(GetMonData(&party[j], MON_DATA_SPECIES)) == earlier[i];
            EXPECT(kept);
        }

        EXPECT_EQ(MonotypeBuildGeneratedBoss(party, GetTrainerStructFromId(TRAINER_WALLY_VR_1)), 6);
        EXPECT_EQ(BaseForm(GetMonData(&party[5], MON_DATA_SPECIES)), BaseForm(GetMonotypeWallyMon()));
        megaStones = 0; // and no more than one Mega Stone
        for (u32 i = 0; i < 6; i++)
        {
            EXPECT(HasType(GetMonData(&party[i], MON_DATA_SPECIES), type));
            megaStones += GetItemHoldEffect(GetMonData(&party[i], MON_DATA_HELD_ITEM)) == HOLD_EFFECT_MEGA_STONE;
        }
        EXPECT_LE(megaStones, 1);
        megaTeams += megaStones;

        // The last rival fight: five of the six (the owner, Dec 29), and no more than one Mega Stone.
        EXPECT_EQ(MonotypeBuildGeneratedBoss(party, GetTrainerStructFromId(TRAINER_MAY_EVER_GRANDE)), 5);
        EXPECT_EQ(GetMonData(&party[5], MON_DATA_SPECIES), SPECIES_NONE);
        megaStones = 0;
        for (u32 i = 0; i < 5; i++)
        {
            EXPECT_EQ(GetMonData(&party[i], MON_DATA_DYNAMAX_LEVEL), BLOCK_AI_DYNAMAX); // or the AI would Dynamax it
            EXPECT_EQ(GetMonData(&party[i], MON_DATA_TERA_TYPE), TYPE_MYSTERY);
            megaStones += GetItemHoldEffect(GetMonData(&party[i], MON_DATA_HELD_ITEM)) == HOLD_EFFECT_MEGA_STONE;
        }
        EXPECT_LE(megaStones, 1);
        rivalMegaTeams += megaStones;
    }
    EXPECT_GT(megaTeams, 6); // most types have a Pokémon that can Mega Evolve
    EXPECT_GT(rivalMegaTeams, 6); // and the rival's last team too: the one that goes is never the Mega Stone's holder
}

// The rival's lead on Route 110 is Lv20 plus the shift (the owner, Dec 27). Against Normal it is still a Riolu.
TEST("Monotype: the rival on Route 110 is lower for the types she walled")
{
    static const struct { u8 type, lead; } leads[] = {{TYPE_NORMAL, 19}, {TYPE_FIGHTING, 18}, {TYPE_GHOST, 19}, {TYPE_GRASS, 17}};
    struct Pokemon *party = gParties[B_TRAINER_OPPONENT_A];

    for (u32 i = 0; i < ARRAY_COUNT(leads); i++)
    {
        VarSet(VAR_MONOTYPE, leads[i].type);
        EXPECT_EQ(MonotypeBuildGeneratedBoss(party, GetTrainerStructFromId(TRAINER_BRENDAN_ROUTE_110_MUDKIP)), 3);
        EXPECT_EQ(GetMonData(&party[2], MON_DATA_LEVEL), leads[i].lead);
        EXPECT_NE(GetMonData(&party[2], MON_DATA_SPECIES), SPECIES_LUCARIO);
    }
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}

// Tailored bosses: only the listed bosses are tailored, and without a pair the team is the boss's own.
// (The pairs live in trainers.party, which the test build replaces: agents/sim/boss_teams.py shows the real teams.)
TEST("Monotype: tailored bosses keep their own team unless a pair is listed")
{
    u32 monIndices[PARTY_SIZE] = {9, 9, 9, 9, 9, 9};

    VarSet(VAR_MONOTYPE, TYPE_FIGHTING);
    EXPECT(GetMonotypeBossParty(GetTrainerStructFromId(TRAINER_ROXANNE_1), monIndices, 3));
    EXPECT_EQ(monIndices[2], 2); // the ace never changes
    EXPECT(!GetMonotypeBossParty(GetTrainerStructFromId(TRAINER_ROXANNE_2), monIndices, 3)); // rematches aren't tailored yet
    EXPECT(!GetMonotypeBossParty(GetTrainerStructFromId(TRAINER_CALVIN_1), monIndices, 3));
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}

TEST("Monotype: each Gym Leader has a rematch team, tailored like the first fight")
{
    static const u16 rematches[][2] =
    {
        {TRAINER_ROXANNE_1, TRAINER_ROXANNE_5}, {TRAINER_BRAWLY_1, TRAINER_BRAWLY_5}, {TRAINER_WATTSON_1, TRAINER_WATTSON_5},
        {TRAINER_FLANNERY_1, TRAINER_FLANNERY_5}, {TRAINER_NORMAN_1, TRAINER_NORMAN_5}, {TRAINER_WINONA_1, TRAINER_WINONA_5},
        {TRAINER_TATE_AND_LIZA_1, TRAINER_TATE_AND_LIZA_5}, {TRAINER_JUAN_1, TRAINER_JUAN_5},
    };
    // The test build has its own trainer data, so the teams themselves are read from the ROM by
    // agents/sim/boss_teams.py; this pins which trainers get pairs and generated moves.
    for (u32 i = 0; i < ARRAY_COUNT(rematches); i++)
    {
        EXPECT(IsMonotypeGymRematch(GetTrainerStructFromId(rematches[i][1])));
        EXPECT(!IsMonotypeGymRematch(GetTrainerStructFromId(rematches[i][0])));
    }
    EXPECT(!IsMonotypeGymRematch(GetTrainerStructFromId(TRAINER_WALLACE)));
}

// Past four levels down a boss trades Pokémon or moves instead.
TEST("Monotype: no Gym, Elite Four member or Champion is more than four levels down against any type")
{
    static const u16 bosses[] = {TRAINER_ROXANNE_1, TRAINER_BRAWLY_1, TRAINER_WATTSON_1, TRAINER_FLANNERY_1, TRAINER_NORMAN_1, TRAINER_WINONA_1,
                                 TRAINER_TATE_AND_LIZA_1, TRAINER_JUAN_1, TRAINER_SIDNEY, TRAINER_PHOEBE, TRAINER_GLACIA, TRAINER_DRAKE, TRAINER_WALLACE};

    for (enum Type type = TYPE_NONE + 1; type < NUMBER_OF_MON_TYPES; type++)
    {
        VarSet(VAR_MONOTYPE, type);
        for (u32 i = 0; i < ARRAY_COUNT(bosses); i++)
            EXPECT(GetMonotypeBossLevelShift(GetTrainerStructFromId(bosses[i])) >= -4);
    }
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}

// The game's own teams: the test build has other trainer data in gTrainers.
const struct Trainer sGameTrainers[DIFFICULTY_COUNT][TRAINERS_COUNT] =
{
#include "../src/data/trainers.h"
};

// Their pairs and spares too; not the Leaders' second to fourth teams, which nothing in the game starts. The one exception is
// older than the rule: the ace of Winona's rematch is an Altaria, which is Dragon/Fairy here.
TEST("Monotype: no Leader or Elite Four member fields a Pokémon outside their type")
{
    static const struct { u16 first; u16 rematch; u8 type; } bosses[] =
    {
        {TRAINER_ROXANNE_1, TRAINER_ROXANNE_5, TYPE_ROCK}, {TRAINER_BRAWLY_1, TRAINER_BRAWLY_5, TYPE_FIGHTING},
        {TRAINER_WATTSON_1, TRAINER_WATTSON_5, TYPE_ELECTRIC}, {TRAINER_FLANNERY_1, TRAINER_FLANNERY_5, TYPE_FIRE},
        {TRAINER_NORMAN_1, TRAINER_NORMAN_5, TYPE_NORMAL}, {TRAINER_WINONA_1, TRAINER_WINONA_5, TYPE_FLYING},
        {TRAINER_TATE_AND_LIZA_1, TRAINER_TATE_AND_LIZA_5, TYPE_PSYCHIC}, {TRAINER_JUAN_1, TRAINER_JUAN_5, TYPE_WATER},
        {TRAINER_SIDNEY, TRAINER_NONE, TYPE_DARK}, {TRAINER_PHOEBE, TRAINER_NONE, TYPE_GHOST},
        {TRAINER_GLACIA, TRAINER_NONE, TYPE_ICE}, {TRAINER_DRAKE, TRAINER_NONE, TYPE_DRAGON},
    };

    for (u32 i = 0; i < ARRAY_COUNT(bosses); i++)
    {
        for (u32 fight = 0; fight < 2; fight++)
        {
            const struct Trainer *trainer = &sGameTrainers[DIFFICULTY_NORMAL][fight == 0 ? bosses[i].first : bosses[i].rematch];

            for (u32 j = 0; j < max(trainer->partySize, trainer->poolSize); j++)
            {
                if (!HasType(trainer->party[j].species, bosses[i].type)
                 && !(bosses[i].rematch == TRAINER_WINONA_5 && fight == 1 && trainer->party[j].species == SPECIES_ALTARIA))
                    EXPECT_EQ(trainer->party[j].species, SPECIES_NONE); // prints the species
            }
        }
    }
}

// The teams as sent against each type, own Pokémon, pair and spares together: a boss's list may repeat a species, a team may not.
TEST("Monotype: no Leader or Elite Four member sends two of the same species")
{
    // A row of sMonotypeBosses each: the eight Gym Leaders, then the Elite Four.
    static const struct { u16 first; u16 rematch; } bosses[] =
    {
        {TRAINER_ROXANNE_1, TRAINER_ROXANNE_5}, {TRAINER_BRAWLY_1, TRAINER_BRAWLY_5}, {TRAINER_WATTSON_1, TRAINER_WATTSON_5},
        {TRAINER_FLANNERY_1, TRAINER_FLANNERY_5}, {TRAINER_NORMAN_1, TRAINER_NORMAN_5}, {TRAINER_WINONA_1, TRAINER_WINONA_5},
        {TRAINER_TATE_AND_LIZA_1, TRAINER_TATE_AND_LIZA_5}, {TRAINER_JUAN_1, TRAINER_JUAN_5},
        {TRAINER_SIDNEY, TRAINER_NONE}, {TRAINER_PHOEBE, TRAINER_NONE}, {TRAINER_GLACIA, TRAINER_NONE}, {TRAINER_DRAKE, TRAINER_NONE},
    };
    u32 picks[PARTY_SIZE];

    for (u32 i = 0; i < ARRAY_COUNT(bosses); i++)
    {
        for (u32 fight = 0; fight < 2; fight++)
        {
            u32 id = fight == 0 ? bosses[i].first : bosses[i].rematch;
            const struct Trainer *trainer = &sGameTrainers[DIFFICULTY_NORMAL][id];

            if (id == TRAINER_NONE)
                continue;
            for (u32 type = TYPE_NONE; type < NUMBER_OF_MON_TYPES; type++)
            {
                PickMonotypeBossParty(i, trainer, fight == 1, type, picks, trainer->partySize);
                for (u32 j = 1; j < trainer->partySize; j++)
                {
                    for (u32 k = 0; k < j; k++)
                    {
                        enum Species species = trainer->party[picks[j]].species;

                        if (species == trainer->party[picks[k]].species)
                            EXPECT_EQ(species, SPECIES_NONE); // prints the species
                    }
                }
            }
        }
    }
}

// The second combined measurement, put into the game (the owner, Dec 29; BAL-034).
TEST("Monotype: the others of nine bosses stand nearer their ace, in the pairs and spares too")
{
    static const struct { u16 trainer; u8 own[PARTY_SIZE], size, listed[2]; } bosses[] = // listed: the first pair's levels
    {
        {TRAINER_FLANNERY_1, {33, 33, 31, 31, 33}, 5, {33, 33}},
        {TRAINER_NORMAN_1, {31, 31, 32, 33, 34}, 5, {32, 32}},
        {TRAINER_WINONA_1, {42, 42, 42, 42, 42, 42}, 6, {42, 42}},
        {TRAINER_TATE_AND_LIZA_1, {50, 50, 50, 50, 50, 50}, 6, {50, 50}},
        {TRAINER_JUAN_1, {59, 59, 58, 58, 59, 59}, 6, {58, 58}},
        {TRAINER_PHOEBE, {67, 67, 68, 68, 68, 68}, 6, {68, 68}},
        {TRAINER_GLACIA, {70, 70, 71, 71, 71, 71}, 6, {71, 71}},
        {TRAINER_DRAKE, {67, 67, 68, 69, 69, 70}, 6, {69, 69}},
        {TRAINER_WALLACE, {68, 68, 69, 70, 71, 72}, 6, {71, 71}},
    };

    for (u32 i = 0; i < ARRAY_COUNT(bosses); i++)
    {
        const struct Trainer *trainer = &sGameTrainers[DIFFICULTY_NORMAL][bosses[i].trainer];

        EXPECT(trainer->partySize == bosses[i].size);
        for (u32 j = 0; j < bosses[i].size; j++)
            EXPECT_EQ(trainer->party[j].lvl, bosses[i].own[j]);
        for (u32 j = 0; j < 2; j++)
            EXPECT_EQ(trainer->party[bosses[i].size + j].lvl, bosses[i].listed[j]);
    }
}

TEST("Monotype: Roxanne, Winona and Tate & Liza send their own first two against every type, their rematches their pairs")
{
    static const struct { u8 row; u16 first, rematch; u8 type; } gyms[] = // type: one that faced the first pair
    {
        {0, TRAINER_ROXANNE_1, TRAINER_ROXANNE_5, TYPE_FIGHTING},
        {5, TRAINER_WINONA_1, TRAINER_WINONA_5, TYPE_ELECTRIC},
        {6, TRAINER_TATE_AND_LIZA_1, TRAINER_TATE_AND_LIZA_5, TYPE_DARK},
    };
    u32 picks[PARTY_SIZE];

    for (u32 i = 0; i < ARRAY_COUNT(gyms); i++)
    {
        const struct Trainer *first = &sGameTrainers[DIFFICULTY_NORMAL][gyms[i].first];
        const struct Trainer *rematch = &sGameTrainers[DIFFICULTY_NORMAL][gyms[i].rematch];

        for (u32 type = TYPE_NONE + 1; type < NUMBER_OF_MON_TYPES; type++)
        {
            PickMonotypeBossParty(gyms[i].row, first, FALSE, type, picks, first->partySize);
            for (u32 j = 0; j < first->partySize; j++)
                EXPECT_EQ(picks[j], j);
        }
        PickMonotypeBossParty(gyms[i].row, rematch, TRUE, gyms[i].type, picks, rematch->partySize);
        EXPECT_EQ(picks[0], rematch->partySize);
        EXPECT_EQ(picks[1], rematch->partySize + 1);
    }
}

TEST("Monotype: Brawly and the rival on Route 110 play plainly, Wally on Victory Road, Sidney and Glacia sharply")
{
    static const u16 plain[] = {TRAINER_BRAWLY_1, TRAINER_BRENDAN_ROUTE_110_MUDKIP, TRAINER_BRENDAN_ROUTE_110_TREECKO, TRAINER_BRENDAN_ROUTE_110_TORCHIC,
                                TRAINER_MAY_ROUTE_110_MUDKIP, TRAINER_MAY_ROUTE_110_TREECKO, TRAINER_MAY_ROUTE_110_TORCHIC};
    static const u16 sharp[] = {TRAINER_WALLY_VR_1, TRAINER_SIDNEY, TRAINER_GLACIA};
    static const u16 asListed[] = {TRAINER_BRAWLY_5, TRAINER_WALLY_VR_2, TRAINER_WALLY_MAUVILLE, TRAINER_BRENDAN_ROUTE_119_MUDKIP, TRAINER_PHOEBE};
    const u64 more = AI_FLAG_BASIC_TRAINER | AI_FLAG_SMART_SWITCHING | AI_FLAG_PP_STALL_PREVENTION | AI_FLAG_WEIGH_ABILITY_PREDICTION;
    const u64 listed = AI_FLAG_BASIC_TRAINER | AI_FLAG_ACE_POKEMON;

    for (u32 i = 0; i < ARRAY_COUNT(plain); i++)
        EXPECT(GetMonotypeBossAiFlags(plain[i], listed) == (AI_FLAG_CHECK_BAD_MOVE | AI_FLAG_ACE_POKEMON));
    for (u32 i = 0; i < ARRAY_COUNT(sharp); i++)
        EXPECT(GetMonotypeBossAiFlags(sharp[i], listed) == (listed | more));
    for (u32 i = 0; i < ARRAY_COUNT(asListed); i++)
        EXPECT(GetMonotypeBossAiFlags(asListed[i], listed) == listed);
    // and the battle's AI asks for them
    gBattleTypeFlags = BATTLE_TYPE_TRAINER;
    gBattlerPositions[B_BATTLER_1] = B_POSITION_OPPONENT_LEFT;
    EXPECT((GetAiFlags(TRAINER_SIDNEY, B_BATTLER_1) & more) == more);
    EXPECT(!(GetAiFlags(TRAINER_BRAWLY_1, B_BATTLER_1) & (AI_FLAG_CHECK_VIABILITY | AI_FLAG_TRY_TO_FAINT)));
}

TEST("Monotype: the rival on Route 119, in Lilycove and at Ever Grande comes with one Pokémon fewer")
{
    static const struct { u16 trainer; u8 size, below; } fights[] = // below: the others, under the lead
    {
        {TRAINER_BRENDAN_ROUTE_119_MUDKIP, 3, 4},
        {TRAINER_MAY_LILYCOVE_TORCHIC, 4, 3},
        {TRAINER_BRENDAN_EVER_GRANDE, 5, 2},
    };
    struct Pokemon *party = gParties[B_TRAINER_OPPONENT_A];

    VarSet(VAR_MONOTYPE, TYPE_WATER);
    for (u32 i = 0; i < ARRAY_COUNT(fights); i++)
    {
        EXPECT_EQ(MonotypeBuildGeneratedBoss(party, GetTrainerStructFromId(fights[i].trainer)), fights[i].size);
        for (u32 j = 0; j + 1 < fights[i].size; j++)
            EXPECT_EQ(GetMonData(&party[j], MON_DATA_LEVEL), GetMonData(&party[fights[i].size - 1], MON_DATA_LEVEL) - fights[i].below);
        for (u32 j = fights[i].size; j < PARTY_SIZE; j++)
            EXPECT_EQ(GetMonData(&party[j], MON_DATA_SPECIES), SPECIES_NONE);
    }
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}

// The owner, Dec 29: the rival's last team is one fewer and keeps its Mega. The lowest goes, of two alike the later one,
// but not the last of the highest (the ace) and not the holder of the Mega Stone.
TEST("Monotype: the Pokémon a team comes without is never the ace nor the Mega Stone's holder")
{
    struct Pokemon *party = gParties[B_TRAINER_OPPONENT_A];
    u16 stone = ITEM_SCEPTILITE;

    ZeroEnemyPartyMons();
    CreateMon(&party[0], SPECIES_ZIGZAGOON, 40, 0, OTID_STRUCT_PLAYER_ID);
    CreateMon(&party[1], SPECIES_SCEPTILE, 40, 0, OTID_STRUCT_PLAYER_ID);
    CreateMon(&party[2], SPECIES_SWAMPERT, 42, 0, OTID_STRUCT_PLAYER_ID);
    EXPECT_EQ(GetItemHoldEffect(stone), HOLD_EFFECT_MEGA_STONE);
    SetMonData(&party[1], MON_DATA_HELD_ITEM, &stone);
    EXPECT_EQ(MonotypeDropLowestMon(party, 3), 2); // without the stone the later of the two at 40, Sceptile, would go
    EXPECT_EQ(GetMonData(&party[0], MON_DATA_SPECIES), SPECIES_SCEPTILE);
    EXPECT_EQ(GetMonData(&party[0], MON_DATA_HELD_ITEM), ITEM_SCEPTILITE);
    EXPECT_EQ(GetMonData(&party[1], MON_DATA_SPECIES), SPECIES_SWAMPERT);
    EXPECT_EQ(GetMonData(&party[2], MON_DATA_SPECIES), SPECIES_NONE);
    EXPECT_EQ(MonotypeDropLowestMon(party, 2), 2); // the stone's holder and the ace: nobody may go
    ZeroEnemyPartyMons();
}

TEST("Monotype: Juan and the League have their harder teams: levels, held items, a sixth Pokémon and the shifts per type")
{
    static const struct { u16 trainer, sixth, sixthItem, ace, aceItem; u8 aceLevel; } bosses[] =
    {
        {TRAINER_JUAN_1, SPECIES_WALREIN, ITEM_LEFTOVERS, SPECIES_KINGDRA, ITEM_CHESTO_BERRY, 59},
        {TRAINER_SIDNEY, SPECIES_HOUNDOOM, ITEM_LIFE_ORB, SPECIES_ABSOL, ITEM_ABSOLITE, 67},
        {TRAINER_PHOEBE, SPECIES_DUSKNOIR, ITEM_LEFTOVERS, SPECIES_BANETTE, ITEM_BANETTITE, 68},
        {TRAINER_GLACIA, SPECIES_LAPRAS, ITEM_NONE, SPECIES_GLALIE, ITEM_GLALITITE, 71},
        {TRAINER_DRAKE, SPECIES_DRAGONITE, ITEM_NONE, SPECIES_SALAMENCE, ITEM_SALAMENCITE, 70},
        {TRAINER_WALLACE, SPECIES_MILOTIC, ITEM_LEFTOVERS, SPECIES_GYARADOS, ITEM_GYARADOSITE, 72},
    };
    static const struct { u16 trainer; u8 type; s8 shift; } shifts[] =
    {
        {TRAINER_JUAN_1, TYPE_FLYING, -3}, {TRAINER_JUAN_1, TYPE_DRAGON, -2}, {TRAINER_SIDNEY, TYPE_PSYCHIC, -4}, {TRAINER_PHOEBE, TYPE_PSYCHIC, -4},
        {TRAINER_GLACIA, TYPE_POISON, -1}, {TRAINER_DRAKE, TYPE_ELECTRIC, -3}, {TRAINER_WALLACE, TYPE_ICE, -4}, {TRAINER_WALLACE, TYPE_WATER, -3},
    };

    for (u32 i = 0; i < ARRAY_COUNT(bosses); i++)
    {
        const struct Trainer *trainer = &sGameTrainers[DIFFICULTY_NORMAL][bosses[i].trainer];

        EXPECT(trainer->partySize == PARTY_SIZE);
        EXPECT_EQ(trainer->party[4].species, bosses[i].sixth);
        EXPECT_EQ(trainer->party[4].heldItem, bosses[i].sixthItem);
        EXPECT_EQ(trainer->party[5].species, bosses[i].ace);
        EXPECT_EQ(trainer->party[5].heldItem, bosses[i].aceItem);
        EXPECT_EQ(trainer->party[5].lvl, bosses[i].aceLevel);
    }
    // Sidney's two spares against Psychic, where sMonotypeSwaps counts them from the end of his list.
    const struct Trainer *sidney = &sGameTrainers[DIFFICULTY_NORMAL][TRAINER_SIDNEY];
    EXPECT_EQ(sidney->party[sidney->poolSize - 1].species, SPECIES_LIEPARD);
    EXPECT_EQ(sidney->party[sidney->poolSize - 2].species, SPECIES_SKUNTANK);
    EXPECT_EQ(sidney->party[sidney->poolSize - 2].heldItem, ITEM_SITRUS_BERRY);
    for (u32 i = 0; i < ARRAY_COUNT(shifts); i++)
    {
        VarSet(VAR_MONOTYPE, shifts[i].type);
        EXPECT_EQ(GetMonotypeBossLevelShift(GetTrainerStructFromId(shifts[i].trainer)), shifts[i].shift);
    }
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}

TEST("Monotype: the Leaders' rematch teams are Lv60, their aces Lv62")
{
    static const u16 rematches[] =
    {
        TRAINER_ROXANNE_5, TRAINER_BRAWLY_5, TRAINER_WATTSON_5, TRAINER_FLANNERY_5,
        TRAINER_NORMAN_5, TRAINER_WINONA_5, TRAINER_TATE_AND_LIZA_5, TRAINER_JUAN_5,
    };

    for (u32 i = 0; i < ARRAY_COUNT(rematches); i++)
    {
        const struct Trainer *trainer = &sGameTrainers[DIFFICULTY_NORMAL][rematches[i]];

        for (u32 j = 0; j < max(trainer->partySize, trainer->poolSize); j++)
            EXPECT(trainer->party[j].lvl == 60 || trainer->party[j].lvl == 62); // the swaps too
        EXPECT_EQ(trainer->party[PARTY_SIZE - 1].lvl, 62);
    }
}

TEST("Monotype: Roxanne and Brawly are a level higher against the types that beat them over 90%, the first fight only")
{
    VarSet(VAR_MONOTYPE, TYPE_ICE);
    EXPECT_EQ(GetMonotypeBossLevelShift(GetTrainerStructFromId(TRAINER_ROXANNE_1)), 1);
    EXPECT_EQ(GetMonotypeBossLevelShift(GetTrainerStructFromId(TRAINER_ROXANNE_5)), 0);
    EXPECT(GetMonotypeBossLevelShift(GetTrainerStructFromId(TRAINER_BRAWLY_1)) <= 0);
    VarSet(VAR_MONOTYPE, TYPE_PSYCHIC);
    EXPECT_EQ(GetMonotypeBossLevelShift(GetTrainerStructFromId(TRAINER_BRAWLY_1)), 1);
    VarSet(VAR_MONOTYPE, TYPE_ROCK);
    EXPECT_EQ(GetMonotypeBossLevelShift(GetTrainerStructFromId(TRAINER_ROXANNE_1)), 0);
    VarSet(VAR_MONOTYPE, TYPE_NONE);
    EXPECT_EQ(GetMonotypeBossLevelShift(GetTrainerStructFromId(TRAINER_ROXANNE_1)), 0);
}

// The owner's picks after 159 played games (tickets BAL-006, 009, 010, 012 to 014 and 016).
TEST("Monotype: Roxanne and Brawly are two levels lower, their Gyms' trainers still under them")
{
    static const struct { u16 leader; u8 ace; u16 trainers[6]; } gyms[] =
    {
        {TRAINER_ROXANNE_1, 11, {TRAINER_JOSH, TRAINER_TOMMY, TRAINER_MARC}},
        {TRAINER_BRAWLY_1, 16, {TRAINER_TAKAO, TRAINER_JOCELYN, TRAINER_LAURA, TRAINER_BRENDEN, TRAINER_CRISTIAN, TRAINER_LILITH}},
    };

    for (u32 i = 0; i < ARRAY_COUNT(gyms); i++)
    {
        const struct Trainer *leader = &sGameTrainers[DIFFICULTY_NORMAL][gyms[i].leader];

        EXPECT_EQ(leader->party[leader->partySize - 1].lvl, gyms[i].ace);
        for (u32 j = 0; j < leader->poolSize; j++)
            EXPECT_LE(leader->party[j].lvl, gyms[i].ace);
        for (u32 j = 0; j < ARRAY_COUNT(gyms[i].trainers) && gyms[i].trainers[j] != TRAINER_NONE; j++)
        {
            const struct Trainer *trainer = &sGameTrainers[DIFFICULTY_NORMAL][gyms[i].trainers[j]];

            for (u32 k = 0; k < trainer->partySize; k++)
                EXPECT_LE(trainer->party[k].lvl + 2, gyms[i].ace);
        }
    }
}

TEST("Monotype: no Leader is raised against a type that loses to them, and Tate & Liza are against the types that always won")
{
    static const struct { u16 trainer; u8 type; s8 shift; } shifts[] =
    {
        {TRAINER_WINONA_1, TYPE_GRASS, 0}, {TRAINER_WINONA_1, TYPE_DARK, 0}, {TRAINER_FLANNERY_1, TYPE_DRAGON, 0}, {TRAINER_NORMAN_1, TYPE_ICE, 0},
        {TRAINER_JUAN_1, TYPE_POISON, 0}, {TRAINER_JUAN_1, TYPE_ICE, -1}, {TRAINER_JUAN_1, TYPE_GRASS, 0}, {TRAINER_JUAN_1, TYPE_ELECTRIC, 0},
        {TRAINER_JUAN_1, TYPE_GHOST, 0}, {TRAINER_JUAN_1, TYPE_PSYCHIC, 1}, {TRAINER_JUAN_1, TYPE_ROCK, -4},
        {TRAINER_TATE_AND_LIZA_1, TYPE_DARK, 3}, {TRAINER_TATE_AND_LIZA_1, TYPE_GHOST, 3}, {TRAINER_TATE_AND_LIZA_1, TYPE_STEEL, 3},
        {TRAINER_TATE_AND_LIZA_1, TYPE_BUG, 1}, {TRAINER_TATE_AND_LIZA_1, TYPE_FIRE, 1},
    };

    for (u32 i = 0; i < ARRAY_COUNT(shifts); i++)
    {
        VarSet(VAR_MONOTYPE, shifts[i].type);
        EXPECT_EQ(GetMonotypeBossLevelShift(GetTrainerStructFromId(shifts[i].trainer)), shifts[i].shift);
    }
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}

TEST("Monotype: the rival and Wally are not raised against the types that lose to them, and the rival in Rustboro is a level lower")
{
    // Fighting in Rustboro (two) and Dark on Route 110 (one) also have levels taken off: they still lost nearly every try.
    // The lead, two levels above the rest, comes out last.
    static const struct { u16 trainer; u8 type, size, ace; } fights[] =
    {
        {TRAINER_MAY_RUSTBORO_TORCHIC, TYPE_FIGHTING, 2, 13}, {TRAINER_MAY_RUSTBORO_TORCHIC, TYPE_BUG, 2, 15}, {TRAINER_BRENDAN_RUSTBORO_MUDKIP, TYPE_GHOST, 2, 15},
        {TRAINER_MAY_RUSTBORO_TORCHIC, TYPE_WATER, 2, 15}, {TRAINER_MAY_RUSTBORO_TORCHIC, TYPE_NORMAL, 2, 16},
        {TRAINER_MAY_ROUTE_110_TORCHIC, TYPE_ELECTRIC, 3, 20}, {TRAINER_MAY_ROUTE_110_TORCHIC, TYPE_DARK, 3, 19}, {TRAINER_MAY_ROUTE_110_TORCHIC, TYPE_NORMAL, 3, 19},
        {TRAINER_WALLY_MAUVILLE, TYPE_GRASS, 3, 21}, {TRAINER_WALLY_MAUVILLE, TYPE_DRAGON, 3, 21}, {TRAINER_WALLY_MAUVILLE, TYPE_BUG, 3, 23},
    };
    struct Pokemon *party = gParties[B_TRAINER_OPPONENT_A];

    for (u32 i = 0; i < ARRAY_COUNT(fights); i++)
    {
        VarSet(VAR_MONOTYPE, fights[i].type);
        EXPECT_EQ(MonotypeBuildGeneratedBoss(party, GetTrainerStructFromId(fights[i].trainer)), fights[i].size);
        EXPECT_EQ(GetMonData(&party[fights[i].size - 1], MON_DATA_LEVEL), fights[i].ace);
    }
    // At Lv20 the lead against Dark was a Lucario, and that fight was lost nearly every time.
    VarSet(VAR_MONOTYPE, TYPE_DARK);
    MonotypeBuildGeneratedBoss(party, GetTrainerStructFromId(TRAINER_BRENDAN_ROUTE_110_MUDKIP));
    EXPECT_EQ(GetMonData(&party[2], MON_DATA_SPECIES), SPECIES_RIOLU);
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}

TEST("Monotype: Tate & Liza switch, and Wallace switches and has better held items on his two weakest Pokémon")
{
    static const struct { u16 species, item, move; } sets[] =
    {
        {SPECIES_WAILORD, ITEM_CHOICE_SCARF, MOVE_EARTHQUAKE}, {SPECIES_SEAKING, ITEM_CHOICE_BAND, MOVE_MEGAHORN},
    };
    const struct Trainer *twins = &sGameTrainers[DIFFICULTY_NORMAL][TRAINER_TATE_AND_LIZA_1];
    const struct Trainer *wallace = &sGameTrainers[DIFFICULTY_NORMAL][TRAINER_WALLACE];

    EXPECT(twins->aiFlags & AI_FLAG_SMART_SWITCHING);
    EXPECT(wallace->aiFlags & AI_FLAG_SMART_SWITCHING);
    for (u32 i = 0; i < ARRAY_COUNT(sets); i++)
    {
        const struct TrainerMon *mon = NULL;
        bool32 knows = FALSE;

        for (u32 j = 0; j < wallace->poolSize; j++)
        {
            if (wallace->party[j].species == sets[i].species)
                mon = &wallace->party[j];
        }
        ASSUME(mon != NULL);
        EXPECT_EQ(mon->heldItem, sets[i].item);
        for (u32 j = 0; j < MAX_MON_MOVES; j++)
            knows |= mon->moves[j] == sets[i].move;
        EXPECT(knows);
    }
}

TEST("Monotype: Maxie at the Space Center and Archie in the Seafloor Cavern stand at the player's level, under the next Leader")
{
    static const struct { u16 trainer; u8 ace, below; } bosses[] =
    {
        {TRAINER_MAXIE_MOSSDEEP, 52, 59}, {TRAINER_ARCHIE, 50, 59},
    };

    for (u32 i = 0; i < ARRAY_COUNT(bosses); i++)
    {
        const struct Trainer *trainer = &sGameTrainers[DIFFICULTY_NORMAL][bosses[i].trainer];
        u32 items = 0;

        EXPECT_EQ(trainer->party[trainer->partySize - 1].lvl, bosses[i].ace);
        for (u32 j = 0; j < trainer->partySize; j++)
        {
            EXPECT_GE(trainer->party[j].lvl, 47);
            EXPECT_LT(trainer->party[j].lvl, bosses[i].below);
            items += trainer->party[j].heldItem != ITEM_NONE;
        }
        EXPECT_GE(items, 2);
    }
}

TEST("Monotype: a trainer's team is rolled the same wherever the team lies in the ROM (BUG-018)")
{
    // Two trainers alike in everything but the address of their team, as one trainer is in two builds.
    static const struct TrainerMon sHere[] = {{.species = SPECIES_WOBBUFFET, .lvl = 10}};
    static const struct TrainerMon sThere[] = {{.species = SPECIES_WOBBUFFET, .lvl = 10}};
    struct Trainer here, there, other;
    rng_value_t a, b, c;

    memcpy(&here, GetTrainerStructFromId(TRAINER_ROXANNE_1), sizeof(here));
    memcpy(&there, &here, sizeof(there));
    memcpy(&other, &here, sizeof(other));
    here.party = sHere;
    there.party = sThere;
    other.party = sHere;
    other.trainerPic++; // another trainer is still rolled another way
    EXPECT(&sHere[0] != &sThere[0]);
    a = GeneratePartySeed(&here);
    b = GeneratePartySeed(&there);
    c = GeneratePartySeed(&other);
    EXPECT(memcmp(&a, &b, sizeof(a)) == 0);
    EXPECT(memcmp(&a, &c, sizeof(a)) != 0);
}

// A move the species, or a stage before it, can come by: by level, as an egg move or taught.
static bool32 CanKnow(enum Species species, enum Move move)
{
    for (; species != SPECIES_NONE; species = GetSpeciesPreEvolution(species))
    {
        const struct LevelUpMove *learnset = GetSpeciesLevelUpLearnset(species);
        const u16 *eggMoves = GetSpeciesEggMoves(species);

        for (u32 i = 0; learnset[i].move != LEVEL_UP_MOVE_END; i++)
        {
            if (learnset[i].move == move)
                return TRUE;
        }
        for (u32 i = 0; eggMoves[i] != MOVE_UNAVAILABLE; i++)
        {
            if (eggMoves[i] == move)
                return TRUE;
        }
        if (CanLearnTeachableMove(species, move))
            return TRUE;
    }
    return FALSE;
}

// The level from which the species can stand in a team: the highest level an evolution on the way to it asks for.
static u32 LeastLevel(enum Species species)
{
    u32 least = 1;

    for (enum Species before = GetSpeciesPreEvolution(species); before != SPECIES_NONE; species = before, before = GetSpeciesPreEvolution(species))
    {
        const struct Evolution *evolutions = GetSpeciesEvolutions(before);

        for (u32 i = 0; evolutions[i].method != EVOLUTIONS_END; i++)
        {
            if (evolutions[i].targetSpecies == species && evolutions[i].method == EVO_LEVEL)
                least = max(least, evolutions[i].param);
        }
    }
    return least;
}

// Brandon and the nineteen trainers around him (BAL-055): the teams of the owner's table, not yet placed on a map.
TEST("Monotype: Brandon's Gym, the tower, the Underpass and the Ember Dig have their trainers, legal at the table's levels")
{
    static const struct { u16 trainer; u8 trainerClass, level, aceLevel; u16 species[5]; } teams[] = // the ace: a fifth
    {
        // the tower's floors
        {TRAINER_IDRIS, TRAINER_CLASS_RUIN_MANIAC, 37, 0, {SPECIES_SANDSLASH, SPECIES_DONPHAN, SPECIES_SOLROCK}},
        {TRAINER_ROWAN, TRAINER_CLASS_CAMPER, 37, 0, {SPECIES_CACTURNE, SPECIES_FEAROW, SPECIES_DUGTRIO}},
        {TRAINER_TANSY, TRAINER_CLASS_PICNICKER, 37, 0, {SPECIES_LUNATONE, SPECIES_ROSELIA, SPECIES_SWELLOW}},
        {TRAINER_NADIR, TRAINER_CLASS_BLACK_BELT, 37, 0, {SPECIES_HARIYAMA, SPECIES_MEDICHAM, SPECIES_BRELOOM}},
        // the Desert Underpass
        {TRAINER_PELHAM, TRAINER_CLASS_RUIN_MANIAC, 37, 0, {SPECIES_MAROWAK, SPECIES_LAIRON, SPECIES_NOSEPASS}},
        {TRAINER_HOLT, TRAINER_CLASS_HIKER, 37, 0, {SPECIES_ONIX, SPECIES_DONPHAN, SPECIES_TORKOAL}},
        {TRAINER_EMIL, TRAINER_CLASS_POKEMANIAC, 37, 0, {SPECIES_LILEEP, SPECIES_ANORITH, SPECIES_KABUTO}},
        {TRAINER_SABLE, TRAINER_CLASS_HEX_MANIAC, 37, 0, {SPECIES_DUSCLOPS, SPECIES_BANETTE, SPECIES_SABLEYE}},
        {TRAINER_PIERS, TRAINER_CLASS_COLLECTOR, 37, 0, {SPECIES_SEVIPER, SPECIES_ZANGOOSE, SPECIES_MAWILE}},
        // Brandon's Gym
        {TRAINER_LAZAR, TRAINER_CLASS_RUIN_MANIAC, 39, 0, {SPECIES_SANDSLASH, SPECIES_DONPHAN, SPECIES_SIGILYPH}},
        {TRAINER_GIDEON, TRAINER_CLASS_HIKER, 39, 0, {SPECIES_GOLEM, SPECIES_QUAGSIRE, SPECIES_SKARMORY}},
        {TRAINER_THEO, TRAINER_CLASS_COOLTRAINER, 39, 0, {SPECIES_CAMERUPT, SPECIES_GABITE, SPECIES_CACTURNE}},
        {TRAINER_AMARA, TRAINER_CLASS_COOLTRAINER, 39, 0, {SPECIES_WHISCASH, SPECIES_NIDOQUEEN, SPECIES_SOLROCK}},
        // the Ember Dig
        {TRAINER_GRUNT_EMBER_DIG_1, TRAINER_CLASS_TEAM_MAGMA, 38, 0, {SPECIES_MIGHTYENA, SPECIES_CAMERUPT, SPECIES_GOLBAT}},
        {TRAINER_GRUNT_EMBER_DIG_2, TRAINER_CLASS_TEAM_MAGMA, 38, 0, {SPECIES_HOUNDOOM, SPECIES_SANDSLASH, SPECIES_WEEZING}},
        {TRAINER_GRUNT_EMBER_DIG_3, TRAINER_CLASS_TEAM_MAGMA, 38, 0, {SPECIES_TORKOAL, SPECIES_GOLBAT, SPECIES_MIGHTYENA}},
        {TRAINER_GRUNT_EMBER_DIG_4, TRAINER_CLASS_TEAM_MAGMA, 38, 0, {SPECIES_MAGCARGO, SPECIES_WEEZING, SPECIES_HOUNDOOM}},
        {TRAINER_GRUNT_EMBER_DIG_5, TRAINER_CLASS_TEAM_MAGMA, 38, 0, {SPECIES_CAMERUPT, SPECIES_TORKOAL, SPECIES_MIGHTYENA}},
        {TRAINER_TABITHA_EMBER_DIG, TRAINER_CLASS_MAGMA_ADMIN, 41, 42,
         {SPECIES_MIGHTYENA, SPECIES_GOLBAT, SPECIES_WEEZING, SPECIES_CACTURNE, SPECIES_CAMERUPT}},
    };
    struct Pokemon *party = gParties[B_TRAINER_OPPONENT_A];
    const struct Trainer *brandon = &sGameTrainers[DIFFICULTY_NORMAL][TRAINER_BRANDON_1];

    EXPECT_GE(MAX_TRAINERS_COUNT, 864 + 107); // room for the whole campaign's trainers, not these alone
    EXPECT_EQ(ARRAY_COUNT(teams) + 1, 20);
    VarSet(VAR_MONOTYPE, TYPE_NONE);
    for (u32 i = 0; i < ARRAY_COUNT(teams); i++)
    {
        const struct Trainer *trainer = &sGameTrainers[DIFFICULTY_NORMAL][teams[i].trainer];
        u32 size = teams[i].aceLevel != 0 ? 5 : 3;

        EXPECT_EQ(trainer->trainerClass, teams[i].trainerClass);
        EXPECT(trainer->partySize == size); // a bit-field
        CreateNPCTrainerPartyFromTrainer(party, trainer);
        for (u32 j = 0; j < size; j++)
        {
            enum Species species = GetMonData(&party[j], MON_DATA_SPECIES);
            u32 level = GetMonData(&party[j], MON_DATA_LEVEL);

            EXPECT_EQ(species, teams[i].species[j]);
            EXPECT_EQ(level, teams[i].aceLevel != 0 && j == size - 1 ? teams[i].aceLevel : teams[i].level);
            if (level < LeastLevel(species))
                EXPECT_EQ(species, SPECIES_NONE); // prints the species
            EXPECT_NE(GetMonData(&party[j], MON_DATA_MOVE1), MOVE_NONE);
            for (u32 k = 0; k < MAX_MON_MOVES; k++)
            {
                enum Move move = GetMonData(&party[j], MON_DATA_MOVE1 + k);

                EXPECT_NE(move, MOVE_SELF_DESTRUCT);
                // Needle Arm, from Tabitha's Hideout team, was Cacturne's in earlier games: check_sets.py counts those.
                if (species == SPECIES_CACTURNE && move == MOVE_NEEDLE_ARM)
                    continue;
                if (move != MOVE_NONE && !CanKnow(species, move))
                    EXPECT_EQ(move, MOVE_NONE); // prints the move
            }
        }
    }
    EXPECT_EQ(sGameTrainers[DIFFICULTY_NORMAL][TRAINER_TABITHA_EMBER_DIG].items[0], ITEM_SUPER_POTION);
    EXPECT_EQ(sGameTrainers[DIFFICULTY_NORMAL][TRAINER_TABITHA_EMBER_DIG].party[4].heldItem, ITEM_SITRUS_BERRY);

    // Brandon: every Pokémon of his list, the swaps too.
    for (u32 j = 0; j < brandon->poolSize; j++)
    {
        const struct TrainerMon *mon = &brandon->party[j];

        if (mon->lvl < LeastLevel(mon->species))
            EXPECT_EQ(mon->species, SPECIES_NONE); // prints the species
        for (u32 k = 0; k < MAX_MON_MOVES; k++)
        {
            EXPECT_NE(mon->moves[k], MOVE_NONE);
            EXPECT_NE(mon->moves[k], MOVE_SELF_DESTRUCT);
            if (!CanKnow(mon->species, mon->moves[k]))
                EXPECT_EQ(mon->moves[k], MOVE_NONE); // prints the move
        }
    }
}

TEST("Monotype: Brandon is a Leader with the table's five, and the swap each type meets")
{
    static const struct { u16 species; u8 level; u16 item; u16 moves[MAX_MON_MOVES]; } list[] =
    {
        {SPECIES_HIPPOWDON, 40, ITEM_NONE, {MOVE_DIG, MOVE_CRUNCH, MOVE_ROCK_SLIDE, MOVE_YAWN}},
        {SPECIES_KROOKODILE, 40, ITEM_NONE, {MOVE_DIG, MOVE_CRUNCH, MOVE_BRICK_BREAK, MOVE_SCARY_FACE}},
        {SPECIES_RUNERIGUS, 38, ITEM_NONE, {MOVE_SHADOW_CLAW, MOVE_WILL_O_WISP, MOVE_ROCK_TOMB, MOVE_PROTECT}},
        {SPECIES_VIBRAVA, 38, ITEM_NONE, {MOVE_EARTH_POWER, MOVE_DRAGON_BREATH, MOVE_BUG_BUZZ, MOVE_SCREECH}},
        {SPECIES_CLAYDOL, 41, ITEM_SITRUS_BERRY, {MOVE_EARTHQUAKE, MOVE_EXTRASENSORY, MOVE_ANCIENT_POWER, MOVE_COSMIC_POWER}},
        // pair 1: Water
        {SPECIES_TOEDSCRUEL, 40, ITEM_MIRACLE_SEED, {MOVE_ENERGY_BALL, MOVE_MUD_SHOT, MOVE_HEX, MOVE_STUN_SPORE}},
        {SPECIES_TORTERRA, 40, ITEM_NONE, {MOVE_SEED_BOMB, MOVE_CRUNCH, MOVE_ROCK_SLIDE, MOVE_SYNTHESIS}},
        // pair 2: the types he walls
        {SPECIES_KROKOROK, 37, ITEM_NONE, {MOVE_CRUNCH, MOVE_FOUL_PLAY, MOVE_SAND_TOMB, MOVE_SCARY_FACE}},
        {SPECIES_GOLETT, 37, ITEM_NONE, {MOVE_SHADOW_PUNCH, MOVE_MEGA_PUNCH, MOVE_NIGHT_SHADE, MOVE_DEFENSE_CURL}},
        // pair 3: Grass and Ice
        {SPECIES_CAMERUPT, 40, ITEM_CHARCOAL, {MOVE_LAVA_PLUME, MOVE_EARTH_POWER, MOVE_ROCK_SLIDE, MOVE_YAWN}},
        {SPECIES_EXCADRILL, 40, ITEM_NONE, {MOVE_IRON_HEAD, MOVE_DIG, MOVE_ROCK_SLIDE, MOVE_HONE_CLAWS}},
        // pair 4: Electric
        {SPECIES_COFAGRIGUS, 38, ITEM_NONE, {MOVE_HEX, MOVE_WILL_O_WISP, MOVE_PROTECT, MOVE_SHADOW_CLAW}},
        {SPECIES_SIGILYPH, 38, ITEM_NONE, {MOVE_AIR_SLASH, MOVE_PSYBEAM, MOVE_COSMIC_POWER, MOVE_WHIRLWIND}},
        // the spare: the ace without a Ground move
        {SPECIES_CLAYDOL, 41, ITEM_SITRUS_BERRY, {MOVE_EXTRASENSORY, MOVE_ICE_BEAM, MOVE_SHADOW_BALL, MOVE_COSMIC_POWER}},
    };
    static const struct { u8 type; u16 first, second; bool8 spare; } byType[] =
    {
        {TYPE_NORMAL, SPECIES_HIPPOWDON, SPECIES_KROOKODILE, FALSE},
        {TYPE_FIGHTING, SPECIES_HIPPOWDON, SPECIES_KROOKODILE, FALSE},
        {TYPE_FLYING, SPECIES_HIPPOWDON, SPECIES_KROOKODILE, FALSE},
        {TYPE_POISON, SPECIES_KROKOROK, SPECIES_GOLETT, TRUE},
        {TYPE_GROUND, SPECIES_HIPPOWDON, SPECIES_KROOKODILE, FALSE},
        {TYPE_ROCK, SPECIES_KROKOROK, SPECIES_GOLETT, TRUE},
        {TYPE_BUG, SPECIES_HIPPOWDON, SPECIES_KROOKODILE, FALSE},
        {TYPE_GHOST, SPECIES_KROKOROK, SPECIES_GOLETT, FALSE},
        {TYPE_STEEL, SPECIES_KROKOROK, SPECIES_GOLETT, TRUE},
        {TYPE_FIRE, SPECIES_KROKOROK, SPECIES_GOLETT, TRUE},
        {TYPE_WATER, SPECIES_TOEDSCRUEL, SPECIES_TORTERRA, FALSE},
        {TYPE_GRASS, SPECIES_CAMERUPT, SPECIES_EXCADRILL, FALSE},
        {TYPE_ELECTRIC, SPECIES_COFAGRIGUS, SPECIES_SIGILYPH, TRUE},
        {TYPE_PSYCHIC, SPECIES_KROKOROK, SPECIES_GOLETT, FALSE},
        {TYPE_ICE, SPECIES_CAMERUPT, SPECIES_EXCADRILL, FALSE},
        {TYPE_DRAGON, SPECIES_HIPPOWDON, SPECIES_KROOKODILE, FALSE},
        {TYPE_DARK, SPECIES_HIPPOWDON, SPECIES_KROOKODILE, FALSE},
        {TYPE_FAIRY, SPECIES_HIPPOWDON, SPECIES_KROOKODILE, FALSE},
    };
    const struct Trainer *brandon = &sGameTrainers[DIFFICULTY_NORMAL][TRAINER_BRANDON_1];
    const struct Trainer *norman = &sGameTrainers[DIFFICULTY_NORMAL][TRAINER_NORMAN_1];
    u32 picks[PARTY_SIZE];

    EXPECT_EQ(brandon->trainerClass, TRAINER_CLASS_LEADER);
    EXPECT_EQ(brandon->items[0], ITEM_HYPER_POTION);
    EXPECT_EQ(brandon->items[1], ITEM_NONE);
    EXPECT(brandon->aiFlags == norman->aiFlags);
    EXPECT(brandon->partySize == 5);
    EXPECT_EQ(brandon->poolSize, ARRAY_COUNT(list));
    for (u32 i = 0; i < ARRAY_COUNT(list); i++)
    {
        const struct TrainerMon *mon = &brandon->party[i];

        EXPECT_EQ(mon->species, list[i].species);
        EXPECT_EQ(mon->lvl, list[i].level);
        EXPECT_EQ(mon->heldItem, list[i].item);
        EXPECT_EQ(mon->iv, norman->party[0].iv);
        for (u32 j = 0; j < MAX_MON_MOVES; j++)
            EXPECT_EQ(mon->moves[j], list[i].moves[j]);
    }
    EXPECT_EQ(brandon->party[0].ability, ABILITY_SAND_STREAM);

    EXPECT_EQ(ARRAY_COUNT(byType), NUMBER_OF_MON_TYPES - 3); // every type of Pokémon: not none, Mystery or Stellar
    for (u32 i = 0; i < ARRAY_COUNT(byType); i++)
    {
        const struct TrainerMon *ace;

        VarSet(VAR_MONOTYPE, byType[i].type);
        EXPECT(GetMonotypeBossParty(GetTrainerStructFromId(TRAINER_BRANDON_1), picks, 5)); // he is a tailored boss
        EXPECT_EQ(GetMonotypeBossLevelShift(GetTrainerStructFromId(TRAINER_BRANDON_1)), 0);
        PickMonotypeBossParty(15, brandon, FALSE, byType[i].type, picks, brandon->partySize); // his row of sMonotypeBosses
        ace = &brandon->party[picks[4]];
        EXPECT_EQ(brandon->party[picks[0]].species, byType[i].first);
        EXPECT_EQ(brandon->party[picks[1]].species, byType[i].second);
        EXPECT_EQ(brandon->party[picks[2]].species, SPECIES_RUNERIGUS);
        EXPECT_EQ(brandon->party[picks[3]].species, SPECIES_VIBRAVA);
        EXPECT_EQ(ace->species, SPECIES_CLAYDOL);
        EXPECT_EQ(ace->moves[0], byType[i].spare ? MOVE_EXTRASENSORY : MOVE_EARTHQUAKE);
    }
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}
