#include "global.h"
#include "battle.h"
#include "battle_partner.h"
#include "battle_setup.h"
#include "battle_util.h"
#include "data.h"
#include "event_data.h"
#include "field_screen_effect.h"
#include "item.h"
#include "main.h"
#include "monotype.h"
#include "monotype_sim.h"
#include "overworld.h"
#include "party_menu.h"
#include "pokemon.h"
#include "random.h"
#include "regions.h"
#include "rtc.h"
#include "shop_criteria.h"
#include "wild_encounter.h"
#include "constants/battle_ai.h"
#include "constants/battle_partner.h"
#include "constants/opponents.h"

EWRAM_DATA struct MonotypeSim gMonotypeSim = {0};
EWRAM_DATA u16 gMonotypeSimBag[4] = {0};

static u32 PartyHpPercent(struct Pokemon *party)
{
    u32 hp = 0, maxHp = 0;

    for (u32 i = 0; i < PARTY_SIZE; i++)
    {
        if (GetMonData(&party[i], MON_DATA_SPECIES) != SPECIES_NONE)
        {
            hp += GetMonData(&party[i], MON_DATA_HP);
            maxHp += GetMonData(&party[i], MON_DATA_MAX_HP);
        }
    }
    return maxHp != 0 ? hp * 100 / maxHp : 0;
}

// Twice the median of `levels`, which it sorts: twice, because the median of an even number can lie between two levels.
s32 MonotypeSim_TwiceMedian(s32 *levels, u32 count)
{
    s32 temp;

    for (u32 i = 1; i < count; i++)
    {
        for (u32 j = i; j > 0 && levels[j] < levels[j - 1]; j--)
            SWAP(levels[j], levels[j - 1], temp);
    }
    return count != 0 ? levels[(count - 1) / 2] + levels[count / 2] : 0;
}

static u32 GetAceLevel(void)
{
    u32 ace = 0;

    for (u32 i = 0; i < PARTY_SIZE; i++)
    {
        if (GetMonData(&gParties[B_TRAINER_OPPONENT_A][i], MON_DATA_SPECIES) != SPECIES_NONE)
            ace = max(ace, GetMonData(&gParties[B_TRAINER_OPPONENT_A][i], MON_DATA_LEVEL));
        if (HasAnyBattleFlags(BATTLE_TYPE_TWO_OPPONENTS) && GetMonData(&gParties[B_TRAINER_OPPONENT_B][i], MON_DATA_SPECIES) != SPECIES_NONE)
            ace = max(ace, GetMonData(&gParties[B_TRAINER_OPPONENT_B][i], MON_DATA_LEVEL));
    }
    return ace;
}

// The battle clears the opponent's party before it hands back control. It calls this on several frames,
// so only the first one, with the party still there, counts.
void MonotypeSim_RecordFoeHp(void)
{
    if (gMonotypeSim.state == MONOTYPE_SIM_RUNNING && GetMonData(&gParties[B_TRAINER_OPPONENT_A][0], MON_DATA_SPECIES) != SPECIES_NONE)
    {
        gMonotypeSim.foeHp = PartyHpPercent(gParties[B_TRAINER_OPPONENT_A]);
        gMonotypeSim.aceLevel = GetAceLevel(); // of the team that was fought, not of the one that was planned with
    }
}

static void CB2_EndSimBattle(void)
{
    gMonotypeSim.outcome = gBattleOutcome;
    gMonotypeSim.turns = min(gBattleResults.battleTurnCounter, 255);
    gMonotypeSim.playerHp = PartyHpPercent(gParties[B_TRAINER_PLAYER]);
    FlagClear(B_FLAG_AI_VS_AI_BATTLE);
    gMonotypeSim.state = MONOTYPE_SIM_DONE;
    SetMainCallback2(CB2_ReturnToField); // never a whiteout: the next request starts from the same spot
    gFieldCallback = FieldCB_ReturnToFieldNoScriptCheckMusic;
}

// The built-in levels players are sampled around, where not the boss's own highest level; agents/sim/sim.py --levels
// replaces them for the run with levels read from played games (agents/sim/levels_from_games.py). The League is fought
// in a row, and the player gains about a level a fight whatever levels the team in front of them has. The Gyms raised
// on Dec 16 keep the old ace's level: that is where players arrive (the routes did not change), so the raise shows.
static const u16 sLeagueLevels[][2] =
{
    // Dec 18, after the legendary spots and rematches moved before the League: calculated with the game's
    // experience formula for the shortest way (agents/results/dex/exp.py), not played yet.
    // Between the shortest way (3 spots, 4 rematches) and everything (6 and 8), with the spots' grunts.
    // Dec 24: 41 played games came to Sidney with 69 to 71, on the way through; the low end of what was seen.
    {TRAINER_SIDNEY, 66}, {TRAINER_PHOEBE, 67}, {TRAINER_GLACIA, 67}, {TRAINER_DRAKE, 68}, {TRAINER_WALLACE, 69},
    {TRAINER_MAXIE_TERRA_CAVE, 52}, {TRAINER_ARCHIE_MARINE_CAVE, 54},
    {TRAINER_MAXIE_MOSSDEEP, 52}, {TRAINER_ARCHIE, 52}, // the team's average in 157 played games
    {TRAINER_ROXANNE_5, 55}, {TRAINER_BRAWLY_5, 55}, {TRAINER_WATTSON_5, 55}, {TRAINER_FLANNERY_5, 55},
    {TRAINER_NORMAN_5, 55}, {TRAINER_WINONA_5, 55}, {TRAINER_TATE_AND_LIZA_5, 55}, {TRAINER_JUAN_5, 55},
    // Dec 23: the team's average at the first try in 7 to 12 agent runs (12, 17, 24, 30, 32, 40, 48, 53), the first
    // two a level higher for the double experience there was before Badge 3 then (none now, BAL-022).
    {TRAINER_ROXANNE_1, 13}, {TRAINER_BRAWLY_1, 18}, {TRAINER_WATTSON_1, 24}, {TRAINER_FLANNERY_1, 30},
    {TRAINER_NORMAN_1, 32}, {TRAINER_WINONA_1, 40}, {TRAINER_TATE_AND_LIZA_1, 48}, {TRAINER_JUAN_1, 53},
};

// The mentor's Gym TM, handed over after a loss: TMs can be used again and again, so everyone in the party who can
// learn the move knows it, in a free slot or in place of the move picked last. Returns the move.
u32 MonotypeSim_TeachGymTm(u32 type, u32 gym)
{
    enum Move move = GetItemTMHMMoveId(GetMonotypeGymTm(type, gym));

    for (u32 i = 0; i < PARTY_SIZE; i++)
    {
        struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][i];
        u32 species = GetMonData(mon, MON_DATA_SPECIES), slot = MAX_MON_MOVES - 1;

        if (species == SPECIES_NONE || !CanLearnTeachableMove(species, move) || MonKnowsMove(mon, move))
            continue;
        while (slot > 0 && GetMonData(mon, MON_DATA_MOVE1 + slot - 1) == MOVE_NONE)
            slot--;
        SetMonMoveSlot(mon, move, slot);
    }
    return move;
}

// What the slot says of a Pokémon beside its species, level and moves: what its games so far have done for it.
void MonotypeSim_FinishMon(struct Pokemon *mon, const struct MonotypeSimSlot *slot)
{
    u16 hp;

    for (u32 stat = 0; stat < NUM_STATS; stat++)
        SetMonData(mon, MON_DATA_HP_EV + stat, &slot->effort);
    SetMonData(mon, MON_DATA_FRIENDSHIP, &slot->friendship);
    CalculateMonStats(mon);
    hp = GetMonData(mon, MON_DATA_MAX_HP);
    if (slot->hp < 100)
        hp = slot->hp == 0 ? 0 : max(1, hp * slot->hp / 100);
    SetMonData(mon, MON_DATA_HP, &hp);
}

// The team of a played game, as `party` lists it.
static void BuildReplayTeam(const struct MonotypeSim *sim)
{
    rng_value_t rng = LocalRandomSeed(sim->seed);

    ZeroPartyMons(gParties[B_TRAINER_PLAYER]);
    for (u32 i = 0; i < PARTY_SIZE && sim->party[i].species != SPECIES_NONE; i++)
    {
        struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][i];

        CreateMonWithIVs(mon, sim->party[i].species, sim->party[i].level, LocalRandom32(&rng), OTID_STRUCT_PLAYER_ID,
                         sim->slots[i].kind >= MONOTYPE_SIM_SLOT_GUARDIAN ? MAX_PER_STAT_IVS : 15);
        for (u32 j = 0; j < MAX_MON_MOVES; j++)
            SetMonMoveSlot(mon, sim->party[i].moves[j], j);
        SetMonData(mon, MON_DATA_HELD_ITEM, &sim->party[i].item);
        MonotypeSim_FinishMon(mon, &sim->slots[i]);
    }
}

// What the mentor has said to this player before the fight, or NULL.
static const struct MonotypeGymAdvice *GetSimAdvice(const struct MonotypeSim *sim, u32 trainerClass)
{
    if (sim->controlled) // away from the Gyms: what he said at the last one
        return sim->adviceGym != 0 ? GetMonotypeGymAdvice(sim->type, sim->adviceGym - 1) : NULL;
    // before a Gym's first fight, not before the rematches or any other boss
    return trainerClass == TRAINER_CLASS_LEADER && sim->badges < NUM_BADGES ? GetMonotypeGymAdvice(sim->type, sim->badges) : NULL;
}

// The player's team for this request, at `level`, against a trainer of this class.
void MonotypeSim_BuildTeam(const struct MonotypeSim *sim, u32 level, u32 trainerClass)
{
    bool32 league = trainerClass == TRAINER_CLASS_ELITE_FOUR || trainerClass == TRAINER_CLASS_CHAMPION;
    const struct MonotypeGymAdvice *advice = GetSimAdvice(sim, trainerClass);
    bool32 gym = trainerClass == TRAINER_CLASS_LEADER && sim->badges < NUM_BADGES;

    if (sim->team == MONOTYPE_SIM_TEAM_REPLAY)
    {
        BuildReplayTeam(sim);
        return;
    }
    if (sim->team == MONOTYPE_SIM_TEAM_SHAPED)
        MonotypeBuildShapedTeam(gParties[B_TRAINER_PLAYER], sim, level, advice);
    else
        MonotypeBuildPlayerTeam(gParties[B_TRAINER_PLAYER], sim->type, sim->badges, level, sim->partySize, sim->style, sim->items, sim->seed, sim->carry,
                                league ? 2 + ((sim->seed >> 9) & 1) : 0, // the League: two or three guardians and legendaries
                                sim->mentor & MONOTYPE_SIM_ADVISED ? advice : NULL);
    if (gym && (sim->mentor & MONOTYPE_SIM_GYM_TM))
        MonotypeSim_TeachGymTm(sim->type, sim->badges);
}

// --- The switches (BAL-029): what a controlled fight changes of the boss, and what the game cannot give. ---

// The level a boss's Pokémon gains toward its ace, or loses. The ace is the last of its highest (it comes out last).
s32 MonotypeSim_GetLevelSpread(const struct Trainer *trainer, const u32 *monIndices, u32 count, u32 slot)
{
    s32 spread = MonotypeSim_GetLevers()->bossSpread, level = trainer->party[monIndices[slot]].lvl, lowest;
    u32 ace = 0;

    if (spread == 0)
        return 0;
    for (u32 i = 1; i < count; i++)
    {
        if (trainer->party[monIndices[i]].lvl >= trainer->party[monIndices[ace]].lvl)
            ace = i;
    }
    if (slot == ace)
        return 0;
    lowest = 2 - GetMonotypeBossLevelShift(trainer); // (which is added to it)
    return min(max(level + spread, lowest), trainer->party[monIndices[ace]].lvl) - level;
}

// Of a finished team: without its lowest Pokémon (of two alike the later one), and without held items. Never without the
// ace, and two are left for a double battle: FALSE if the team is too small for what the switches ask.
bool32 MonotypeSim_ChangeFoes(struct Pokemon *party)
{
    const struct MonotypeSimLevers *levers = MonotypeSim_GetLevers();
    u32 count = 0, least = HasAnyBattleFlags(BATTLE_TYPE_DOUBLE) && !HasAnyBattleFlags(BATTLE_TYPE_TWO_OPPONENTS) ? 2 : 1;
    u16 item = ITEM_NONE;

    while (count < PARTY_SIZE && GetMonData(&party[count], MON_DATA_SPECIES) != SPECIES_NONE)
        count++;
    if ((levers->bossSpread != 0 && count < 2) || (levers->bossFewer != 0 && count < least + levers->bossFewer))
        return FALSE;
    for (u32 n = 0; n < levers->bossFewer; n++)
    {
        u32 ace = 0, lowest = PARTY_SIZE;

        for (u32 i = 1; i < count; i++)
        {
            if (GetMonData(&party[i], MON_DATA_LEVEL) >= GetMonData(&party[ace], MON_DATA_LEVEL))
                ace = i;
        }
        for (u32 i = 0; i < count; i++)
        {
            if (i != ace && (lowest == PARTY_SIZE || GetMonData(&party[i], MON_DATA_LEVEL) <= GetMonData(&party[lowest], MON_DATA_LEVEL)))
                lowest = i;
        }
        for (count--; lowest < count; lowest++)
            party[lowest] = party[lowest + 1];
        ZeroMonData(&party[count]);
    }
    for (u32 i = 0; i < count && levers->bossNoItems; i++)
        SetMonData(&party[i], MON_DATA_HELD_ITEM, &item);
    return TRUE;
}

// How the boss plays. Only what a boss of this game has today or can see for itself: nothing here reads the player's
// moves, items or party before they were shown (AI_FLAG_OMNISCIENT and the like do).
u64 MonotypeSim_ChangeAiFlags(u64 flags)
{
    static const struct { u64 keeps, adds; } sBossAis[MONOTYPE_SIM_AIS] =
    {
        [MONOTYPE_SIM_AI_AS_IS] = {~(u64)0, 0},
        // as most trainers on the routes: no move that does nothing, else any of its moves. Who comes out last stays.
        [MONOTYPE_SIM_AI_PLAIN] = {AI_FLAG_ACE_POKEMON | AI_FLAG_DOUBLE_ACE_POKEMON, AI_FLAG_CHECK_BAD_MOVE},
        // as Wallace: the best move, and it switches out of a bad matchup; and it notices when you switch into an
        // immunity, and reckons with the ability your Pokémon's species most likely has.
        [MONOTYPE_SIM_AI_SHARP] = {~(u64)0, AI_FLAG_BASIC_TRAINER | AI_FLAG_SMART_SWITCHING | AI_FLAG_PP_STALL_PREVENTION | AI_FLAG_WEIGH_ABILITY_PREDICTION},
    };
    u32 ai = min(MonotypeSim_GetLevers()->bossAi, MONOTYPE_SIM_AIS - 1);

    return (flags & sBossAis[ai].keeps) | sBossAis[ai].adds;
}

// Is there a game with this many Badges more or fewer, and does the boss list the pair asked for?
bool32 MonotypeSim_GameHasLevers(const struct MonotypeSim *sim, const struct Trainer *trainer)
{
    s32 catches = sim->badges + sim->levers.catchBadges, tms = sim->badges + sim->levers.tmBadges;

    return catches >= 0 && catches <= NUM_BADGES && tms >= 0 && tms <= NUM_BADGES
        && HasMonotypeBossPair(trainer, sim->levers.bossPair);
}

// The trainers' parties, as the game builds them against this type. FALSE: too small for what the switches ask.
static bool32 BuildFoes(const struct MonotypeSim *sim, const struct Trainer *trainer)
{
    bool32 changed = TRUE;

    gBattleTypeFlags = BATTLE_TYPE_TRAINER;
    if (GetTrainerBattleType(sim->trainerId) == TRAINER_BATTLE_TYPE_DOUBLES)
        gBattleTypeFlags |= BATTLE_TYPE_DOUBLE;
    TRAINER_BATTLE_PARAM.opponentA = sim->trainerId;
    TRAINER_BATTLE_PARAM.opponentB = 0xFFFF;
    if (sim->trainerId == TRAINER_MAXIE_MOSSDEEP) // the tag battle beside Steven
    {
        TRAINER_BATTLE_PARAM.opponentB = TRAINER_TABITHA_MOSSDEEP;
        gBattleTypeFlags |= BATTLE_TYPE_DOUBLE | BATTLE_TYPE_TWO_OPPONENTS | BATTLE_TYPE_MULTI | BATTLE_TYPE_INGAME_PARTNER;
        CreateNPCTrainerPartyFromTrainer(gParties[B_TRAINER_OPPONENT_B], GetTrainerStructFromId(TRAINER_TABITHA_MOSSDEEP));
        changed = MonotypeSim_ChangeFoes(gParties[B_TRAINER_OPPONENT_B]);
        for (u32 i = 0; i < PARTY_SIZE / 2; i++)
            gSelectedOrderFromParty[i] = i + 1;
        FillPartnerParty(gPartnerTrainerId);
    }
    CreateNPCTrainerPartyFromTrainer(gParties[B_TRAINER_OPPONENT_A], trainer);
    changed &= MonotypeSim_ChangeFoes(gParties[B_TRAINER_OPPONENT_A]);
    CalculateEnemyPartyCount();
    return changed;
}

// The level of a controlled fight's team: the strongest foe's (it differs by type), and `delta`. The team is built
// twice, now to be read and later, with the same dice, to be fought.
static s32 GetControlledLevel(struct MonotypeSim *sim, const struct Trainer *trainer, bool32 *possible)
{
    gPartnerTrainerId = TRAINER_PARTNER(PARTNER_STEVEN);
    SeedRng(sim->battleSeed);
    SeedRng2(sim->battleSeed);
    *possible = BuildFoes(sim, trainer) && MonotypeSim_GameHasLevers(sim, trainer);
    sim->aceLevel = GetAceLevel();
    return sim->aceLevel + sim->delta;
}

// Did the team come out at that level? Not if one of its Pokémon had to stay above it (a starter) or below (Lv100).
static bool32 IsMedianLevel(s32 level)
{
    s32 levels[PARTY_SIZE];
    u32 count = 0;

    for (u32 i = 0; i < PARTY_SIZE; i++)
    {
        struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][i];

        if (GetMonData(mon, MON_DATA_SPECIES) != SPECIES_NONE && GetMonData(mon, MON_DATA_HP) != 0)
            levels[count++] = GetMonData(mon, MON_DATA_LEVEL);
    }
    return MonotypeSim_TwiceMedian(levels, count) == 2 * level;
}

// A controlled fight starts without the field's transition: it shows nothing, and the frames it takes hang on what
// stands on the map, so the same fight would not have the same dice again.
static void CB2_StartControlledBattle(void)
{
    CleanupOverworldWindowsAndTilemaps();
    SetMainCallback2(CB2_InitBattle);
}

// Called each frame the player could move. Starts the requested battle; TRUE if it did.
bool32 MonotypeSim_TryStart(void)
{
    struct MonotypeSim *sim = &gMonotypeSim;
    const struct Trainer *trainer = GetTrainerStructFromId(sim->trainerId);
    s32 level = 1;
    bool32 possible = TRUE;

    if (sim->state != MONOTYPE_SIM_REQUEST)
        return FALSE;
    sim->state = MONOTYPE_SIM_RUNNING; // before the foes are built: the rival and Wally then have a team by the seed, not this save's
    VarSet(VAR_MONOTYPE, sim->type); // tailored boss teams follow it
    for (u32 i = 0; i < NUM_BADGES; i++)
    {
        if (i < sim->badges)
            FlagSet(FLAG_BADGE01_GET + i);
        else
            FlagClear(FLAG_BADGE01_GET + i);
    }
    for (u32 i = 0; i < trainer->partySize; i++)
        level = max(level, trainer->party[i].lvl);
    if (GetMonotypeGeneratedBossLevel(trainer) != 0)
        level = GetMonotypeGeneratedBossLevel(trainer); // the rival and Wally
    for (u32 i = 0; i < ARRAY_COUNT(sLeagueLevels); i++)
    {
        if (sLeagueLevels[i][0] == sim->trainerId)
            level = sLeagueLevels[i][1];
    }
    if (sim->level != 0)
        level = sim->level; // from played games
    level = min(max(level + sim->levelOffset, 2), MAX_LEVEL);
    if (sim->controlled)
        level = GetControlledLevel(sim, trainer, &possible);
    MonotypeSim_BuildTeam(sim, level, trainer->trainerClass);
    if (sim->badges >= GetMonotypeTrialBadges(1) && !CheckBagHasItem(ITEM_MEGA_RING, 1))
        AddBagItem(ITEM_MEGA_RING, 1); // the second trial gives it with the Mega Stone
    CalculatePlayerPartyCount();
    memset(sim->party, 0, sizeof(sim->party));
    for (u32 i = 0; i < gPartiesCount[B_TRAINER_PLAYER]; i++)
    {
        sim->party[i].species = GetMonData(&gParties[B_TRAINER_PLAYER][i], MON_DATA_SPECIES);
        sim->party[i].level = GetMonData(&gParties[B_TRAINER_PLAYER][i], MON_DATA_LEVEL);
        sim->party[i].hp = (GetMonData(&gParties[B_TRAINER_PLAYER][i], MON_DATA_HP) * 100 + GetMonData(&gParties[B_TRAINER_PLAYER][i], MON_DATA_MAX_HP) - 1)
                         / GetMonData(&gParties[B_TRAINER_PLAYER][i], MON_DATA_MAX_HP);
        sim->party[i].item = GetMonData(&gParties[B_TRAINER_PLAYER][i], MON_DATA_HELD_ITEM);
        for (u32 j = 0; j < MAX_MON_MOVES; j++)
            sim->party[i].moves[j] = GetMonData(&gParties[B_TRAINER_PLAYER][i], MON_DATA_MOVE1 + j);
    }
    MonotypeCountAdvice(gParties[B_TRAINER_PLAYER], GetSimAdvice(sim, trainer->trainerClass), &sim->advisedMons, &sim->advisedTms);
    if (sim->controlled && (!possible || !IsMedianLevel(level)))
    {
        sim->outcome = MONOTYPE_SIM_NO_SUCH_STEP;
        sim->state = MONOTYPE_SIM_DONE;
        return FALSE;
    }

    // The bag a player brings to a boss: what the Marts sell by then, and more of it the better they play
    // (2, 3 or 4 uses: the AI's item list holds 4). A team shaped like a real one brings what its player used.
    for (u32 i = 0; i < ARRAY_COUNT(gMonotypeSimBag); i++)
    {
        if (sim->team != MONOTYPE_SIM_TEAM_SAMPLED)
            gMonotypeSimBag[i] = sim->bag[i];
        else if (i >= 2 + min(sim->skill, MONOTYPE_SIM_SKILL_STRONG))
            gMonotypeSimBag[i] = ITEM_NONE;
        else
            gMonotypeSimBag[i] = sim->badges < 2 ? ITEM_POTION : sim->badges < 5 ? ITEM_SUPER_POTION : sim->badges < 8 ? ITEM_HYPER_POTION : ITEM_FULL_RESTORE;
    }

    gSaveBlock2Ptr->optionsTextSpeed = OPTIONS_TEXT_SPEED_INSTANT; // nobody is watching: fewer frames per battle
    gSaveBlock2Ptr->optionsBattleSceneOff = TRUE;
    FlagSet(B_FLAG_AI_VS_AI_BATTLE);
    gPartnerTrainerId = TRAINER_PARTNER(PARTNER_STEVEN); // AI-vs-AI shows the player's side as a trainer: it needs a name, class and picture
    SeedRng(sim->battleSeed);
    SeedRng2(sim->battleSeed);
    BuildFoes(sim, trainer);
    gBattleEnvironment = BattleSetup_GetEnvironmentId();
    BattleSetup_StartTrainerBattle_Debug();
    gMain.savedCallback = CB2_EndSimBattle;
    if (sim->controlled)
    {
        gSaveBlock2Ptr->optionsFastBattles = TRUE;
        RtcInitLocalTimeOffset(12, 0); // always noon: Moonlight and Morning Sun heal by the clock
        SetMainCallback2(CB2_StartControlledBattle);
    }
    return TRUE;
}
