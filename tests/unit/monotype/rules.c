// Monotype tests, the type rule: starters, wild picks and their lines, what joins the party, field moves.
#include "monotype_test.h"
#include "menu.h"

// The first Pokémon in the evolution line that lacks the type, or SPECIES_NONE.
static enum Species FindSpeciesWithoutType(enum Species species, enum Type type)
{
    const struct Evolution *evolutions = GetSpeciesEvolutions(species);

    if (!HasType(species, type))
        return species;
    for (u32 i = 0; evolutions != NULL && evolutions[i].method != EVOLUTIONS_END; i++)
    {
        if (evolutions[i].method == EVO_NONE || IsRegionLocked(&evolutions[i])) // EVO_NONE: placeholders like totem forms
            continue;
        enum Species found = FindSpeciesWithoutType(evolutions[i].targetSpecies, type);
        if (found != SPECIES_NONE)
            return found;
    }
    return SPECIES_NONE;
}

// against: a type its damaging move must not be useless against (TYPE_NONE: any)
static bool32 KnowsDamagingMoveAgainst(enum Species species, u32 level, enum Type against)
{
    struct Pokemon mon;

    CreateMon(&mon, species, level, 0, OTID_STRUCT_PLAYER_ID);
    GiveMonInitialMoveset(&mon);
    for (u32 i = 0; i < MAX_MON_MOVES; i++)
    {
        enum Move move = GetMonData(&mon, MON_DATA_MOVE1 + i);
        if (move != MOVE_NONE && GetMoveCategory(move) != DAMAGE_CATEGORY_STATUS
         && (against == TYPE_NONE || GetTypeModifier(GetMoveType(move), against) != UQ_4_12(0.0)))
            return TRUE;
    }
    return FALSE;
}

static bool32 KnowsDamagingMove(enum Species species, u32 level)
{
    return KnowsDamagingMoveAgainst(species, level, TYPE_NONE);
}

// Starters and early mons must never evolve out of the party.
TEST("Every monotype starter and early wild mon line keeps its type, and every legendary has it")
{
    for (enum Type type = TYPE_NONE + 1; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (!IsValidMonotype(type))
            continue;
        for (u32 i = 0; i < 3; i++)
            EXPECT_EQ(FindSpeciesWithoutType(gMonotypeStarters[type][i], type), SPECIES_NONE);
        EXPECT_NE(gMonotypeEarlyWildMons[type][1], SPECIES_NONE); // two at least: the in-game trades ask for them
        for (u32 i = 0; i < MONOTYPE_EARLY_PICKS; i++)
        {
            if (gMonotypeEarlyWildMons[type][i] != SPECIES_NONE)
                EXPECT_EQ(FindSpeciesWithoutType(gMonotypeEarlyWildMons[type][i], type), SPECIES_NONE);
        }
        EXPECT(HasType(gMonotypeLegendaries[type], type));
    }
}

// Route 102's trainers can't be walked round: Allen's Normal types and Calvin's Dark Poochyena.
TEST("Monotype starters can hurt Normal and Dark types at Lv5")
{
    for (enum Type type = TYPE_NONE + 1; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (!IsValidMonotype(type))
            continue;
        for (u32 i = 0; i < 3; i++)
        {
            if (!KnowsDamagingMoveAgainst(gMonotypeStarters[type][i], 5, TYPE_NORMAL)
             || !KnowsDamagingMoveAgainst(gMonotypeStarters[type][i], 5, TYPE_DARK))
                EXPECT_EQ(gMonotypeStarters[type][i], SPECIES_NONE); // prints the species
        }
    }
}

TEST("Monotype starters know a damaging move at Lv5, and early wild mons at Lv2")
{
    for (enum Type type = TYPE_NONE + 1; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (!IsValidMonotype(type))
            continue;
        for (u32 i = 0; i < 3; i++)
        {
            if (!KnowsDamagingMove(gMonotypeStarters[type][i], 5))
                EXPECT_EQ(gMonotypeStarters[type][i], SPECIES_NONE); // prints the species
        }
        for (u32 i = 0; i < MONOTYPE_EARLY_PICKS; i++)
        {
            if (gMonotypeEarlyWildMons[type][i] != SPECIES_NONE && !KnowsDamagingMove(gMonotypeEarlyWildMons[type][i], 2))
                EXPECT_EQ(gMonotypeEarlyWildMons[type][i], SPECIES_NONE);
        }
    }
}

static bool32 IsStabAttack(enum Move move, enum Type type, u32 minPower)
{
    return GetMoveType(move) == type && GetMoveCategory(move) != DAMAGE_CATEGORY_STATUS && EffectivePower(move) >= minPower;
}

// Does the line, evolving by level and keeping the type, get such a move by this level,
// by level-up (with the relearner) or from a TM sold with this many badges?
static bool32 LineGetsStabAttack(enum Species species, enum Type type, u32 minPower, u32 level, u32 badges)
{
    const struct LevelUpMove *learnset = GetSpeciesLevelUpLearnset(species);
    const struct Evolution *evolutions = GetSpeciesEvolutions(species);

    for (u32 i = 0; learnset[i].move != LEVEL_UP_MOVE_END; i++)
    {
        if (learnset[i].level <= level && IsStabAttack(learnset[i].move, type, minPower))
            return TRUE;
    }
    for (u32 i = 1; i <= gTMsForSaleByBadges[badges]; i++)
    {
        if (IsStabAttack(GetTMHMMoveId(i), type, minPower) && CanLearnTeachableMove(species, GetTMHMMoveId(i)))
            return TRUE;
    }
    for (u32 i = 0; evolutions != NULL && evolutions[i].method != EVOLUTIONS_END; i++)
    {
        if (evolutions[i].method == EVO_LEVEL && evolutions[i].param <= level && HasType(evolutions[i].targetSpecies, type)
         && LineGetsStabAttack(evolutions[i].targetSpecies, type, minPower, level, badges))
            return TRUE;
    }
    return FALSE;
}

// S6 STAB rule: a damaging move of the type by Lv10, and one with 75+ power by gym 4 (Lv29, 3 badges).
TEST("Monotype: every starter and early wild mon line gets attacks of its type in time")
{
    for (enum Type type = TYPE_NONE + 1; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (!IsValidMonotype(type))
            continue;
        for (u32 i = 0; i < 3 + MONOTYPE_EARLY_PICKS; i++)
        {
            enum Species species = i < 3 ? gMonotypeStarters[type][i] : gMonotypeEarlyWildMons[type][i - 3];
            if (species == SPECIES_NONE)
                continue;
            if (!LineGetsStabAttack(species, type, 1, 10, 0) || !LineGetsStabAttack(species, type, 75, 29, 3))
                EXPECT_EQ(species, SPECIES_NONE); // prints the species
        }
    }
}

// S7. Approved exception: Scyther leaves Flying only with a Metal Coat or Black Augurite.
TEST("Monotype: every segment pick and rare keeps its type, and every segment has a pick")
{
    for (enum Type type = TYPE_NONE + 1; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (!IsValidMonotype(type))
            continue;
        for (u32 segment = 0; segment < NUM_BADGES; segment++)
        {
            EXPECT_NE(gMonotypeSegmentMons[type][segment][0].species, SPECIES_NONE);
            for (u32 i = 0; i < MONOTYPE_SEGMENT_PICKS; i++)
            {
                enum Species species = gMonotypeSegmentMons[type][segment][i].species;
                if (species != SPECIES_NONE && !(type == TYPE_FLYING && species == SPECIES_SCYTHER))
                    EXPECT_EQ(FindSpeciesWithoutType(species, type), SPECIES_NONE);
            }
        }
        for (u32 i = 0; i < MONOTYPE_RARE_PICKS; i++)
        {
            if (gMonotypeRareMons[type][i] != SPECIES_NONE)
                EXPECT_EQ(FindSpeciesWithoutType(gMonotypeRareMons[type][i], type), SPECIES_NONE);
        }
    }
}

// How many different attacks of the type the Pokémon learns by level.
static u32 CountLevelUpAttacks(enum Species species, enum Type type)
{
    const struct LevelUpMove *learnset = GetSpeciesLevelUpLearnset(species);
    u32 count = 0;

    for (u32 i = 0; learnset[i].move != LEVEL_UP_MOVE_END; i++)
    {
        bool32 seen = FALSE;

        for (u32 j = 0; j < i; j++)
            seen |= learnset[j].move == learnset[i].move;
        if (!seen && IsStabAttack(learnset[i].move, type, 1))
            count++;
    }
    return count;
}

// BAL-050: the TMs and tutor moves of the gained type that the line could not learn before, by the rule of
// agents/work/ideas-1/variety/bal-050-retyped-teachables.md (a move half of the type's Pokémon learn in the official
// games, or one the line learns by level). The lines that became Dragon get no Dragon Dance (the owner, Jan 1, 2027).
// Lines with the same additions share a list; NULL where there was nothing to add.
static const u16 sTaughtFomantis[] = {MOVE_STRUGGLE_BUG, MOVE_BUG_BUZZ, MOVE_NONE};
static const u16 sTaughtZangoose[] = {MOVE_STRUGGLE_BUG, MOVE_BUG_BITE, MOVE_NONE};
static const u16 sTaughtPorygon[] = {MOVE_VOLT_SWITCH, MOVE_ELECTRIC_TERRAIN, MOVE_WILD_CHARGE, MOVE_NONE};
static const u16 sTaughtKlink[] = {MOVE_THUNDER, MOVE_ELECTRIC_TERRAIN, MOVE_NONE};
static const u16 sTaughtElgyem[] = {MOVE_VOLT_SWITCH, MOVE_THUNDER, MOVE_ELECTRIC_TERRAIN, MOVE_WILD_CHARGE, MOVE_NONE};
static const u16 sTaughtDondozo[] = {MOVE_BREAKING_SWIPE, MOVE_DRAGON_PULSE, MOVE_DRACO_METEOR, MOVE_NONE};
static const u16 sTaughtDragonFive[] =
{
    MOVE_BREAKING_SWIPE, MOVE_DRAGON_CLAW, MOVE_DRAGON_PULSE, MOVE_OUTRAGE, MOVE_DRACO_METEOR, MOVE_NONE
};
static const u16 sTaughtArbok[] = {MOVE_DRAGON_CLAW, MOVE_DRAGON_PULSE, MOVE_OUTRAGE, MOVE_DRACO_METEOR, MOVE_NONE};
static const u16 sTaughtClauncher[] =
{
    MOVE_BREAKING_SWIPE, MOVE_DRAGON_CLAW, MOVE_OUTRAGE, MOVE_DRACO_METEOR, MOVE_NONE
};
static const u16 sTaughtTynamo[] = {MOVE_DRAGON_CLAW, MOVE_NONE};
static const u16 sTaughtDragonTwo[] = {MOVE_BREAKING_SWIPE, MOVE_DRACO_METEOR, MOVE_NONE};
static const u16 sTaughtRemoraid[] = {MOVE_SNOWSCAPE, MOVE_NONE};
static const u16 sTaughtKrabby[] = {MOVE_SNOWSCAPE, MOVE_ICE_FANG, MOVE_NONE};
static const u16 sTaughtFinizen[] = {MOVE_SNOWSCAPE, MOVE_ICE_FANG, MOVE_ICE_PUNCH, MOVE_NONE};
static const u16 sTaughtArrokuda[] =
{
    MOVE_ICY_WIND, MOVE_SNOWSCAPE, MOVE_ICE_BEAM, MOVE_BLIZZARD, MOVE_ICICLE_CRASH, MOVE_NONE
};
static const u16 sTaughtBarraskewda[] = {MOVE_ICY_WIND, MOVE_SNOWSCAPE, MOVE_ICICLE_CRASH, MOVE_NONE};
static const u16 sTaughtSandshrew[] = {MOVE_IRON_HEAD, MOVE_FLASH_CANNON, MOVE_HEAVY_SLAM, MOVE_NONE};
static const u16 sTaughtMudbray[] = {MOVE_FLASH_CANNON, MOVE_NONE};
static const u16 sTaughtFalinks[] = {MOVE_FLASH_CANNON, MOVE_HEAVY_SLAM, MOVE_NONE};
static const u16 sTaughtPhanpy[] = {MOVE_METAL_CLAW, MOVE_FLASH_CANNON, MOVE_NONE};
static const u16 sTaughtCubone[] = {MOVE_FLAME_CHARGE, MOVE_WILL_O_WISP, MOVE_OVERHEAT, MOVE_NONE};
static const u16 sTaughtSnubbull[] = {MOVE_FLAME_CHARGE, MOVE_WILL_O_WISP, MOVE_NONE};
static const u16 sTaughtPanpour[] = {MOVE_BULK_UP, MOVE_DRAIN_PUNCH, MOVE_CLOSE_COMBAT, MOVE_COUNTER, MOVE_NONE};
static const u16 sTaughtPatrat[] = {MOVE_SNARL, MOVE_THIEF, MOVE_TAUNT, MOVE_KNOCK_OFF, MOVE_DARK_PULSE, MOVE_NONE};
static const u16 sTaughtWatchog[] = {MOVE_SNARL, MOVE_THIEF, MOVE_TAUNT, MOVE_DARK_PULSE, MOVE_NONE};
static const u16 sTaughtYungoos[] = {MOVE_SNARL, MOVE_KNOCK_OFF, MOVE_NASTY_PLOT, MOVE_DARK_PULSE, MOVE_NONE};
static const u16 sTaughtGumshoos[] = {MOVE_SNARL, MOVE_NASTY_PLOT, MOVE_DARK_PULSE, MOVE_NONE};
static const u16 sTaughtBasculin[] =
{
    MOVE_SNARL, MOVE_THIEF, MOVE_KNOCK_OFF, MOVE_NASTY_PLOT, MOVE_DARK_PULSE, MOVE_NONE
};
static const u16 sTaughtCherubi[] = {MOVE_PLAY_ROUGH, MOVE_MISTY_TERRAIN, MOVE_NONE};
static const u16 sTaughtCherrim[] = {MOVE_MISTY_TERRAIN, MOVE_NONE};
static const u16 sTaughtGossifleur[] =
{
    MOVE_DRAINING_KISS, MOVE_DAZZLING_GLEAM, MOVE_PLAY_ROUGH, MOVE_MISTY_TERRAIN, MOVE_NONE
};
static const u16 sTaughtAlomomola[] = {MOVE_DRAINING_KISS, MOVE_DAZZLING_GLEAM, MOVE_NONE};
static const u16 sTaughtTangela[] = {MOVE_VENOSHOCK, MOVE_POISON_JAB, MOVE_GUNK_SHOT, MOVE_NONE};
static const u16 sTaughtTangrowth[] = {MOVE_VENOSHOCK, MOVE_GUNK_SHOT, MOVE_NONE};
static const u16 sTaughtShelmet[] = {MOVE_POISON_JAB, MOVE_GUNK_SHOT, MOVE_NONE};

// The lines given a second type for variety (the owner, Jan 1, 2027): every stage and form, the type it keeps and the
// one it gains.
static const struct
{
    u16 species;
    u8 kept, gained;
    const u16 *taught;
} sSecondTypes[] =
{
    // Bug (BAL-043)
    {SPECIES_FOMANTIS,              TYPE_GRASS,    TYPE_BUG, sTaughtFomantis},
    {SPECIES_LURANTIS,              TYPE_GRASS,    TYPE_BUG, sTaughtFomantis},
    {SPECIES_LURANTIS_TOTEM,        TYPE_GRASS,    TYPE_BUG, sTaughtFomantis},
    {SPECIES_ZANGOOSE,              TYPE_NORMAL,   TYPE_BUG, sTaughtZangoose},
    // Electric (BAL-046)
    {SPECIES_PORYGON,               TYPE_NORMAL,   TYPE_ELECTRIC, sTaughtPorygon},
    {SPECIES_PORYGON2,              TYPE_NORMAL,   TYPE_ELECTRIC, sTaughtPorygon},
    {SPECIES_PORYGON_Z,             TYPE_NORMAL,   TYPE_ELECTRIC, sTaughtPorygon},
    {SPECIES_KLINK,                 TYPE_STEEL,    TYPE_ELECTRIC, sTaughtKlink},
    {SPECIES_KLANG,                 TYPE_STEEL,    TYPE_ELECTRIC, sTaughtKlink},
    {SPECIES_KLINKLANG,             TYPE_STEEL,    TYPE_ELECTRIC, NULL},
    {SPECIES_ELGYEM,                TYPE_PSYCHIC,  TYPE_ELECTRIC, sTaughtElgyem},
    {SPECIES_BEHEEYEM,              TYPE_PSYCHIC,  TYPE_ELECTRIC, sTaughtElgyem},
    // Dragon (BAL-040)
    {SPECIES_DONDOZO,               TYPE_WATER,    TYPE_DRAGON, sTaughtDondozo},
    {SPECIES_EKANS,                 TYPE_POISON,   TYPE_DRAGON, sTaughtDragonFive},
    {SPECIES_ARBOK,                 TYPE_POISON,   TYPE_DRAGON, sTaughtArbok},
    {SPECIES_CLAUNCHER,             TYPE_WATER,    TYPE_DRAGON, sTaughtClauncher},
    {SPECIES_CLAWITZER,             TYPE_WATER,    TYPE_DRAGON, sTaughtClauncher},
    {SPECIES_TYNAMO,                TYPE_ELECTRIC, TYPE_DRAGON, sTaughtTynamo},
    {SPECIES_EELEKTRIK,             TYPE_ELECTRIC, TYPE_DRAGON, sTaughtDragonFive},
    {SPECIES_EELEKTROSS,            TYPE_ELECTRIC, TYPE_DRAGON, sTaughtDragonTwo},
    {SPECIES_EELEKTROSS_MEGA,       TYPE_ELECTRIC, TYPE_DRAGON, sTaughtDragonTwo},
    // Dragon in place of a type they had (BAL-038)
    {SPECIES_ARON,                  TYPE_STEEL,    TYPE_DRAGON, sTaughtDragonFive}, // was part Rock
    {SPECIES_LAIRON,                TYPE_STEEL,    TYPE_DRAGON, sTaughtDragonFive},
    {SPECIES_AGGRON,                TYPE_STEEL,    TYPE_DRAGON, sTaughtDragonTwo},
    {SPECIES_AGGRON_MEGA,           TYPE_STEEL,    TYPE_DRAGON, sTaughtDragonTwo},
    {SPECIES_LAPRAS,                TYPE_ICE,      TYPE_DRAGON, sTaughtDragonTwo}, // was part Water
    {SPECIES_LAPRAS_GMAX,           TYPE_ICE,      TYPE_DRAGON, sTaughtDragonTwo},
    {SPECIES_TROPIUS,               TYPE_GRASS,    TYPE_DRAGON, sTaughtDragonTwo}, // was part Flying
    // Ice (BAL-041)
    {SPECIES_REMORAID,              TYPE_WATER,    TYPE_ICE, sTaughtRemoraid},
    {SPECIES_OCTILLERY,             TYPE_WATER,    TYPE_ICE, sTaughtRemoraid},
    {SPECIES_BUIZEL,                TYPE_WATER,    TYPE_ICE, sTaughtRemoraid},
    {SPECIES_FLOATZEL,              TYPE_WATER,    TYPE_ICE, sTaughtRemoraid},
    {SPECIES_KRABBY,                TYPE_WATER,    TYPE_ICE, sTaughtKrabby},
    {SPECIES_KINGLER,               TYPE_WATER,    TYPE_ICE, sTaughtKrabby},
    {SPECIES_KINGLER_GMAX,          TYPE_WATER,    TYPE_ICE, sTaughtKrabby},
    {SPECIES_OSHAWOTT,              TYPE_WATER,    TYPE_ICE, NULL},
    {SPECIES_DEWOTT,                TYPE_WATER,    TYPE_ICE, NULL},
    {SPECIES_SAMUROTT,              TYPE_WATER,    TYPE_ICE, NULL}, // Hisuian Samurott stays Water/Dark: Hoenn can't reach it
    {SPECIES_FINIZEN,               TYPE_WATER,    TYPE_ICE, sTaughtFinizen},
    {SPECIES_PALAFIN_ZERO,          TYPE_WATER,    TYPE_ICE, sTaughtKrabby},
    {SPECIES_PALAFIN_HERO,          TYPE_WATER,    TYPE_ICE, sTaughtKrabby},
    {SPECIES_ARROKUDA,              TYPE_WATER,    TYPE_ICE, sTaughtArrokuda},
    {SPECIES_BARRASKEWDA,           TYPE_WATER,    TYPE_ICE, sTaughtBarraskewda},
    // Steel (BAL-044)
    {SPECIES_SANDSHREW,             TYPE_GROUND,   TYPE_STEEL, sTaughtSandshrew},
    {SPECIES_SANDSLASH,             TYPE_GROUND,   TYPE_STEEL, sTaughtSandshrew},
    {SPECIES_MUDBRAY,               TYPE_GROUND,   TYPE_STEEL, sTaughtMudbray},
    {SPECIES_MUDSDALE,              TYPE_GROUND,   TYPE_STEEL, sTaughtMudbray},
    {SPECIES_FALINKS,               TYPE_FIGHTING, TYPE_STEEL, sTaughtFalinks},
    {SPECIES_FALINKS_MEGA,          TYPE_FIGHTING, TYPE_STEEL, sTaughtFalinks},
    {SPECIES_PHANPY,                TYPE_GROUND,   TYPE_STEEL, sTaughtPhanpy},
    {SPECIES_DONPHAN,               TYPE_GROUND,   TYPE_STEEL, sTaughtPhanpy},
    // Fire (BAL-045)
    {SPECIES_CUBONE,                TYPE_GROUND,   TYPE_FIRE, sTaughtCubone},
    {SPECIES_MAROWAK,               TYPE_GROUND,   TYPE_FIRE, sTaughtCubone},
    {SPECIES_SNUBBULL,              TYPE_FAIRY,    TYPE_FIRE, sTaughtSnubbull},
    {SPECIES_GRANBULL,              TYPE_FAIRY,    TYPE_FIRE, sTaughtSnubbull},
    // Fighting, Ice, Dark and Fairy (BAL-039)
    {SPECIES_PANPOUR,               TYPE_WATER,    TYPE_FIGHTING, sTaughtPanpour},
    {SPECIES_SIMIPOUR,              TYPE_WATER,    TYPE_FIGHTING, sTaughtPanpour},
    {SPECIES_PANSAGE,               TYPE_GRASS,    TYPE_FIGHTING, sTaughtPanpour},
    {SPECIES_SIMISAGE,              TYPE_GRASS,    TYPE_FIGHTING, sTaughtPanpour},
    {SPECIES_FINNEON,               TYPE_WATER,    TYPE_ICE, sTaughtRemoraid},
    {SPECIES_LUMINEON,              TYPE_WATER,    TYPE_ICE, sTaughtRemoraid},
    {SPECIES_PATRAT,                TYPE_NORMAL,   TYPE_DARK, sTaughtPatrat},
    {SPECIES_WATCHOG,               TYPE_NORMAL,   TYPE_DARK, sTaughtWatchog},
    {SPECIES_YUNGOOS,               TYPE_NORMAL,   TYPE_DARK, sTaughtYungoos},
    {SPECIES_GUMSHOOS,              TYPE_NORMAL,   TYPE_DARK, sTaughtGumshoos},
    {SPECIES_GUMSHOOS_TOTEM,        TYPE_NORMAL,   TYPE_DARK, sTaughtGumshoos},
    {SPECIES_BASCULIN_RED_STRIPED,  TYPE_WATER,    TYPE_DARK, sTaughtBasculin},
    {SPECIES_BASCULIN_BLUE_STRIPED, TYPE_WATER,    TYPE_DARK, sTaughtBasculin},
    {SPECIES_CHERUBI,               TYPE_GRASS,    TYPE_FAIRY, sTaughtCherubi},
    {SPECIES_CHERRIM_OVERCAST,      TYPE_GRASS,    TYPE_FAIRY, sTaughtCherrim},
    {SPECIES_CHERRIM_SUNSHINE,      TYPE_GRASS,    TYPE_FAIRY, sTaughtCherrim},
    {SPECIES_GOSSIFLEUR,            TYPE_GRASS,    TYPE_FAIRY, sTaughtGossifleur},
    {SPECIES_ELDEGOSS,              TYPE_GRASS,    TYPE_FAIRY, sTaughtGossifleur},
    {SPECIES_ALOMOMOLA,             TYPE_WATER,    TYPE_FAIRY, sTaughtAlomomola},
    // Poison (BAL-042)
    {SPECIES_TANGELA,               TYPE_GRASS,    TYPE_POISON, sTaughtTangela},
    {SPECIES_TANGROWTH,             TYPE_GRASS,    TYPE_POISON, sTaughtTangrowth},
    {SPECIES_SHELMET,               TYPE_BUG,      TYPE_POISON, sTaughtShelmet},
    {SPECIES_ACCELGOR,              TYPE_BUG,      TYPE_POISON, sTaughtShelmet},
};

TEST("Monotype: every second type holds on every stage, with two attacks of it")
{
    bool32 steelFindsFalinks = FALSE;

    for (u32 i = 0; i < ARRAY_COUNT(sSecondTypes); i++)
    {
        enum Species species = sSecondTypes[i].species;

        if (GetSpeciesType(species, 0) != sSecondTypes[i].kept || GetSpeciesType(species, 1) != sSecondTypes[i].gained
         || CountLevelUpAttacks(species, sSecondTypes[i].gained) < 2)
            EXPECT_EQ(species, SPECIES_NONE); // prints the species
    }
    // White-Striped Basculin evolves into a Water/Ghost one, so it stays as it was.
    EXPECT_EQ(GetSpeciesType(SPECIES_BASCULIN_WHITE_STRIPED, 1), TYPE_WATER);
    EXPECT(!HasType(SPECIES_BASCULEGION_M, TYPE_DARK));
    EXPECT(!HasType(SPECIES_BASCULEGION_F, TYPE_DARK));
    // Raised: a final form has 450 or more.
    EXPECT_EQ(GetSpeciesBaseStatTotal(SPECIES_WATCHOG), 450);
    EXPECT_EQ(GetSpeciesBaseStatTotal(SPECIES_GUMSHOOS), 450);
    // Where an Electric player meets them in the wild
    EXPECT_EQ(gMonotypeEarlyWildMons[TYPE_ELECTRIC][2], SPECIES_KLINK);
    EXPECT_EQ(gMonotypeSegmentMons[TYPE_ELECTRIC][6][2].species, SPECIES_PORYGON);
    // Hoenn's own tables hold Tangela only on Mirage Island, so Poison's seventh stretch has it.
    EXPECT_EQ(gMonotypeSegmentMons[TYPE_POISON][6][2].species, SPECIES_TANGELA);
    // Falinks is the one Steel line Emerald's own grass doesn't hold: Steel finds it in the second stretch, as Fighting does.
    for (u32 i = 0; i < MONOTYPE_SEGMENT_PICKS; i++)
        steelFindsFalinks |= gMonotypeSegmentMons[TYPE_STEEL][1][i].species == SPECIES_FALINKS;
    EXPECT(steelFindsFalinks);
    EXPECT(HasType(SPECIES_SAMUROTT_HISUI, TYPE_DARK) && !HasType(SPECIES_SAMUROTT_HISUI, TYPE_ICE));
    // An Ice player's Palafin may stay in the party as a Hero too.
    VarSet(VAR_MONOTYPE, TYPE_ICE);
    CreatePartyMon(0, SPECIES_PALAFIN_ZERO);
    EXPECT(IsSpeciesAllowedInParty(SPECIES_PALAFIN_ZERO) && IsSpeciesAllowedInParty(SPECIES_PALAFIN_HERO));
    EXPECT(!IsPartyFormChangeBlocked(&gParties[B_TRAINER_PLAYER][0].box, SPECIES_PALAFIN_HERO));
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}

TEST("Monotype: every second type brings the TMs and tutor moves of it")
{
    // The lines that became Dragon: no Dragon Dance for them (the owner, Jan 1, 2027).
    static const u16 noDance[] =
    {
        SPECIES_DONDOZO, SPECIES_EKANS, SPECIES_ARBOK, SPECIES_CLAUNCHER, SPECIES_CLAWITZER, SPECIES_TYNAMO,
        SPECIES_EELEKTRIK, SPECIES_EELEKTROSS, SPECIES_EELEKTROSS_MEGA, SPECIES_ARON, SPECIES_LAIRON, SPECIES_AGGRON,
        SPECIES_AGGRON_MEGA,
    };
    u32 taught = 0;

    for (u32 i = 0; i < ARRAY_COUNT(sSecondTypes); i++)
    {
        const u16 *moves = sSecondTypes[i].taught;

        for (u32 j = 0; moves != NULL && moves[j] != MOVE_NONE; j++)
        {
            taught++;
            if (GetMoveType(moves[j]) != sSecondTypes[i].gained || !CanLearnTeachableMove(sSecondTypes[i].species, moves[j]))
            {
                Test_MgbaPrintf("species %d, move %d", sSecondTypes[i].species, moves[j]);
                EXPECT_EQ(sSecondTypes[i].species, SPECIES_NONE);
            }
        }
    }
    EXPECT_GT(taught, 0);
    for (u32 i = 0; i < ARRAY_COUNT(noDance); i++)
    {
        if (CanLearnTeachableMove(noDance[i], MOVE_DRAGON_DANCE))
            EXPECT_EQ(noDance[i], SPECIES_NONE); // prints the species
    }
    // Lapras and Tropius could learn it before they changed, and still can.
    EXPECT(CanLearnTeachableMove(SPECIES_LAPRAS, MOVE_DRAGON_DANCE));
    EXPECT(CanLearnTeachableMove(SPECIES_TROPIUS, MOVE_DRAGON_DANCE));
}

// BAL-040: the two of them Dragon players are shown by a stretch's list (the others are in Hoenn's own grass and water).
TEST("Monotype: Dragon's wild lists hold Clauncher after Badge 4 and Dondozo after Badge 6")
{
    static const u16 picks[][2] = {{3, SPECIES_CLAUNCHER}, {5, SPECIES_DONDOZO}};

    for (u32 i = 0; i < ARRAY_COUNT(picks); i++)
    {
        bool32 found = FALSE;

        for (u32 j = 0; j < MONOTYPE_SEGMENT_PICKS; j++)
        {
            const struct MonotypeWildPick *pick = &gMonotypeSegmentMons[TYPE_DRAGON][picks[i][0]][j];
            found |= pick->species == picks[i][1] && pick->waterOnly;
        }
        EXPECT(found);
    }
}

// Where Ice meets its new lines in the wild: Remoraid and Arrokuda from the second Badge, Finizen from the third,
// Oshawott among the rares. Buizel and Krabby are in none of the Ice lists.
TEST("Monotype: Ice's wild lists hold its Water lines")
{
    static const struct { u16 species; u8 stretch; } picks[] = {{SPECIES_REMORAID, 1}, {SPECIES_ARROKUDA, 1}, {SPECIES_FINIZEN, 2}};
    bool32 rare = FALSE;

    for (u32 i = 0; i < ARRAY_COUNT(picks); i++)
    {
        bool32 found = FALSE;

        for (u32 j = 0; j < MONOTYPE_SEGMENT_PICKS; j++)
        {
            const struct MonotypeWildPick *pick = &gMonotypeSegmentMons[TYPE_ICE][picks[i].stretch][j];

            found |= pick->species == picks[i].species && pick->waterOnly;
        }
        if (!found)
            EXPECT_EQ(picks[i].species, SPECIES_NONE); // prints the species
    }
    for (u32 i = 0; i < MONOTYPE_RARE_PICKS; i++)
        rare |= gMonotypeRareMons[TYPE_ICE][i] == SPECIES_OSHAWOTT;
    EXPECT(rare);
}

TEST("No monotype starter is an early wild mon")
{
    for (enum Type starterType = TYPE_NONE + 1; starterType < NUMBER_OF_MON_TYPES; starterType++)
    {
        for (enum Type wildType = TYPE_NONE + 1; wildType < NUMBER_OF_MON_TYPES; wildType++)
        {
            if (!IsValidMonotype(starterType) || !IsValidMonotype(wildType))
                continue;
            for (u32 i = 0; i < 3; i++)
            {
                for (u32 j = 0; j < MONOTYPE_EARLY_PICKS; j++)
                    EXPECT_NE(gMonotypeStarters[starterType][i], gMonotypeEarlyWildMons[wildType][j]);
            }
        }
    }
}

TEST("Monotype: a Pokémon that evolves out of your type goes to the PC, unless it's the last one able to battle")
{
    struct Pokemon *party = gParties[B_TRAINER_PLAYER];
    u32 hp = 0;

    ZeroPlayerPartyMons();
    VarSet(VAR_MONOTYPE, TYPE_GROUND);
    CreatePartyMon(0, SPECIES_NINCADA);
    EXPECT_EQ(GetMonotypeEvolutionResult(0, SPECIES_NINJASK), MONOTYPE_EVO_STAYS_LAST);

    CreatePartyMon(1, SPECIES_DIGLETT);
    EXPECT_EQ(GetMonotypeEvolutionResult(0, SPECIES_NINJASK), MONOTYPE_EVO_TO_PC);
    EXPECT_EQ(GetMonotypeEvolutionResult(1, SPECIES_DUGTRIO), MONOTYPE_EVO_STAYS);

    SetMonData(&party[1], MON_DATA_HP, &hp);
    EXPECT_EQ(GetMonotypeEvolutionResult(0, SPECIES_NINJASK), MONOTYPE_EVO_STAYS_LAST);
}

TEST("Monotype: sending a Pokémon to the PC shifts the evolution loops' party slot bits")
{
    struct Pokemon *party = gParties[B_TRAINER_PLAYER];

    ResetPokemonStorageSystem(); // an earlier test in the same process may have left a Pokémon in the box
    ZeroPlayerPartyMons();
    CreatePartyMon(0, SPECIES_NINJASK);
    CreatePartyMon(1, SPECIES_DIGLETT);
    CreatePartyMon(2, SPECIES_SANDSHREW);
    gTriedEvolving = 1 << 0;
    gLeveledUpInBattle = (1 << 0) | (1 << 2);

    SendPartyMonToPC(0);

    EXPECT_EQ(CalculatePlayerPartyCount(), 2);
    EXPECT_EQ(GetMonData(&party[0], MON_DATA_SPECIES), SPECIES_DIGLETT);
    EXPECT_EQ(GetMonData(&party[1], MON_DATA_SPECIES), SPECIES_SANDSHREW);
    EXPECT_EQ(GetBoxMonDataAt(0, 0, MON_DATA_SPECIES), SPECIES_NINJASK);
    EXPECT_EQ(gTriedEvolving, 0);
    EXPECT_EQ(gLeveledUpInBattle, 1 << 1);
    gTriedEvolving = 0;
    gLeveledUpInBattle = 0;
}

TEST("Monotype: a party Pokémon can't change into a form without your type")
{
    struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][0];
    enum Item plate = ITEM_FLAME_PLATE;

    ZeroPlayerPartyMons();
    CreateMon(mon, SPECIES_ARCEUS_NORMAL, 50, 0, OTID_STRUCT_PLAYER_ID);
    CalculatePlayerPartyCount();
    VarSet(VAR_MONOTYPE, TYPE_NORMAL);
    EXPECT(IsHeldItemBlockedByMonotype(mon, ITEM_FLAME_PLATE));
    EXPECT(!IsHeldItemBlockedByMonotype(mon, ITEM_LEFTOVERS));

    SetMonData(mon, MON_DATA_HELD_ITEM, &plate);
    EXPECT(!TryFormChange(mon, FORM_CHANGE_ITEM_HOLD, B_TRAINER_PLAYER));
    EXPECT_EQ(GetMonData(mon, MON_DATA_SPECIES), SPECIES_ARCEUS_NORMAL);

    VarSet(VAR_MONOTYPE, TYPE_NONE);
    EXPECT(TryFormChange(mon, FORM_CHANGE_ITEM_HOLD, B_TRAINER_PLAYER));
    EXPECT_EQ(GetMonData(mon, MON_DATA_SPECIES), SPECIES_ARCEUS_FIRE);
}

TEST("Monotype: HMs only need the badge")
{
    ZeroPlayerPartyMons();
    RUN_OVERWORLD_SCRIPT(
        givemon SPECIES_CHARMANDER, 5;
        checkfieldmove FIELD_MOVE_CUT, TRUE;
    );
    EXPECT_EQ(gSpecialVar_Result, PARTY_SIZE);
    EXPECT(!PartyHasMonWithSurf());

    FlagSet(FLAG_BADGE01_GET);
    FlagSet(FLAG_BADGE05_GET);
    RUN_OVERWORLD_SCRIPT(
        checkfieldmove FIELD_MOVE_CUT, TRUE;
    );
    EXPECT_EQ(gSpecialVar_Result, 0);
    EXPECT(PartyHasMonWithSurf());
}

TEST("Monotype: Secret Power only needs the Route 111 gift")
{
    ZeroPlayerPartyMons();
    RUN_OVERWORLD_SCRIPT(
        givemon SPECIES_CHARMANDER, 5;
        checkfieldmove FIELD_MOVE_SECRET_POWER;
    );
    EXPECT_EQ(gSpecialVar_Result, PARTY_SIZE);

    FlagSet(FLAG_RECEIVED_SECRET_POWER);
    RUN_OVERWORLD_SCRIPT(
        checkfieldmove FIELD_MOVE_SECRET_POWER;
    );
    EXPECT_EQ(gSpecialVar_Result, 0);
}

TEST("Monotype: the relearner teaches egg moves after badge 3, and never tutor moves")
{
    struct BoxPokemon *mon = &gParties[B_TRAINER_PLAYER][0].box;
    ZeroPlayerPartyMons();
    RUN_OVERWORLD_SCRIPT(
        givemon SPECIES_CHARMANDER, 5;
    );
    FlagClear(FLAG_BADGE03_GET);
    EXPECT(!CanBoxMonRelearnMoves(mon, MOVE_RELEARNER_EGG_MOVES));
    FlagSet(FLAG_BADGE03_GET);
    EXPECT(CanBoxMonRelearnMoves(mon, MOVE_RELEARNER_EGG_MOVES));
    EXPECT(!CanBoxMonRelearnMoves(mon, MOVE_RELEARNER_TUTOR_MOVES));
}

TEST("Monotype: on-type gifts join the party, off-type gifts go to the PC")
{
    ResetPokemonStorageSystem(); // an earlier test in the same process may have left a Pokémon in the box
    ZeroPlayerPartyMons();
    VarSet(VAR_MONOTYPE, TYPE_FIRE);
    RUN_OVERWORLD_SCRIPT(
        givemon SPECIES_CHARMANDER, 5;
        givemon SPECIES_SQUIRTLE, 5;
        givemon SPECIES_HOUNDOUR, 5;
    );
    EXPECT_EQ(CalculatePlayerPartyCount(), 2);
    EXPECT_EQ(GetMonData(&gParties[B_TRAINER_PLAYER][0], MON_DATA_SPECIES), SPECIES_CHARMANDER);
    EXPECT_EQ(GetMonData(&gParties[B_TRAINER_PLAYER][1], MON_DATA_SPECIES), SPECIES_HOUNDOUR); // Dark/Fire
    EXPECT_EQ(GetBoxMonDataAt(0, 0, MON_DATA_SPECIES), SPECIES_SQUIRTLE);
}

TEST("Monotype: everything joins the party before a type is picked")
{
    ZeroPlayerPartyMons();
    RUN_OVERWORLD_SCRIPT(
        givemon SPECIES_CHARMANDER, 5;
        givemon SPECIES_SQUIRTLE, 5;
    );
    EXPECT_EQ(CalculatePlayerPartyCount(), 2);
}

TEST("Monotype: off-type catches go to the PC")
{
    struct Pokemon mon;

    ZeroPlayerPartyMons();
    VarSet(VAR_MONOTYPE, TYPE_WATER);
    CreateMon(&mon, SPECIES_ZIGZAGOON, 5, 0, OTID_STRUCT_PLAYER_ID);
    EXPECT_EQ(GiveCapturedMonToPlayer(&mon), MON_GIVEN_TO_PC);
    CreateMon(&mon, SPECIES_WINGULL, 5, 0, OTID_STRUCT_PLAYER_ID);
    EXPECT_EQ(GiveCapturedMonToPlayer(&mon), MON_GIVEN_TO_PARTY);
}

TEST("Monotype: a caught Low Key Toxtricity stays Low Key after the battle")
{
    struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][0];
    enum Species species;

    PARAMETRIZE { species = SPECIES_TOXTRICITY_AMPED; }
    PARAMETRIZE { species = SPECIES_TOXTRICITY_LOW_KEY; }

    ZeroPlayerPartyMons();
    CreateMon(mon, species, 40, 0, OTID_STRUCT_PLAYER_ID);
    TryBoxMonFormChange(&mon->box, FORM_CHANGE_END_BATTLE);
    EXPECT_EQ(GetMonData(mon, MON_DATA_SPECIES), species);
    TryBoxMonFormChange(&mon->box, FORM_CHANGE_FAINT);
    EXPECT_EQ(GetMonData(mon, MON_DATA_SPECIES), species);
}

static u32 WildLevelAt(u32 level)
{
    CreateWildMon(SPECIES_ZIGZAGOON, level);
    return GetMonData(&gParties[B_TRAINER_OPPONENT_A][0], MON_DATA_LEVEL);
}

// BUG-025. While the flags lie in a row this cannot tell a count from the first flag from one of the list; it can once
// a Badge has its flag elsewhere.
TEST("Monotype: each Badge of the list alone counts as one, wherever Badges are counted")
{
    u8 text[32];

    SetMap(MAP_ROUTE101);
    VarSet(VAR_MONOTYPE, TYPE_FIRE);
    VarSet(VAR_MONOTYPE_EXCHANGES, 0);
    VarSet(VAR_MONOTYPE_TRIALS, 0);
    VarSet(VAR_MONOTYPE_MENTOR, 1); // the first visit is made, the second asks for one Badge
    gSpecialVar_0x8004 = 1;         // at Rustboro's Center
    FlagClear(FLAG_DAILY_TOTEM_DEN);
    FlagClear(FLAG_SYS_GAME_CLEAR);
    ZeroPlayerPartyMons();
    CreatePartyMon(0, SPECIES_QUILAVA); // Lv20
    SetBadges(0);
    EXPECT_EQ(CountBadges(), 0);
    EXPECT(!IsItemShopCriteriaFulfilled(ITEM_LINKING_CORD));
    EXPECT_EQ(WildLevelAt(3), 11);
    EXPECT_EQ(GetMonotypeExchangesLeft(), 1);
    EXPECT(!SetUpMonotypeMentor());
    for (u32 i = 0; i < NUM_BADGES; i++)
    {
        SetBadges(0);
        FlagSet(gBadgeFlags[i]);
        EXPECT_EQ(CountBadges(), 1);
        EXPECT(IsItemShopCriteriaFulfilled(ITEM_LINKING_CORD));    // sold from one Badge
        EXPECT(!IsItemShopCriteriaFulfilled(ITEM_ICE_STONE));      // from two
        EXPECT_EQ(WildLevelAt(3), 16);                             // 2 under the 18 of one Badge
        EXPECT_EQ(GetMonotypeExchangesLeft(), 2);                  // one from the start, one a Badge
        EXPECT(SetUpMonotypeMentor());
        EXPECT_EQ(BufferMonotypeQuestEntry(QUEST_MENTOR), 1);
        EXPECT(TextContains(gStringVar4, COMPOUND_STRING("is waiting for you"))); // the quest log counts for itself
        BufferSaveMenuText(SAVE_MENU_BADGES, text, TEXT_COLOR_RED);
        EXPECT_EQ(text[StringLength(text) - 1], CHAR_0 + 1);

        // What starts at three Badges: with the two after this one it is three, without this one two.
        FlagSet(gBadgeFlags[(i + 1) % NUM_BADGES]);
        FlagSet(gBadgeFlags[(i + 2) % NUM_BADGES]);
        SetMap(MAP_FIERY_PATH); // Fire's first trial
        EXPECT_EQ(GetMonotypeAuraStage(), MONOTYPE_AURA_EXPERT);
        EXPECT(SetUpMonotypeTrial());
        EXPECT_EQ(GetMonotypeDenState(), 1);
        FlagClear(gBadgeFlags[i]);
        EXPECT_EQ(GetMonotypeAuraStage(), MONOTYPE_AURA_ROOKIE);
        EXPECT(!SetUpMonotypeTrial());
        EXPECT_EQ(GetMonotypeDenState(), 0);
        SetMap(MAP_ROUTE101);
    }
    SetBadges(0);
    VarSet(VAR_MONOTYPE_MENTOR, 0);
    VarSet(VAR_MONOTYPE, TYPE_NONE);
    ZeroPlayerPartyMons();
}

TEST("Monotype: with Badges 1 and 3 the count is two and the first missing is Badge 2")
{
    u8 text[400];

    VarSet(VAR_MONOTYPE, TYPE_FIRE);
    FlagClear(FLAG_SYS_GAME_CLEAR);
    SetBadges(0);
    EXPECT_EQ(GetFirstMissingBadge(), 0);
    SetBadges(1);
    EXPECT_EQ(GetFirstMissingBadge(), 1);
    BufferMonotypeQuestEntry(QUEST_STORY);
    StringCopy(text, gStringVar4);
    FlagSet(gBadgeFlags[2]);
    EXPECT_EQ(CountBadges(), 2);
    EXPECT_EQ(GetFirstMissingBadge(), 1);
    BufferMonotypeQuestEntry(QUEST_STORY); // the story goes on from the Badge that is missing
    EXPECT_EQ(StringCompare(gStringVar4, text), 0);
    SetBadges(2);
    BufferMonotypeQuestEntry(QUEST_STORY);
    EXPECT_NE(StringCompare(gStringVar4, text), 0);
    SetBadges(NUM_BADGES);
    EXPECT_EQ(CountBadges(), NUM_BADGES);
    EXPECT_EQ(GetFirstMissingBadge(), NUM_BADGES);
    SetBadges(0);
    VarSet(VAR_MONOTYPE, TYPE_NONE);
}

TEST("Monotype: each field move works with its own Badge alone and with none of the others")
{
    static const struct { u8 move; u16 flag; } sMoves[] =
    {
        {FIELD_MOVE_CUT, FLAG_BADGE01_GET}, {FIELD_MOVE_FLASH, FLAG_BADGE02_GET}, {FIELD_MOVE_ROCK_SMASH, FLAG_BADGE03_GET},
        {FIELD_MOVE_FLY, FLAG_BADGE03_GET}, {FIELD_MOVE_STRENGTH, FLAG_BADGE04_GET}, {FIELD_MOVE_SURF, FLAG_BADGE05_GET},
        {FIELD_MOVE_DIVE, FLAG_BADGE07_GET}, {FIELD_MOVE_WATERFALL, FLAG_BADGE08_GET},
    };

    for (u32 i = 0; i < ARRAY_COUNT(sMoves); i++)
    {
        u32 place = gFieldMoveInfo[sMoves[i].move].arg; // the quest log shows it, from 1, as the Badge's number

        SetBadges(0);
        EXPECT(!IsFieldMoveUnlocked(sMoves[i].move));
        EXPECT_LT(place, NUM_BADGES);
        EXPECT_EQ(gBadgeFlags[place], sMoves[i].flag);
        for (u32 j = 0; j < NUM_BADGES; j++)
        {
            SetBadges(0);
            FlagSet(gBadgeFlags[j]);
            EXPECT_EQ(IsFieldMoveUnlocked(sMoves[i].move), gBadgeFlags[j] == sMoves[i].flag);
        }
    }
    SetBadges(0);
}

// The tables that stop the build for a missing row check themselves; these go by type first, or are read by a script.
TEST("Monotype: every Badge has its flag and its row in the tables by type, and the TMs for sale never get fewer")
{
    for (u32 i = 0; i < NUM_BADGES; i++)
    {
        EXPECT_NE(gBadgeFlags[i], 0);
        for (u32 j = 0; j < i; j++)
            EXPECT_NE(gBadgeFlags[i], gBadgeFlags[j]);
        EXPECT_GE(gTMsForSaleByBadges[i + 1], gTMsForSaleByBadges[i]);
        for (enum Type type = TYPE_NONE + 1; type < NUMBER_OF_MON_TYPES; type++)
        {
            if (!IsValidMonotype(type))
                continue;
            EXPECT_NE(gMonotypeSegmentMons[type][i][0].species, SPECIES_NONE);
            EXPECT_NE(GetMonotypeGymTmChoice(type, i, 0), ITEM_NONE);
            EXPECT_NE(GetMonotypeGymAdvice(type, i)[0].species, SPECIES_NONE);
        }
    }
}
