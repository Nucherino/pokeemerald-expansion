#ifndef GUARD_MONOTYPE_H
#define GUARD_MONOTYPE_H

#include "constants/trainer_slide.h"

// The start menu's window: its width in tiles, and the BG palette of its own (monotype/start_menu.c).
#define MONOTYPE_START_MENU_WIDTH   8
#define MONOTYPE_START_MENU_PALETTE 13

enum MonotypeMenuIcon
{
    MONOTYPE_ICON_POKEDEX,
    MONOTYPE_ICON_POKEMON,
    MONOTYPE_ICON_BAG,
    MONOTYPE_ICON_POKENAV,
    MONOTYPE_ICON_QUESTS,
    MONOTYPE_ICON_CARD,
    MONOTYPE_ICON_SAVE,
    MONOTYPE_ICON_OPTION,
    MONOTYPE_ICON_EXIT,
    MONOTYPE_ICON_COUNT,
};

// The rim in the team type's colour round the player's own Pokémon in battle (monotype/rim.c). FALSE: none.
#define MONOTYPE_TEAM_RIM TRUE

// What happens to a party Pokémon when it evolves.
enum MonotypeEvoResult
{
    MONOTYPE_EVO_STAYS,      // still your type, no type picked yet, or the PC is full
    MONOTYPE_EVO_TO_PC,      // evolves out of your type and goes to the PC
    MONOTYPE_EVO_STAYS_LAST, // evolves out of your type, but it's your last Pokémon able to battle
};

extern const u16 gMonotypeStarters[NUMBER_OF_MON_TYPES][3];
#define MONOTYPE_EARLY_PICKS   4 // two for most types; empty places are SPECIES_NONE
extern const u16 gMonotypeEarlyWildMons[NUMBER_OF_MON_TYPES][MONOTYPE_EARLY_PICKS];
extern const u16 gMonotypeEggMons[NUMBER_OF_MON_TYPES];
extern const u16 gMonotypeLegendaries[NUMBER_OF_MON_TYPES];

#define MONOTYPE_SEGMENT_PICKS 6
#define MONOTYPE_BACK_PICKS    3 // picks from earlier stretches at each place; on the water DexNav has five rows
#define MONOTYPE_BACK_PICKS_WATER 1
#define MONOTYPE_PLACE_RARES   3
#define MONOTYPE_RARE_PICKS    5
#define MONOTYPE_MAX_MAP_PICKS (MONOTYPE_SEGMENT_PICKS + 2 + MONOTYPE_RARE_PICKS) // BuildPool holds all the rares in it too
#define MONOTYPE_POOL_SIZE     (MONOTYPE_EARLY_PICKS + NUM_BADGES * MONOTYPE_SEGMENT_PICKS + 3 + MONOTYPE_RARE_PICKS + 2) // early, picks, starters, rares, late finals

struct MonotypeWildPick
{
    u16 species;
    bool16 waterOnly; // only when surfing or fishing
};

extern const struct MonotypeWildPick gMonotypeSegmentMons[NUMBER_OF_MON_TYPES][NUM_BADGES][MONOTYPE_SEGMENT_PICKS];
extern const u16 gMonotypeRareMons[NUMBER_OF_MON_TYPES][MONOTYPE_RARE_PICKS];

extern const u8 gText_MonotypeWrongType[];
extern const u8 gText_MonotypeEvoWarning[];
extern const u8 gText_MonotypeEvoSentToPC[];
extern const u8 gText_MonotypeEvoLastMon[];
extern const u8 gText_MonotypeStoneWarning[];

bool32 IsSpeciesAllowedInParty(enum Species species);
bool32 IsBoxMonAllowedInParty(struct BoxPokemon *boxMon);
bool32 IsMonotypeSpecies(enum Species species);
enum Species GetMonotypeDexSpecies(enum NationalDexOrder dexNum);
bool32 IsPartyFormChangeBlocked(struct BoxPokemon *boxMon, enum Species targetSpecies);
bool32 IsHeldItemBlockedByMonotype(struct Pokemon *mon, enum Item item);
enum MonotypeEvoResult GetMonotypeEvolutionResult(u32 partyId, enum Species postEvoSpecies);
void SendPartyMonToPC(u32 partyId);
enum Species GetMonotypeStarter(u32 starterId);
enum Species GetMonotypeFirstBattleMon(void);
enum Species GetMonotypeWallyMon(void);
s32 GetMonotypeMapSegment(u32 mapGroup, u32 mapNum);
u32 GetMonotypeWildMinLevel(enum Species species);
u32 GetMonotypeWildLevel(enum Species species, u32 level);
void CreateMonotypeWildMon(enum Species species, u32 level);
enum Species CreateMonotypePoolMon(enum Species species, u32 level);
enum Species GetMonotypeWildForm(enum Species species);
u32 GetMonotypePool(u32 type, u32 badges, u16 *dst);
u32 GetMonotypeTypeDex(u32 type, u32 *caught);
bool32 IsMonotypeExchangeMon(struct BoxPokemon *boxMon);
u16 StartMonotypeExchange(void);
u16 GetMonotypeExchangesLeft(void);
void BuildMonotypeExchangeList(void);
void SetMonotypeExchangeWanted(void);
enum Species GetMonotypeExchangeSpecies(u32 type, u32 n);
u32 GetMonotypeExchangeBadges(u32 type, u32 n);
u16 RememberMonotypeExchangeMon(void);
bool8 IsMonotypeExchangeMonSpecial(void);
u16 DoMonotypeExchange(void);
bool32 IsMonotypeGiftWaiting(void);
bool8 IsMonotypeGiftHere(void);
u16 DoMonotypeGift(void);
bool32 IsMonotypeGiftLine(u32 type, u32 n);
void BuildMonotypeGiftList(void);
bool32 TryCreateMonotypeWildMon(u32 area, u32 level);
bool32 MonotypeDexNavOpensHere(void);
u32 GetMonotypeMapPicks(bool32 water, u16 *dst);
bool32 IsMonotypeMapPick(enum Species species, bool32 water);
struct WildEncounterTypes;
bool32 IsMonotypePickOfMap(u32 mapGroup, u32 mapNum, const struct WildEncounterTypes *table, enum Species species);
struct Trainer;
bool32 MonotypeHyperTrain(void);
void BufferMonotypeHyperTrainLine(struct Pokemon *mon, u32 stat, u8 *dst);
bool32 BuildMonotypeHyperTrainList(void);
u32 CountMonotypeGymRematches(void);
bool32 IsMonotypeGymRematchWon(u32 gym);
enum Species GetMonotypeSpotLegendary(u32 type, u32 spot);
bool32 IsMonotypeSpotCleared(u32 spot);
u32 CountMonotypeSpots(void);
bool8 CheckMonotypeLeagueGate(void);
u16 MonotypeTypeColor(u32 type);
u16 MonotypeDexShade(u16 color, u32 toWhite, u32 toBlack); // toWhite and toBlack are out of 32
// monotype/start_menu.c
void LoadMonotypeStartMenuPalette(void);
void DrawMonotypeStartMenuIcon(u32 windowId, enum MonotypeMenuIcon icon, u32 x, u32 y);
// monotype/trainer_card.c
void ClearMonotypeBadgeSlots(u16 *frontTilemap, const u8 *badges);
void DrawMonotypeBadgeSlots(u32 windowId, const u8 *badges);
void PrintMonotypeAuraTitle(u32 windowId, const u8 *colors);
// monotype/rim.c
u16 GetMonotypeRimColor(enum BattlerId battler); // RGB_BLACK: this battler has no rim
u16 GetMonotypeRimColorOfType(u32 type); // RGB_BLACK: no such type
bool32 MonotypeAddRim(enum BattlerId battler, void *pic); // call once on a freshly loaded back picture and palette
// monotype/aura.c: what the Badges add to the rim
enum MonotypeAuraStage
{
    MONOTYPE_AURA_ROOKIE, // Badges 0-2: the rim alone
    MONOTYPE_AURA_EXPERT, // 3-5: it flashes at the send-out, then glows
    MONOTYPE_AURA_MASTER, // 6-8: the type's own effect behind the Pokémon as well
};
enum MonotypeAuraEffect
{
    MONOTYPE_AURA_BITS,   // small pictures round the upper outline: leaves, drops, stones...
    MONOTYPE_AURA_FLAMES, // the other four follow the outline
    MONOTYPE_AURA_VEIL,
    MONOTYPE_AURA_SPARKS,
    MONOTYPE_AURA_SMOKE,
};
#define MONOTYPE_AURA_TAG 0xE725 // of its palette and the left Pokémon's tiles; the right one's tiles have the next one
enum MonotypeAuraStage GetMonotypeAuraStage(void);
enum MonotypeAuraEffect GetMonotypeAuraEffect(u32 type);
u8 *BufferMonotypeAuraTitle(u8 *dest, u32 type, enum MonotypeAuraStage stage); // "Fire Master"
void MonotypeAuraStart(enum BattlerId battler, u32 rimIndex, u16 color, const void *pic); // color RGB_BLACK: this battler has none
void MonotypeAuraUpdate(void);
void MonotypeAuraLetGo(void); // gives its sprites, tiles and palette back; it returns when the field is quiet
void MonotypeAuraEnd(void);
#if TESTING
extern u64 gMonotypeAuraPictures; // a bit for each small picture drawn
#endif
// monotype/mega_anim.c
u32 GetMonotypeMessageWindow(u32 stringId); // for the message in gDisplayedStringBattle: the box, and whether it stands there at once
// monotype/tm_facts.c
bool32 CanMonotypeLearnTm(struct Pokemon *mon, enum Move move);
u32 DrawMonotypeTypeBox(u32 windowId, u32 type, u32 x, u32 y, u32 palette, u32 fill, u32 white);
bool32 ShowMonotypeTmLearners(u8 *spriteIds, enum Move move);
void HideMonotypeTmLearners(u8 *spriteIds);
bool8 CheckMonotypeAllRematches(void);
bool32 IsMonotypeGymRematch(const struct Trainer *trainer);
void GiveMonotypeRematchMoves(struct Pokemon *party, const struct Trainer *trainer, u32 count);
bool32 GetMonotypeBossParty(const struct Trainer *trainer, u32 *monIndices, u32 monsCount);
s32 GetMonotypeBossLevelShift(const struct Trainer *trainer);
s32 GetMonotypeGym(u32 trainerId);
u32 GetMonotypeGymTrainerId(u32 gym);
// The road (sRoad, monotype/data/places.h): a Gym a Badge, in the order of gBadgeFlags. What comes after a Leader asks
// for as many Badges as it takes to have theirs on the straight road, not for that very Badge: they can be won out of order.
struct MonotypeRoadGym
{
    u8 leader;  // enum MonotypeMemory
    u8 stretch; // the wild stretch the player is in on the way to this Gym (sPlaces)
};
#if TESTING
extern const struct MonotypeRoadGym *gMonotypeTestRoad; // a made-up road instead of the game's; NULL: none
extern u32 gMonotypeTestRoadGyms;
#endif
u32 GetMonotypeRoadGyms(void);
u32 GetMonotypeRoadLeader(u32 gym);
u32 GetMonotypeRoadPlace(u32 leader);
u32 GetMonotypeBadgesWith(u32 leader);
u32 GetMonotypeGymAceLevel(u32 gym, const struct Trainer *trainer, enum Species *species);
// monotype/loss.c: what happens after a lost fight
enum MonotypeLossAnswer // the mentor's answer to the Pokémon that felled yours; also in data/scripts/monotype_mentor.inc
{
    MONOTYPE_ANSWER_PARTY,    // someone in the party knows a super effective move
    MONOTYPE_ANSWER_PC,       // someone in the PC does
    MONOTYPE_ANSWER_TM_GIVE,  // nobody: his TM for the Gym, not yet given
    MONOTYPE_ANSWER_TM_TEACH, // his TM, given, that someone could still learn
    MONOTYPE_ANSWER_TRAIN,    // nothing but levels
    MONOTYPE_ANSWER_TM_BAG,   // after a rival fight: a TM in the Bag
    MONOTYPE_ANSWER_TRADE,    // after a rival fight: the exchange aide
};
void MonotypeResetKnockouts(void);
void MonotypeCountFaint(enum BattlerId battler);
u32 GetMonotypeKnockouts(u32 partyIndex);
void MonotypeEndTrainerBattle(bool32 lost);
bool32 IsMonotypeBossClass(u32 trainerClass);
bool32 IsMonotypeBossBattle(void);
u32 GetMonotypeBeatenBy(u32 leader);
bool32 IsMonotypeLossTalkWaiting(void);
void MonotypeShowLossMentor(bool32 atHome);
enum MonotypeLossAnswer BufferMonotypeLossAnswerFor(u32 memory, enum Species foe, enum Ability ability);
// monotype/revenge.c: "the one that beat you"
enum MonotypeMemory // whose lost fight is remembered. A number here belongs to the person, never to a place on the road:
{                   // saves and scripts (VAR_0x8004 in data/scripts/monotype_mentor.inc) hold it, so none ever changes
    MONOTYPE_MEMORY_ROXANNE,
    MONOTYPE_MEMORY_BRAWLY,
    MONOTYPE_MEMORY_WATTSON,
    MONOTYPE_MEMORY_FLANNERY,
    MONOTYPE_MEMORY_NORMAN,
    MONOTYPE_MEMORY_WINONA,
    MONOTYPE_MEMORY_TATE_AND_LIZA,
    MONOTYPE_MEMORY_JUAN,
    MONOTYPE_MEMORY_RIVAL, // from here to WALLACE they share one var
    MONOTYPE_MEMORY_MAXIE,
    MONOTYPE_MEMORY_ARCHIE,
    MONOTYPE_MEMORY_SIDNEY,
    MONOTYPE_MEMORY_PHOEBE,
    MONOTYPE_MEMORY_GLACIA,
    MONOTYPE_MEMORY_DRAKE,
    MONOTYPE_MEMORY_WALLACE,
    MONOTYPE_MEMORIES, // (a word for your revenge each: sRevengeLines, lines.c)
    // The Leaders of the six later Gyms have their places in the save from here on. One who joins the road gets a name
    // before MONOTYPE_MEMORIES, in the order they join.
    MONOTYPE_MEMORY_LATER_GYMS = MONOTYPE_MEMORY_WALLACE + 1,
    MONOTYPE_MEMORY_PLACES = MONOTYPE_MEMORY_LATER_GYMS + 6,
};
s32 GetMonotypeMemory(u32 trainerId);
enum Species GetMonotypeRemembered(u32 memory);
void SetMonotypeRemembered(u32 memory, enum Species species);
bool32 GetMonotypeGymTip(u32 leader, bool32 heard);
void SetMonotypeGymTip(u32 leader, bool32 heard);
void MonotypeResetRevenge(void);
bool32 TakeMonotypeBeatYouLine(enum BattlerId battler);
bool32 TakeMonotypeRevenge(enum BattlerId battler);
bool32 TryMonotypeBeatYouLine(void);
void BS_SetMonotypeRevengeLine(void);
// monotype/mentor.c
const u8 *GetMonotypeGymLeaderName(u32 gym);
u32 GetMonotypeMentorGfx(u32 type);
u32 GetMonotypeGymTmChoice(u32 type, u32 gym, u32 i);
// monotype/feel.c: the hit, the critical hit, the last stand, the Mega Evolution's thud
#define MONOTYPE_CRIT_BURST_TAG 0xE727 // of the critical hit's burst, its tiles and its palette
struct MonotypeFeel // what this battle has done; also for the tests
{
    u8 jolts;
    u16 joltColor;
    u16 lastStandSong; // 0 until the boss is down to one
    u8 megaBeats;
    u8 crits;      // moves that showed the sign of a critical hit
    u8 critBursts; // bursts drawn for it: one on each Pokemon hit critically
    bool8 critShown; // this move has had its sign
};
extern struct MonotypeFeel gMonotypeFeel;
#if TESTING
extern bool8 gMonotypeNoCritSign; // to count a turn's frames without the sign
extern u32 gMonotypeCritFrame;    // the frame of the last blink with a critical hit of the player's
#endif
void MonotypeFeelReset(void);
void MonotypeSuperHit(enum BattlerId attacker, enum Move move, u32 hit);
void MonotypeCritHit(enum BattlerId attacker, u32 hit);
void MonotypeTryLastStand(void);
void MonotypeMegaBeat(enum BattlerId battler, s8 pan);
// monotype/teams.c
u32 MonotypeBuildTeam(struct Pokemon *party, u32 type, u32 badges, u32 level, u32 partySize, u32 style, bool32 items, u32 seed);
struct MonotypeGymAdvice;
u32 MonotypeBuildPlayerTeam(struct Pokemon *party, u32 type, u32 badges, u32 level, u32 partySize, u32 style, bool32 items, u32 seed, bool32 carry, u32 sure,
                            const struct MonotypeGymAdvice *advice);
struct MonotypeSim;
u32 CountMonotypeBossPairs(u32 row, const struct Trainer *trainer);
void PickMonotypeBossParty(u32 row, const struct Trainer *trainer, bool32 rematch, u32 type, u32 *monIndices, u32 monsCount);
bool32 HasMonotypeBossPair(const struct Trainer *trainer, u32 bossPair);
u64 MonotypeApplyBossAi(u64 flags, u32 ai); // ai: MONOTYPE_SIM_AI_*
u64 GetMonotypeBossAiFlags(u32 trainerId, u64 flags);
u32 MonotypeDropLowestMon(struct Pokemon *party, u32 count);
void MonotypeCountAdvice(struct Pokemon *party, const struct MonotypeGymAdvice *advice, u8 *mons, u8 *tms);
u32 MonotypeBuildShapedTeam(struct Pokemon *party, const struct MonotypeSim *sim, u32 level, const struct MonotypeGymAdvice *advice);
u32 MonotypeBuildGeneratedBoss(struct Pokemon *party, const struct Trainer *trainer);
u32 GetMonotypeGeneratedBossLevel(const struct Trainer *trainer);
u32 GetMonotypeRivalType(u32 type);
extern u8 gMonotypeIntroChoice;
// monotype/mentor.c
bool32 GetMonotypeTrade(u32 trade, u16 *give, u16 *want);
u32 GetMonotypeFinishedTypes(void);
u32 GetMonotypeMentorGift(u32 type, u32 scene);
u32 GetMonotypeGymTm(u32 type, u32 gym);
struct MonotypeGymAdvice // what to catch and teach before a Gym (dev_scripts/monotype_gym_advice.py)
{
    u16 species; // SPECIES_NONE ends a list of two
    u16 tm;
    u16 map;     // where the grass has it, 0 for a starter
    bool8 water; // it is fished or met on the water there
};
#define MONOTYPE_ADVICE_PICKS 3
const struct MonotypeGymAdvice *GetMonotypeGymAdvice(u32 type, u32 gym); // MONOTYPE_ADVICE_PICKS of them
const u8 *GetMonotypeMentorSceneText(u32 type, u32 scene);
s32 GetMonotypeRivalFight(u32 trainerId);
const u8 *GetMonotypeBossLine(u32 trainerId, u32 type);
// monotype/lines.c
u32 GetMonotypeVsColor(u32 trainerId);
const u8 *GetMonotypeSlideLine(u32 trainerId, enum TrainerSlideType slideId, u32 type);
void BufferMonotypeSlideTypes(void);
bool32 IsMonotypeBossQuiet(void);
const u8 *GetMonotypeRevengeLine(u32 memory);
void BufferMonotypeCapitals(u8 *dest, const u8 *name);
bool8 SetUpMonotypeMentor(void);
bool8 BufferMonotypeMentorOwedGift(void);
// monotype/power_ups.c: the late gifts' Mega Stones
#define MONOTYPE_POWER_UP_COLUMNS 3 // a stone a column, by Badge count (data/power_ups.h)
u32 GetMonotypePowerUpStone(u32 type, u32 column);
enum Species GetMonotypePowerUpSpecies(u32 type, u32 column);
u32 GetMonotypePowerUpBadges(u32 column);
u32 GetMonotypeMentorPowerUps(u32 badges); // a bit per column the mentor gives by that count
bool32 IsMonotypePowerUpOwed(void);
bool8 BufferMonotypePowerUp(void);
void SetMonotypePowerUpGiven(void);
// monotype/trials.c
#define MONOTYPE_TRIALS 3
bool8 SetUpMonotypeTrial(void);
void SetMonotypeTrialBattle(void);
bool32 GetMonotypeOpenTrial(u32 *map, u32 *species);
bool8 BufferMonotypeTrialCall(void);
u32 GetMonotypeTrialInfo(u32 type, u32 stage, u32 field);
void BufferMonotypeStevenTm(void);
void BufferMonotypeMentorScene(void);
u32 GetMonotypeTrialBadges(u32 stage);
u32 GetMonotypePartyAverageLevel(void);
void GiveMonotypeGuardianAttack(struct Pokemon *mon);
void CreateMonotypeGuardian(struct Pokemon *mon, u32 species, u32 level);
// monotype/practice.c: the mentor's practice fight after the second trial
extern bool8 gMonotypePracticeBattle;
bool8 IsMonotypeMegaPracticeDue(void);
void BufferMonotypeMegaPractice(void);
void BufferMonotypeMegaLine(void);
void ShowMonotypePracticeMentor(void);
void BorrowMonotypePracticeParty(void);
void ReturnMonotypePracticeParty(void);
void StartMonotypeMegaPractice(void);
bool32 IsMonotypePracticeBattle(void);
bool32 MonotypePracticeFoeHoldsOn(enum BattlerId battler);
bool32 MonotypePracticeNeedsReminder(void);
void MonotypeEndPracticeBattle(void);
bool8 DidMonotypePracticeMega(void);
bool8 SetUpMonotypeDen(void);
void SetMonotypeDenBattle(void);
u32 GetMonotypeDenState(void);
u32 GetMonotypeDenInfo(u32 badges, u32 day, u32 field);
bool8 CheckMonotypeTypeDex(void);
u32 GetMonotypeQuestCount(void);
u32 BufferMonotypeQuestEntry(u32 quest);
const u8 *BufferMonotypeMoveNumbers(u8 *dest, enum Move move);
enum Type MonotypeShownMoveType(struct Pokemon *mon, enum Move move);
extern const u8 EventScript_MonotypeQuestLog[];
extern const u8 EventScript_MonotypeQuestAdded[];
extern const u8 EventScript_MonotypeSay[];
const u8 *GetMonotypeMentorName(u32 type);
const u8 *GetMonotypeMentorMegaLine(u32 type, bool32 after);
extern const u8 gMonotypeGymTypes[]; // one a Badge; sized in mentor.c, where a missing row stops the build
bool32 BufferMonotypeStoryLine(u32 id);
bool8 CheckMonotypeTypeQuest(void);
bool8 BufferMonotypeDexReward(void);
u32 GetMonotypeQuestFlag(u32 quest, u32 which);

#endif // GUARD_MONOTYPE_H
