#include "global.h"
#include "string_util.h"
#include "overworld.h"
#include "constants/characters.h"
#include "battle.h"
#include "event_data.h"
#include "task.h"
#include "text.h"
#include "main.h"
#include "main_menu.h"
#include "data.h"
#include "monotype.h"
#include "item.h"
#include "list_menu.h"
#include "malloc.h"
#include "script_menu.h"
#include "constants/opponents.h"
#include "pokemon_storage_system.h"
#include "pokedex.h"
#include "random.h"
#include "script_pokemon_util.h"
#include "wild_encounter.h"
#include "constants/event_objects.h"
#include "constants/map_groups.h"
#include "constants/monotype_quests.h"

// Tables are indexed by the TYPE_* stored in VAR_MONOTYPE.
// TYPE_NONE (no pick, e.g. old saves) falls back to vanilla behaviour.

const u16 gMonotypeStarters[NUMBER_OF_MON_TYPES][3] =
{
    [TYPE_NORMAL]   = { SPECIES_MUNCHLAX,   SPECIES_LILLIPUP,   SPECIES_TEDDIURSA },
    [TYPE_FIGHTING] = { SPECIES_RIOLU,      SPECIES_TIMBURR,    SPECIES_MIENFOO },
    [TYPE_FLYING]   = { SPECIES_ROOKIDEE,   SPECIES_GLIGAR,     SPECIES_STARLY },
    [TYPE_POISON]   = { SPECIES_BULBASAUR,  SPECIES_NIDORAN_M,  SPECIES_MAREANIE },
    [TYPE_GROUND]   = { SPECIES_DRILBUR,    SPECIES_HIPPOPOTAS, SPECIES_SANDILE },
    [TYPE_ROCK]     = { SPECIES_NACLI,      SPECIES_ROCKRUFF,   SPECIES_CRANIDOS },
    [TYPE_BUG]      = { SPECIES_VENIPEDE,   SPECIES_GRUBBIN,    SPECIES_LARVESTA },
    [TYPE_GHOST]    = { SPECIES_GASTLY,     SPECIES_LITWICK,    SPECIES_GREAVARD },
    [TYPE_STEEL]    = { SPECIES_TINKATINK,  SPECIES_HONEDGE,    SPECIES_MAGNEMITE },
    [TYPE_FIRE]     = { SPECIES_CHARMANDER, SPECIES_CYNDAQUIL,  SPECIES_TORCHIC },
    [TYPE_WATER]    = { SPECIES_SQUIRTLE,   SPECIES_TOTODILE,   SPECIES_MUDKIP },
    [TYPE_GRASS]    = { SPECIES_CHIKORITA,  SPECIES_TREECKO,    SPECIES_GROOKEY },
    [TYPE_ELECTRIC] = { SPECIES_PIKACHU,    SPECIES_SHINX,      SPECIES_MAREEP },
    [TYPE_PSYCHIC]  = { SPECIES_ABRA,       SPECIES_HATENNA,    SPECIES_SOLOSIS },
    [TYPE_ICE]      = { SPECIES_SNORUNT,    SPECIES_SWINUB,     SPECIES_SPHEAL },
    [TYPE_DRAGON]   = { SPECIES_DRATINI,    SPECIES_BAGON,      SPECIES_AXEW },
    [TYPE_DARK]     = { SPECIES_HOUNDOUR,   SPECIES_ZORUA,      SPECIES_SCRAGGY },
    [TYPE_FAIRY]    = { SPECIES_TOGEPI,     SPECIES_FLABEBE,    SPECIES_FIDOUGH },
};

// Two catchable species per type, mixed into the grass before the first gym.
const u16 gMonotypeEarlyWildMons[NUMBER_OF_MON_TYPES][2] =
{
    [TYPE_NORMAL]   = { SPECIES_WOOLOO,     SPECIES_BUNEARY },
    [TYPE_FIGHTING] = { SPECIES_MACHOP,     SPECIES_MAKUHITA },
    [TYPE_FLYING]   = { SPECIES_HAWLUCHA,   SPECIES_HOOTHOOT },
    [TYPE_POISON]   = { SPECIES_NIDORAN_F,  SPECIES_EKANS },
    [TYPE_GROUND]   = { SPECIES_SANDSHREW,  SPECIES_DIGLETT },
    [TYPE_ROCK]     = { SPECIES_GEODUDE,    SPECIES_ROGGENROLA },
    [TYPE_BUG]      = { SPECIES_CATERPIE,   SPECIES_SURSKIT },
    [TYPE_GHOST]    = { SPECIES_SHUPPET,    SPECIES_DUSKULL },
    [TYPE_STEEL]    = { SPECIES_KLINK,      SPECIES_PAWNIARD },
    [TYPE_FIRE]     = { SPECIES_VULPIX,     SPECIES_GROWLITHE },
    [TYPE_WATER]    = { SPECIES_POLIWAG,    SPECIES_PSYDUCK },
    [TYPE_GRASS]    = { SPECIES_ODDISH,     SPECIES_BUDEW },
    [TYPE_ELECTRIC] = { SPECIES_ELECTRIKE,  SPECIES_JOLTIK },
    [TYPE_PSYCHIC]  = { SPECIES_DROWZEE,    SPECIES_SPOINK },
    [TYPE_ICE]      = { SPECIES_SNOVER,     SPECIES_CUBCHOO },
    [TYPE_DRAGON]   = { SPECIES_GOOMY,      SPECIES_NOIBAT },
    [TYPE_DARK]     = { SPECIES_NICKIT,     SPECIES_PURRLOIN },
    [TYPE_FAIRY]    = { SPECIES_SNUBBULL,   SPECIES_CLEFFA },
};

// Mr. Stone's Egg (his thanks for the letter, about Badge 2): a strong Pokémon of your type that grows with the
// team. Flying's and Steel's cover their worst Gyms, Ghost's is the starter it lost (balance sim, Dec 2026).
const u16 gMonotypeEggMons[NUMBER_OF_MON_TYPES] =
{
    [TYPE_NORMAL]   = SPECIES_TAUROS,
    [TYPE_FIGHTING] = SPECIES_HERACROSS,
    [TYPE_FLYING]   = SPECIES_ARCHEN,
    [TYPE_POISON]   = SPECIES_VAROOM,
    [TYPE_GROUND]   = SPECIES_SWINUB,
    [TYPE_ROCK]     = SPECIES_KABUTO,
    [TYPE_BUG]      = SPECIES_HERACROSS,
    [TYPE_GHOST]    = SPECIES_SINISTEA,
    [TYPE_STEEL]    = SPECIES_DURALUDON,
    [TYPE_FIRE]     = SPECIES_LARVESTA,
    [TYPE_WATER]    = SPECIES_TIRTOUGA,
    [TYPE_GRASS]    = SPECIES_CAPSAKID,
    [TYPE_ELECTRIC] = SPECIES_ARCTOZOLT,
    [TYPE_PSYCHIC]  = SPECIES_FLITTLE,
    [TYPE_ICE]      = SPECIES_ARCTOVISH,
    [TYPE_DRAGON]   = SPECIES_JANGMO_O,
    [TYPE_DARK]     = SPECIES_DEINO,
    [TYPE_FAIRY]    = SPECIES_MAWILE,
};

// For Mr. Stone's script: the species his Egg holds (a Zigzagoon if no type is chosen).
u16 GetMonotypeEggSpecies(void)
{
    u32 type = VarGet(VAR_MONOTYPE);

    return type < NUMBER_OF_MON_TYPES && gMonotypeEggMons[type] != SPECIES_NONE ? gMonotypeEggMons[type] : SPECIES_ZIGZAGOON;
}

// Replaces Rayquaza at the top of Sky Pillar.
const u16 gMonotypeLegendaries[NUMBER_OF_MON_TYPES] =
{
    [TYPE_NORMAL]   = SPECIES_ARCEUS,
    [TYPE_FIGHTING] = SPECIES_ZAMAZENTA,
    [TYPE_FLYING]   = SPECIES_LUGIA,
    [TYPE_POISON]   = SPECIES_ETERNATUS,
    [TYPE_GROUND]   = SPECIES_LANDORUS_THERIAN,
    [TYPE_ROCK]     = SPECIES_DIANCIE,
    [TYPE_BUG]      = SPECIES_GENESECT,
    [TYPE_GHOST]    = SPECIES_GIRATINA,
    [TYPE_STEEL]    = SPECIES_DIALGA,
    [TYPE_FIRE]     = SPECIES_HO_OH,
    [TYPE_WATER]    = SPECIES_PALKIA,
    [TYPE_GRASS]    = SPECIES_ZARUDE,
    [TYPE_ELECTRIC] = SPECIES_ZEKROM,
    [TYPE_PSYCHIC]  = SPECIES_MEWTWO,
    [TYPE_ICE]      = SPECIES_KYUREM,
    [TYPE_DRAGON]   = SPECIES_RAYQUAZA,
    [TYPE_DARK]     = SPECIES_YVELTAL,
    [TYPE_FAIRY]    = SPECIES_XERNEAS,
};


#define MONOTYPE_WILD_CHANCE  40 // percent of encounters on S7 maps that are your type's (user, Dec 23; 25 before)
#define MONOTYPE_BACK_CHANCE  10 // of those 40: picks from earlier stretches
#define MONOTYPE_RARE_CHANCE  10 // of those 40, from gym 5 on (S7 segments 5-8), in grass and caves
#define MONOTYPE_RARE_SEGMENT 5
#define WATER(species) {species, TRUE}

// S7: the gym stretch a map belongs to (n = reached after n badges; pre-gym routes are 0) and its place in the
// stretch, for grass and caves and for the water. Each place has its own mix of the stretch's picks (GetPlacePicks).
// The first places of a stretch (sStretchPlaces) show all of its picks between them, so they must be easy to reach:
// Route 115's, Route 118's and New Mauville's grass needs Surf, and Mirage Tower crumbles. Those come after them.
struct MonotypePlace
{
    u16 map;
    u8 stretch;
    u8 land;
    u8 water;
};

static const u8 sStretchPlaces[NUM_BADGES + 1][2] = {{1, 1}, {4, 1}, {2, 2}, {5, 2}, {1, 1}, {2, 2}, {5, 4}, {3, 3}, {3, 1}};

static const struct MonotypePlace sPlaces[] =
{
    {MAP_ROUTE101, 0, 0, 0},
    {MAP_ROUTE102, 0, 0, 0},
    {MAP_ROUTE103, 0, 0, 0},
    {MAP_ROUTE104, 0, 0, 0},
    {MAP_PETALBURG_WOODS, 0, 0, 0},
    {MAP_ROUTE116, 0, 0, 0},
    {MAP_DEWFORD_TOWN, 1, 0, 0},
    {MAP_GRANITE_CAVE_1F, 1, 0, 0},
    {MAP_GRANITE_CAVE_B1F, 1, 1, 0},
    {MAP_GRANITE_CAVE_B2F, 1, 2, 0},
    {MAP_GRANITE_CAVE_STEVENS_ROOM, 1, 3, 0},
    {MAP_ROUTE106, 1, 0, 0},
    {MAP_ROUTE115, 1, 4, 1},
    {MAP_SLATEPORT_CITY, 2, 0, 0},
    {MAP_ROUTE109, 2, 0, 0},
    {MAP_ROUTE110, 2, 0, 1},
    {MAP_ROUTE117, 2, 1, 2},
    {MAP_ROUTE118, 2, 2, 3},
    {MAP_ROUTE112, 3, 0, 0},
    {MAP_FIERY_PATH, 3, 1, 0},
    {MAP_ROUTE113, 3, 2, 0},
    {MAP_ROUTE114, 3, 3, 0},
    {MAP_METEOR_FALLS_1F_1R, 3, 4, 1},
    {MAP_METEOR_FALLS_1F_2R, 3, 4, 1},
    {MAP_JAGGED_PASS, 3, 5, 0},
    {MAP_NEW_MAUVILLE_ENTRANCE, 3, 6, 0},
    {MAP_NEW_MAUVILLE_INSIDE, 3, 6, 0},
    {MAP_ROUTE111, 4, 0, 0},
    {MAP_MIRAGE_TOWER_1F, 4, 1, 0},
    {MAP_MIRAGE_TOWER_2F, 4, 1, 0},
    {MAP_MIRAGE_TOWER_3F, 4, 2, 0},
    {MAP_MIRAGE_TOWER_4F, 4, 2, 0},
    {MAP_ROUTE119, 5, 0, 0},
    {MAP_ROUTE120, 5, 1, 1},
    {MAP_ROUTE105, 5, 0, 2},
    {MAP_ROUTE107, 5, 0, 3},
    {MAP_ROUTE108, 5, 0, 4},
    {MAP_PETALBURG_CITY, 5, 0, 5},
    {MAP_ABANDONED_SHIP_ROOMS_B1F, 5, 0, 6},
    {MAP_ABANDONED_SHIP_HIDDEN_FLOOR_CORRIDORS, 5, 0, 6},
    {MAP_ROUTE121, 6, 0, 4},
    {MAP_ROUTE122, 6, 0, 1},
    {MAP_ROUTE123, 6, 1, 2},
    {MAP_ROUTE124, 6, 0, 3},
    {MAP_ROUTE125, 6, 0, 5},
    {MAP_ROUTE126, 6, 0, 6},
    {MAP_ROUTE127, 6, 0, 7},
    {MAP_MT_PYRE_1F, 6, 2, 0},
    {MAP_MT_PYRE_2F, 6, 2, 0},
    {MAP_MT_PYRE_3F, 6, 2, 0},
    {MAP_MT_PYRE_4F, 6, 3, 0},
    {MAP_MT_PYRE_5F, 6, 3, 0},
    {MAP_MT_PYRE_6F, 6, 3, 0},
    {MAP_MT_PYRE_EXTERIOR, 6, 4, 0},
    {MAP_MT_PYRE_SUMMIT, 6, 4, 0},
    {MAP_LILYCOVE_CITY, 6, 0, 0},
    {MAP_MOSSDEEP_CITY, 6, 0, 5},
    {MAP_SAFARI_ZONE_NORTH, 6, 7, 0},
    {MAP_SAFARI_ZONE_NORTHWEST, 6, 8, 8},
    {MAP_SAFARI_ZONE_SOUTH, 6, 5, 0},
    {MAP_SAFARI_ZONE_SOUTHWEST, 6, 6, 9},
    {MAP_SHOAL_CAVE_LOW_TIDE_ENTRANCE_ROOM, 6, 9, 10},
    {MAP_SHOAL_CAVE_LOW_TIDE_ICE_ROOM, 6, 9, 10},
    {MAP_SHOAL_CAVE_LOW_TIDE_INNER_ROOM, 6, 9, 10},
    {MAP_SHOAL_CAVE_LOW_TIDE_LOWER_ROOM, 6, 9, 10},
    {MAP_SHOAL_CAVE_LOW_TIDE_STAIRS_ROOM, 6, 9, 10},
    {MAP_MAGMA_HIDEOUT_1F, 6, 10, 0},
    {MAP_MAGMA_HIDEOUT_2F_1R, 6, 10, 0},
    {MAP_MAGMA_HIDEOUT_2F_2R, 6, 10, 0},
    {MAP_MAGMA_HIDEOUT_2F_3R, 6, 10, 0},
    {MAP_MAGMA_HIDEOUT_3F_1R, 6, 10, 0},
    {MAP_MAGMA_HIDEOUT_3F_2R, 6, 10, 0},
    {MAP_MAGMA_HIDEOUT_3F_3R, 6, 10, 0},
    {MAP_MAGMA_HIDEOUT_4F, 6, 10, 0},
    {MAP_UNDERWATER_ROUTE124, 7, 0, 8},
    {MAP_UNDERWATER_ROUTE126, 7, 0, 9},
    {MAP_SEAFLOOR_CAVERN_ENTRANCE, 7, 0, 10},
    {MAP_SEAFLOOR_CAVERN_ROOM1, 7, 0, 10},
    {MAP_SEAFLOOR_CAVERN_ROOM2, 7, 0, 10},
    {MAP_SEAFLOOR_CAVERN_ROOM3, 7, 0, 10},
    {MAP_SEAFLOOR_CAVERN_ROOM4, 7, 0, 10},
    {MAP_SEAFLOOR_CAVERN_ROOM5, 7, 0, 10},
    {MAP_SEAFLOOR_CAVERN_ROOM6, 7, 0, 10},
    {MAP_SEAFLOOR_CAVERN_ROOM7, 7, 0, 10},
    {MAP_SEAFLOOR_CAVERN_ROOM8, 7, 0, 10},
    {MAP_ROUTE128, 7, 0, 0},
    {MAP_SOOTOPOLIS_CITY, 7, 0, 1},
    {MAP_CAVE_OF_ORIGIN_ENTRANCE, 7, 1, 0},
    {MAP_CAVE_OF_ORIGIN_1F, 7, 1, 0},
    {MAP_SKY_PILLAR_1F, 7, 2, 0},
    {MAP_SKY_PILLAR_3F, 7, 2, 0},
    {MAP_SKY_PILLAR_5F, 7, 2, 0},
    {MAP_ROUTE129, 7, 0, 2},
    {MAP_ROUTE130, 7, 3, 3},
    {MAP_ROUTE131, 7, 0, 4},
    {MAP_ROUTE132, 7, 0, 5},
    {MAP_ROUTE133, 7, 0, 6},
    {MAP_ROUTE134, 7, 0, 7},
    {MAP_PACIFIDLOG_TOWN, 7, 0, 4},
    {MAP_VICTORY_ROAD_1F, 8, 0, 0},
    {MAP_VICTORY_ROAD_B1F, 8, 1, 0},
    {MAP_VICTORY_ROAD_B2F, 8, 2, 0},
    {MAP_EVER_GRANDE_CITY, 8, 0, 0},
};

static const struct MonotypePlace *GetPlace(u32 mapGroup, u32 mapNum)
{
    for (u32 i = 0; i < ARRAY_COUNT(sPlaces); i++)
    {
        if (sPlaces[i].map == ((mapGroup << 8) | mapNum))
            return &sPlaces[i];
    }
    return NULL;
}

s32 GetMonotypeMapSegment(u32 mapGroup, u32 mapNum)
{
    const struct MonotypePlace *place = GetPlace(mapGroup, mapNum);

    return place == NULL ? -1 : place->stretch;
}

static s32 GetMapSegment(void)
{
    return GetMonotypeMapSegment(gSaveBlock1Ptr->location.mapGroup, gSaveBlock1Ptr->location.mapNum);
}

// S7 picks for each type after badge n (index n - 1): land picks spawn in grass and caves, WATER picks when
// surfing or fishing, on that stretch's maps, each at some of its places, and later again (GetPlacePicks). A species
// sits in the same stretch for every type that has it, and no pick first appears after the run was given its family
// (Mr. Stone's Egg, a trial's guardian).
const struct MonotypeWildPick gMonotypeSegmentMons[NUMBER_OF_MON_TYPES][NUM_BADGES][MONOTYPE_SEGMENT_PICKS] =
{
    [TYPE_NORMAL] =
    {
        {{SPECIES_STARLY}, {SPECIES_LECHONK}, {SPECIES_LITLEO}, {SPECIES_MEOWTH}, {SPECIES_SMEARGLE}},
        {{SPECIES_MINCCINO}, {SPECIES_AUDINO}, {SPECIES_SKWOVET}, {SPECIES_CYCLIZAR}, {SPECIES_GLAMEOW}},
        {{SPECIES_SMOLIV}, {SPECIES_DUNSPARCE}, {SPECIES_DRAMPA}, {SPECIES_PIDGEY}, {SPECIES_TANDEMAUS}},
        {{SPECIES_LICKITUNG}, {SPECIES_STUFFUL}, {SPECIES_HELIOPTILE}, {SPECIES_INDEEDEE_M}, {SPECIES_DEERLING_SPRING}},
        {{SPECIES_KANGASKHAN}, {SPECIES_ZANGOOSE}, {SPECIES_AIPOM}, {SPECIES_KOMALA}},
        {{SPECIES_STANTLER}, {SPECIES_RUFFLET}, {SPECIES_MILTANK}, {SPECIES_BOUFFALANT}},
        {{SPECIES_PORYGON}, {SPECIES_CHANSEY}},
        {{SPECIES_LINOONE_GALAR}, {SPECIES_ZORUA_HISUI}},
    },
    [TYPE_FIGHTING] =
    {
        {{SPECIES_MANKEY}, {SPECIES_TYROGUE}, {SPECIES_LEDYBA}, {SPECIES_THROH}},
        {{SPECIES_MEDITITE}, {SPECIES_CRABRAWLER}, {SPECIES_FARFETCHD}, {SPECIES_FALINKS}},
        {{SPECIES_SCRAGGY}, {SPECIES_CROAGUNK}, {SPECIES_PAWMO}, {SPECIES_SAWK}},
        {{SPECIES_PANCHAM}, {SPECIES_FARFETCHD_GALAR}, {SPECIES_STUFFUL}},
        {{SPECIES_LOPUNNY}, {SPECIES_POLIWRATH}, {SPECIES_TAUROS_PALDEA_COMBAT}, {SPECIES_TAUROS_PALDEA_BLAZE}},
        {{SPECIES_BRELOOM}, {SPECIES_GALLADE}, {SPECIES_PASSIMIAN}},
        {{SPECIES_LILLIGANT_HISUI}, {SPECIES_ELECTIVIRE}, {SPECIES_CHESNAUGHT}, {SPECIES_QUAQUAVAL}},
        {{SPECIES_DECIDUEYE_HISUI}, {SPECIES_MAGMORTAR}, {SPECIES_BLAZIKEN}, {SPECIES_INFERNAPE}},
    },
    [TYPE_FLYING] =
    {
        {{SPECIES_MURKROW}, {SPECIES_HOPPIP}, {SPECIES_NOIBAT}, {SPECIES_COMBEE}, {SPECIES_SPEAROW}, {SPECIES_EMOLGA}},
        {{SPECIES_DRIFLOON}, {SPECIES_WATTREL}, {SPECIES_SQUAWKABILLY_GREEN}, {SPECIES_DUCKLETT}, {SPECIES_ORICORIO_BAILE}},
        {{SPECIES_PIDGEY}, {SPECIES_PIKIPEK}, {SPECIES_BEAUTIFLY}, {SPECIES_NINJASK}, {SPECIES_DELIBIRD}, {SPECIES_BOMBIRDIER}},
        {{SPECIES_VULLABY}, {SPECIES_YANMA}, {SPECIES_SIGILYPH}, WATER(SPECIES_MANTYKE)},
        {{SPECIES_PIDOVE}, {SPECIES_FLETCHLING}, {SPECIES_SCYTHER}, {SPECIES_CRAMORANT}},
        {{SPECIES_AERODACTYL}, {SPECIES_RUFFLET}, {SPECIES_ROTOM_FAN}},
        {{SPECIES_TOGETIC}},
        {{SPECIES_BRAVIARY_HISUI}, {SPECIES_FLAMIGO}},
    },
    [TYPE_POISON] =
    {
        {{SPECIES_WEEDLE}, {SPECIES_VENONAT}, {SPECIES_SHROODLE}, {SPECIES_TRUBBISH}},
        {{SPECIES_FOONGUS}, {SPECIES_STUNKY}, {SPECIES_BUDEW}, {SPECIES_SALANDIT}},
        {{SPECIES_BELLSPROUT}, {SPECIES_CROAGUNK}, {SPECIES_VENIPEDE}, {SPECIES_DUSTOX}},
        {{SPECIES_GLIMMET}, {SPECIES_WOOPER_PALDEA}, {SPECIES_SLOWBRO_GALAR}},
        {{SPECIES_GRIMER_ALOLA}, WATER(SPECIES_QWILFISH), WATER(SPECIES_QWILFISH_HISUI)},
        {WATER(SPECIES_SKRELP), {SPECIES_TOXEL}},
        {{SPECIES_WEEZING_GALAR}, {SPECIES_SKORUPI}},
        {{SPECIES_SNEASEL_HISUI}},
    },
    [TYPE_GROUND] =
    {
        {{SPECIES_CUBONE}, {SPECIES_MUDBRAY}},
        {{SPECIES_DIGLETT_ALOLA}, {SPECIES_HIPPOPOTAS}},
        {{SPECIES_DUNSPARCE}, {SPECIES_SILICOBRA}, {SPECIES_WORMADAM_SANDY}, {SPECIES_DIGGERSBY}},
        {{SPECIES_GOLETT}, {SPECIES_STUNFISK}, {SPECIES_WOOPER}, {SPECIES_WOOPER_PALDEA}, {SPECIES_TOEDSCOOL}},
        {{SPECIES_GLIGAR}, {SPECIES_SANDYGAST}, {SPECIES_NIDOQUEEN}, {SPECIES_STUNFISK_GALAR}},
        {{SPECIES_YAMASK_GALAR}, WATER(SPECIES_GASTRODON), {SPECIES_NIDOKING}, {SPECIES_PALPITOAD}},
        {{SPECIES_MARSHTOMP}, {SPECIES_URSALUNA}, {SPECIES_TORTERRA}},
        {{SPECIES_TYPHLOSION}},
    },
    [TYPE_ROCK] =
    {
        {{SPECIES_ROLYCOLY}, {SPECIES_KLAWF}, {SPECIES_BONSLY}},
        {{SPECIES_GEODUDE_ALOLA}, {SPECIES_BINACLE}, {SPECIES_ANORITH}, {SPECIES_TIRTOUGA}},
        {{SPECIES_LUNATONE}, {SPECIES_CARBINK}, {SPECIES_OMANYTE}, {SPECIES_LILEEP}},
        {{SPECIES_GROWLITHE_HISUI}, {SPECIES_GLIMMET}, {SPECIES_TYRUNT}},
        {WATER(SPECIES_DREDNAW), {SPECIES_DWEBBLE}, {SPECIES_MINIOR_METEOR_RED}},
        {{SPECIES_KLEAVOR}},
        {{SPECIES_GLALIE}, {SPECIES_MAGCARGO}, {SPECIES_ARCHEN}},
        {{SPECIES_AVALUGG_HISUI}, {SPECIES_AMAURA}, {SPECIES_SHUCKLE}},
    },
    [TYPE_BUG] =
    {
        {{SPECIES_WEEDLE}, {SPECIES_CUTIEFLY}, {SPECIES_KRICKETOT}, {SPECIES_LEDYBA}, {SPECIES_NYMBLE}, {SPECIES_VENONAT}},
        {{SPECIES_SIZZLIPEDE}, {SPECIES_SNOM}, {SPECIES_BURMY_PLANT}, {SPECIES_SCATTERBUG_ICY_SNOW}, {SPECIES_TAROUNTULA}, {SPECIES_SPINARAK}},
        {{SPECIES_SEWADDLE}, {SPECIES_DEWPIDER}, {SPECIES_JOLTIK}, {SPECIES_PARAS}, {SPECIES_RELLOR}},
        {{SPECIES_YANMA}, {SPECIES_DURANT}},
        {{SPECIES_SCYTHER}, {SPECIES_DWEBBLE}},
        {{SPECIES_KARRABLAST}, {SPECIES_SHELMET}},
        {{SPECIES_WIMPOD}, {SPECIES_BLIPBUG}},
        {{SPECIES_FORRETRESS}, {SPECIES_SHUCKLE}},
    },
    [TYPE_GHOST] =
    {
        {{SPECIES_CORSOLA_GALAR}, {SPECIES_BRAMBLIN}, {SPECIES_HOOTHOOT}},
        {{SPECIES_PHANTUMP}, {SPECIES_DRIFLOON}, {SPECIES_SHEDINJA}, {SPECIES_POLTCHAGEIST_COUNTERFEIT}},
        {{SPECIES_YAMASK}, {SPECIES_MISDREAVUS}, {SPECIES_ORICORIO_SENSU}},
        {{SPECIES_GOLETT}},
        {{SPECIES_PUMPKABOO}, {SPECIES_SANDYGAST}, WATER(SPECIES_BASCULEGION_M)},
        {WATER(SPECIES_FRILLISH), {SPECIES_SPIRITOMB}, {SPECIES_ROTOM}, {SPECIES_YAMASK_GALAR}, WATER(SPECIES_DHELMISE)},
        {{SPECIES_HONEDGE}, {SPECIES_CERULEDGE}, {SPECIES_MAROWAK_ALOLA}, {SPECIES_DECIDUEYE}, {SPECIES_SKELEDIRGE}},
        {{SPECIES_TYPHLOSION_HISUI}, {SPECIES_GIMMIGHOUL}, {SPECIES_ANNIHILAPE}, {SPECIES_ZORUA_HISUI}},
    },
    [TYPE_STEEL] =
    {
        {{SPECIES_BRONZOR}, {SPECIES_MEOWTH_GALAR}, {SPECIES_SKARMORY}},
        {{SPECIES_FERROSEED}, {SPECIES_DIGLETT_ALOLA}, {SPECIES_TOGEDEMARU}},
        {{SPECIES_KLEFKI}, {SPECIES_CUFANT}, {SPECIES_WORMADAM_TRASH}},
        {{SPECIES_SANDSHREW_ALOLA}, {SPECIES_DURANT}},
        {{SPECIES_STUNFISK_GALAR}, {SPECIES_ORTHWORM}, {SPECIES_ESCAVALIER}},
        {{SPECIES_SCIZOR}, {SPECIES_LUCARIO}, {SPECIES_PROBOPASS}},
        {{SPECIES_STEELIX}, {SPECIES_EXCADRILL}},
        {{SPECIES_BLASTOISE}, {SPECIES_VAROOM}, {SPECIES_CORVIKNIGHT}, {SPECIES_FORRETRESS}, {SPECIES_GHOLDENGO}},
    },
    [TYPE_FIRE] =
    {
        {{SPECIES_FENNEKIN}, {SPECIES_LITLEO}},
        {{SPECIES_SIZZLIPEDE}, {SPECIES_DARUMAKA}, {SPECIES_ORICORIO_BAILE}},
        {{SPECIES_TURTONATOR}, {SPECIES_PANSEAR}, {SPECIES_HOUNDOUR}, {SPECIES_FLETCHINDER}},
        {{SPECIES_HEATMOR}, {SPECIES_GROWLITHE_HISUI}, {SPECIES_CARKOL}},
        {{SPECIES_MAGBY}, {SPECIES_LITWICK}, {SPECIES_TAUROS_PALDEA_BLAZE}},
        {{SPECIES_PONYTA}, {SPECIES_CHARCADET}, {SPECIES_ROTOM_HEAT}},
        {{SPECIES_MAROWAK_ALOLA}, {SPECIES_FLAREON}},
        {{SPECIES_TYPHLOSION_HISUI}},
    },
    [TYPE_WATER] =
    {
        {{SPECIES_BUIZEL}, WATER(SPECIES_SHELLDER), {SPECIES_SURSKIT}, {SPECIES_TYMPOLE}, WATER(SPECIES_MAREANIE), {SPECIES_WIGLETT}},
        {{SPECIES_KRABBY}, WATER(SPECIES_REMORAID), {SPECIES_SHELLOS_WEST}, {SPECIES_DUCKLETT}, WATER(SPECIES_ARROKUDA), WATER(SPECIES_TATSUGIRI_CURLY)},
        {{SPECIES_FROAKIE}, {SPECIES_OMANYTE}, WATER(SPECIES_FEEBAS), {SPECIES_DEWPIDER}, {SPECIES_CHEWTLE}, WATER(SPECIES_FINIZEN)},
        {{SPECIES_WOOPER}, {SPECIES_KABUTO}, WATER(SPECIES_MANTYKE), WATER(SPECIES_CLAUNCHER)},
        {WATER(SPECIES_LAPRAS), WATER(SPECIES_QWILFISH), {SPECIES_DRACOVISH}, WATER(SPECIES_VELUZA)},
        {{SPECIES_SLOWPOKE}, WATER(SPECIES_FRILLISH), WATER(SPECIES_DONDOZO), {SPECIES_ROTOM_WASH}},
        {{SPECIES_WIMPOD}},
        {{SPECIES_VAPOREON}},
    },
    [TYPE_GRASS] =
    {
        {{SPECIES_SNIVY}, {SPECIES_BOUNSWEET}, {SPECIES_APPLIN}, {SPECIES_HOPPIP}, {SPECIES_MORELULL}},
        {{SPECIES_SKIDDO}, {SPECIES_FOMANTIS}, {SPECIES_FOONGUS}, {SPECIES_PHANTUMP}, {SPECIES_POLTCHAGEIST_COUNTERFEIT}, {SPECIES_PETILIL}},
        {{SPECIES_BELLSPROUT}, {SPECIES_COTTONEE}, {SPECIES_SEWADDLE}, {SPECIES_SMOLIV}, {SPECIES_SNOVER}, {SPECIES_LILEEP}},
        {{SPECIES_TOEDSCOOL}, {SPECIES_MARACTUS}, {SPECIES_DEERLING_SPRING}, {SPECIES_CARNIVINE}},
        {{SPECIES_EXEGGUTOR_ALOLA}, {SPECIES_PUMPKABOO}, {SPECIES_VOLTORB_HISUI}},
        {{SPECIES_POLITOED}, WATER(SPECIES_DHELMISE), {SPECIES_EXEGGCUTE}, {SPECIES_ROTOM_MOW}},
        {{SPECIES_TANGELA}, {SPECIES_LILLIGANT_HISUI}},
        {{SPECIES_DECIDUEYE_HISUI}, {SPECIES_LEAFEON}},
    },
    [TYPE_ELECTRIC] =
    {
        {{SPECIES_PAWMI}, {SPECIES_BLITZLE}, {SPECIES_EMOLGA}, {SPECIES_MORPEKO_FULL_BELLY}},
        {{SPECIES_YAMPER}, {SPECIES_TADBULB}, {SPECIES_DEDENNE}, {SPECIES_TOGEDEMARU}, {SPECIES_WATTREL}},
        {{SPECIES_TYNAMO}, {SPECIES_PINCURCHIN}, {SPECIES_PACHIRISU}, {SPECIES_ORICORIO_POM_POM}},
        {{SPECIES_HELIOPTILE}, {SPECIES_STUNFISK}, {SPECIES_DRACOZOLT}},
        {{SPECIES_ELEKID}, {SPECIES_VOLTORB_HISUI}},
        {{SPECIES_TOXEL}},
        {{SPECIES_RAICHU_ALOLA}, {SPECIES_JOLTEON}},
        {{SPECIES_CHARJABUG}, {SPECIES_GRAVELER_ALOLA}},
    },
    [TYPE_PSYCHIC] =
    {
        {{SPECIES_ESPURR}, {SPECIES_GOTHITA}, {SPECIES_MIME_JR}, {SPECIES_SMOOCHUM}, {SPECIES_BRONZOR}},
        {{SPECIES_BUTTERFREE}, {SPECIES_MEDITITE}, {SPECIES_SLOWPOKE_GALAR}, {SPECIES_MUNNA}, {SPECIES_WOOBAT}},
        {{SPECIES_INKAY}, {SPECIES_LUNATONE}, {SPECIES_DOTTLER}, {SPECIES_RABSCA}},
        {{SPECIES_SIGILYPH}, {SPECIES_INDEEDEE}, {SPECIES_ORICORIO_PAU}, WATER(SPECIES_BRUXISH)},
        {{SPECIES_ELGYEM}, {SPECIES_PONYTA_GALAR}, {SPECIES_ORANGURU}, WATER(SPECIES_VELUZA)},
        {{SPECIES_SLOWPOKE}, {SPECIES_EXEGGCUTE}, {SPECIES_ARMAROUGE}},
        {{SPECIES_STARMIE}, {SPECIES_RAICHU_ALOLA}, {SPECIES_MR_MIME_GALAR}},
        {{SPECIES_BRAVIARY_HISUI}, {SPECIES_DELPHOX}},
    },
    [TYPE_ICE] =
    {
        {{SPECIES_VANILLITE}, {SPECIES_SMOOCHUM}, {SPECIES_SENTRET}},
        {{SPECIES_SNOM}, {SPECIES_BERGMITE}, {SPECIES_EISCUE_ICE}, {SPECIES_MINUN}},
        {{SPECIES_CRYOGONAL}, {SPECIES_DELIBIRD}, {SPECIES_CRABOMINABLE}},
        {{SPECIES_SANDSHREW_ALOLA}, {SPECIES_DARUMAKA_GALAR}},
        {{SPECIES_SNEASEL}, WATER(SPECIES_LAPRAS), {SPECIES_ARCTOZOLT}},
        {{SPECIES_VULPIX_ALOLA}, {SPECIES_CETODDLE}, {SPECIES_ROTOM_FROST}},
        {{SPECIES_MR_MIME_GALAR}, {SPECIES_RAICHU}, WATER(SPECIES_CLOYSTER), WATER(SPECIES_DEWGONG)},
        {{SPECIES_AVALUGG_HISUI}},
    },
    [TYPE_DRAGON] =
    {
        {{SPECIES_DRUDDIGON}, {SPECIES_APPLIN}},
        {{SPECIES_CYCLIZAR}, WATER(SPECIES_TATSUGIRI)},
        {{SPECIES_TURTONATOR}, {SPECIES_DRAMPA}},
        {{SPECIES_TYRUNT}, {SPECIES_DRACOZOLT}, WATER(SPECIES_HUNTAIL)},
        {{SPECIES_EXEGGUTOR_ALOLA}, {SPECIES_DURALUDON}, {SPECIES_DRACOVISH}},
        {{SPECIES_AMPHAROS}, {SPECIES_SLIGGOO_HISUI}},
        {{SPECIES_VIBRAVA}, {SPECIES_SERPERIOR}, WATER(SPECIES_KINGDRA)},
        {{SPECIES_CHARIZARD}, {SPECIES_SCEPTILE}},
    },
    [TYPE_DARK] =
    {
        {{SPECIES_ZIGZAGOON_GALAR}, {SPECIES_MURKROW}, {SPECIES_RATTATA_ALOLA}, {SPECIES_MORPEKO_FULL_BELLY}},
        {{SPECIES_IMPIDIMP}, {SPECIES_STUNKY}, {SPECIES_MEOWTH_ALOLA}, {SPECIES_SPINARAK}},
        {{SPECIES_MASCHIFF}, {SPECIES_INKAY}, {SPECIES_PAWNIARD}, {SPECIES_BOMBIRDIER}},
        {{SPECIES_SANDILE}, {SPECIES_VULLABY}, {SPECIES_LOKIX}},
        {{SPECIES_SNEASEL}, {SPECIES_GRIMER_ALOLA}, WATER(SPECIES_QWILFISH_HISUI)},
        {{SPECIES_LUXRAY}, {SPECIES_SPIRITOMB}, {SPECIES_CACTURNE}, {SPECIES_CRAWDAUNT}},
        {{SPECIES_SAMUROTT_HISUI}, {SPECIES_UMBREON}, {SPECIES_PANGORO}},
        {{SPECIES_FERALIGATR}, {SPECIES_INCINEROAR}, {SPECIES_MEOWSCARADA}},
    },
    [TYPE_FAIRY] =
    {
        {{SPECIES_CUTIEFLY}, {SPECIES_SWIRLIX}, {SPECIES_MIME_JR}, {SPECIES_MORELULL}},
        {{SPECIES_TINKATINK}, {SPECIES_IMPIDIMP}, {SPECIES_DEDENNE}, {SPECIES_MILCERY}},
        {{SPECIES_COTTONEE}, {SPECIES_CARBINK}, {SPECIES_MISDREAVUS}, {SPECIES_KLEFKI}},
        {{SPECIES_MIMIKYU}, {SPECIES_BELLOSSOM}},
        {{SPECIES_NINETALES}, {SPECIES_COMFEY}, {SPECIES_NINETALES_ALOLA}},
        {{SPECIES_SPRITZEE}, {SPECIES_SYLVEON}},
        {{SPECIES_WEEZING_GALAR}, WATER(SPECIES_MILOTIC)},
        {{SPECIES_RAPIDASH}, {SPECIES_MEGANIUM}, {SPECIES_HATTERENE}},
    },
};

// Rares from gym 5, besides the two starters you didn't pick.
const u16 gMonotypeRareMons[NUMBER_OF_MON_TYPES][MONOTYPE_RARE_PICKS] =
{
    [TYPE_GROUND] = {SPECIES_GIBLE},
    [TYPE_ROCK] = {SPECIES_LARVITAR},
    [TYPE_GHOST] = {SPECIES_DREEPY},
    [TYPE_STEEL] = {SPECIES_BELDUM},
    [TYPE_FIRE] = {SPECIES_CHIMCHAR, SPECIES_TEPIG, SPECIES_LITTEN, SPECIES_SCORBUNNY, SPECIES_FUECOCO},
    [TYPE_WATER] = {SPECIES_PIPLUP, SPECIES_OSHAWOTT, SPECIES_POPPLIO, SPECIES_SOBBLE, SPECIES_QUAXLY},
    [TYPE_GRASS] = {SPECIES_BULBASAUR, SPECIES_TURTWIG, SPECIES_ROWLET, SPECIES_CHESPIN, SPECIES_SPRIGATITO},
    [TYPE_PSYCHIC] = {SPECIES_BELDUM},
    [TYPE_ICE] = {SPECIES_FRIGIBAX, SPECIES_PIPLUP},
    [TYPE_DRAGON] = {SPECIES_GIBLE, SPECIES_DEINO, SPECIES_JANGMO_O, SPECIES_DREEPY, SPECIES_FRIGIBAX},
    [TYPE_DARK] = {SPECIES_DEINO},
};

const u8 gText_MonotypeWrongType[] = _("It wouldn't match your type!{PAUSE_UNTIL_PRESS}");
const u8 gText_MonotypeEvoWarning[] = _("What?\n{STR_VAR_1} is evolving!\pIf it evolves, it will leave\nyour party. Hold B to stop it!");
const u8 gText_MonotypeEvoSentToPC[] = _("{STR_VAR_2} doesn't match your\ntype, so it went to the PC.\p");
const u8 gText_MonotypeEvoLastMon[] = _("{STR_VAR_2} doesn't match your\ntype, but it's your last one.\pIt will stay in your party.\p");
const u8 gText_MonotypeStoneWarning[] = _("If {STR_VAR_1} evolves, it will\nleave your party. Use it anyway?");

static u32 GetMonotype(void)
{
    u32 type = VarGet(VAR_MONOTYPE);
    return type < NUMBER_OF_MON_TYPES ? type : TYPE_NONE;
}

static bool32 SpeciesHasType(enum Species species, u32 type)
{
    return GetSpeciesType(species, 0) == type || GetSpeciesType(species, 1) == type;
}

// Birch's first battle. Normal moves can't hit Ghosts and Ghost moves can't hit
// Normals, so a Zigzagoon stalls Ghost starters (Gastly, Sinistea): use Wurmple,
// which is also on Route 101.
enum Species GetMonotypeFirstBattleMon(void)
{
    return GetMonotype() == TYPE_GHOST ? SPECIES_WURMPLE : SPECIES_ZIGZAGOON;
}

// Wally picks your type: the Pokémon he catches in Petalburg and then leads his team with (monotype_teams.c).
// Each is in that type's early grass. Ralts is Psychic/Fairy, so those two runs keep it.
static const u16 sWallyMons[NUMBER_OF_MON_TYPES] =
{
    [TYPE_NONE]     = SPECIES_RALTS,
    [TYPE_NORMAL]   = SPECIES_BUNEARY,
    [TYPE_FIGHTING] = SPECIES_MAKUHITA,
    [TYPE_FLYING]   = SPECIES_HOOTHOOT,
    [TYPE_POISON]   = SPECIES_EKANS,
    [TYPE_GROUND]   = SPECIES_SANDSHREW,
    [TYPE_ROCK]     = SPECIES_ROGGENROLA,
    [TYPE_BUG]      = SPECIES_SURSKIT,
    [TYPE_GHOST]    = SPECIES_SHUPPET,
    [TYPE_STEEL]    = SPECIES_PAWNIARD,
    [TYPE_FIRE]     = SPECIES_VULPIX,
    [TYPE_WATER]    = SPECIES_POLIWAG,
    [TYPE_GRASS]    = SPECIES_BUDEW,
    [TYPE_ELECTRIC] = SPECIES_ELECTRIKE,
    [TYPE_PSYCHIC]  = SPECIES_RALTS,
    [TYPE_ICE]      = SPECIES_SNOVER,
    [TYPE_DRAGON]   = SPECIES_GOOMY,
    [TYPE_DARK]     = SPECIES_PURRLOIN,
    [TYPE_FAIRY]    = SPECIES_RALTS,
};

enum Species GetMonotypeWallyMon(void)
{
    return sWallyMons[GetMonotype()];
}

// Before a type is picked, everything is allowed.
bool32 IsSpeciesAllowedInParty(enum Species species)
{
    u32 type = GetMonotype();
    return type == TYPE_NONE || SpeciesHasType(species, type);
}

// Eggs count by their species.
bool32 IsBoxMonAllowedInParty(struct BoxPokemon *boxMon)
{
    return IsSpeciesAllowedInParty(GetBoxMonData(boxMon, MON_DATA_SPECIES));
}

// Unlike IsSpeciesAllowedInParty, FALSE before a type is picked.
bool32 IsMonotypeSpecies(enum Species species)
{
    u32 type = GetMonotype();
    return type != TYPE_NONE && SpeciesHasType(species, type);
}

// In battle, form and type changes never affect the party rule.
static bool32 DropsMonotype(enum Species species, enum Species targetSpecies)
{
    return !gMain.inBattle && IsSpeciesAllowedInParty(species) && !IsSpeciesAllowedInParty(targetSpecies);
}

static bool32 IsPlayerPartyBoxMon(struct BoxPokemon *boxMon)
{
    for (u32 i = 0; i < PARTY_SIZE; i++)
    {
        if (boxMon == &gParties[B_TRAINER_PLAYER][i].box)
            return TRUE;
    }
    return FALSE;
}

// A party Pokémon can't change into a form that drops your type (a Rotom appliance on a Ghost run, etc.).
bool32 IsPartyFormChangeBlocked(struct BoxPokemon *boxMon, enum Species targetSpecies)
{
    return IsPlayerPartyBoxMon(boxMon) && DropsMonotype(GetBoxMonData(boxMon, MON_DATA_SPECIES), targetSpecies);
}

// A party Pokémon can't hold an item that would change it into such a form (a plate on a Normal run's Arceus).
bool32 IsHeldItemBlockedByMonotype(struct Pokemon *mon, enum Item item)
{
    struct Pokemon withItem = *mon;

    SetMonData(&withItem, MON_DATA_HELD_ITEM, &item);
    return DropsMonotype(GetMonData(mon, MON_DATA_SPECIES), GetFormChangeTargetSpecies(&withItem, FORM_CHANGE_ITEM_HOLD));
}

enum MonotypeEvoResult GetMonotypeEvolutionResult(u32 partyId, enum Species postEvoSpecies)
{
    if (IsSpeciesAllowedInParty(postEvoSpecies))
        return MONOTYPE_EVO_STAYS;

    for (u32 i = 0; i < PARTY_SIZE; i++)
    {
        struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][i];

        if (i != partyId
         && GetMonData(mon, MON_DATA_SPECIES) != SPECIES_NONE
         && !GetMonData(mon, MON_DATA_IS_EGG)
         && GetMonData(mon, MON_DATA_HP) != 0)
            return CheckFreePokemonStorageSpace() ? MONOTYPE_EVO_TO_PC : MONOTYPE_EVO_STAYS;
    }
    return MONOTYPE_EVO_STAYS_LAST;
}

// Removes a party slot's bit and shifts the higher slots down, like CompactPartySlots does to the party.
static u8 RemovePartySlotBit(u8 bits, u32 partyId)
{
    return (bits & ((1u << partyId) - 1)) | ((bits >> (partyId + 1)) << partyId);
}

// The Pokémon stays in the party if the PC is full.
void SendPartyMonToPC(u32 partyId)
{
    struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][partyId];

    if (CopyMonToPC(mon) == MON_CANT_GIVE)
        return;
    ZeroMonData(mon);
    CompactPartySlots();
    CalculatePlayerPartyCount();
    // The evolution loops track party slots in these bitmasks, so they shift with the party.
    gTriedEvolving = RemovePartySlotBit(gTriedEvolving, partyId);
    gLeveledUpInBattle = RemovePartySlotBit(gLeveledUpInBattle, partyId);
}

// Special, run after an in-game trade: sends a received off-type mon to the PC.
void SendTradedMonToPCIfNotMonotype(void)
{
    if (gSpecialVar_0x8004 >= PARTY_SIZE) // traded from the PC, so it's already there
        return;
    if (IsBoxMonAllowedInParty(&gParties[B_TRAINER_PLAYER][gSpecialVar_0x8004].box) || CalculatePlayerPartyCount() == 1)
        return;
    SendPartyMonToPC(gSpecialVar_0x8004);
}

enum Species GetMonotypeStarter(u32 starterId)
{
    return gMonotypeStarters[GetMonotype()][starterId];
}

// S7 level rule: evolved forms are raised to the level their family reaches them at.
u32 GetMonotypeWildMinLevel(enum Species species)
{
    u32 level = 1;
    enum Species preEvo;

    for (; (preEvo = GetSpeciesPreEvolution(species)) != SPECIES_NONE; species = preEvo)
    {
        const struct Evolution *evolutions = GetSpeciesEvolutions(preEvo);
        for (u32 i = 0; evolutions[i].method != EVOLUTIONS_END; i++)
        {
            if (evolutions[i].targetSpecies == species && evolutions[i].method == EVO_LEVEL)
                level = max(level, evolutions[i].param);
        }
    }
    return level;
}

// Only evolutions at a set level count, so a wild Karrablast doesn't become Escavalier because you carry a Shelmet.
static enum Species GetWildLevelEvolution(struct Pokemon *mon, enum Species species, u32 type)
{
    const struct Evolution *evolutions = GetSpeciesEvolutions(species);
    u32 level = GetMonData(mon, MON_DATA_LEVEL);
    bool32 canStopEvo;

    for (u32 i = 0; evolutions != NULL && evolutions[i].method != EVOLUTIONS_END; i++)
    {
        if (evolutions[i].method == EVO_LEVEL && evolutions[i].param != 0 && evolutions[i].param <= level
         && SpeciesHasType(evolutions[i].targetSpecies, type)
         && DoesMonMeetAdditionalConditions(mon, evolutions[i].params, NULL, PARTY_SLOT_NONE, &canStopEvo, CHECK_EVO))
            return evolutions[i].targetSpecies;
    }
    return SPECIES_NONE;
}

// The strongest Pokémon ahead: each Gym's ace, and the Elite Four's first after Badge 8.
static const u8 sNextAces[NUM_BADGES + 1] = {13, 18, 25, 33, 34, 42, 50, 55, 63};

static u32 CountBadges(void)
{
    u32 badges = 0;

    for (u32 i = 0; i < NUM_BADGES; i++)
        badges += FlagGet(FLAG_BADGE01_GET + i);
    return badges;
}

// Less grinding before the first three Gyms (user, Dec 23): a Pokémon below the next Gym's ace gets double
// experience until Badge 3. It ends at the ace, so it brings a team level and no further; there is no cap.
u32 GetMonotypeExp(u32 level, u32 exp)
{
    u32 badges = CountBadges();

    if (GetMonotype() == TYPE_NONE || badges >= 3 || level >= sNextAces[badges])
        return exp;
    return exp * 2;
}

// Wild levels follow the team (user, Dec 18): a wild Pokémon is never more than 4 levels under the party's
// strongest, up to 2 under the next Gym's ace (the Elite Four's first after Badge 8), or 8 under it for the three
// Leaders raised on Dec 23 (user: Winona, Tate and Liza, Juan). A catch joins near the
// team, and after a loss there is somewhere to train. It only raises. (Agents' logs: Roxanne was met with a
// Lv16 starter and Lv10 catches, and lost 46 times in 62.)
static u32 GetTeamWildLevel(u32 level)
{
    u32 best = 0, badges = CountBadges();

    if (GetMonotype() == TYPE_NONE)
        return level;
    for (u32 i = 0; i < PARTY_SIZE; i++)
    {
        u32 species = GetMonData(&gParties[B_TRAINER_PLAYER][i], MON_DATA_SPECIES_OR_EGG);

        if (species != SPECIES_NONE && species != SPECIES_EGG)
            best = max(best, GetMonData(&gParties[B_TRAINER_PLAYER][i], MON_DATA_LEVEL));
    }
    if (best <= 4)
        return level;
    return max(level, min(best - 4, sNextAces[badges] - (badges >= 5 && badges < NUM_BADGES ? 8u : 2u)));
}

// The level a wild Pokémon appears at: the team's rule, but not raised past the level before its own
// evolution (user, Dec 18): no Lv30 Zigzagoon. The type's picks evolve instead (CreateMonotypePoolMon).
u32 GetMonotypeWildLevel(enum Species species, u32 level)
{
    u32 raised = GetTeamWildLevel(level);
    const struct Evolution *evolutions = GetSpeciesEvolutions(species);

    for (u32 i = 0; evolutions != NULL && evolutions[i].method != EVOLUTIONS_END; i++)
    {
        if (evolutions[i].method == EVO_LEVEL && evolutions[i].param != 0)
            raised = min(raised, max(level, (u32)evolutions[i].param - 1));
    }
    return raised;
}

// S7 level rule: the pick at this level (raised for evolved forms), evolved as far as level-up allows: a
// Lv 25 Pidgey is a Pidgeotto. It is left in the enemy party's first slot; returns what it became.
enum Species CreateMonotypePoolMon(enum Species species, u32 level)
{
    struct Pokemon *mon = &gParties[B_TRAINER_OPPONENT_A][0];
    enum Species target;
    bool32 evolved = FALSE;

    CreateWildMon(species, max(level, GetMonotypeWildMinLevel(species)));
    while ((target = GetWildLevelEvolution(mon, species, GetMonotype())) != SPECIES_NONE)
    {
        species = target;
        SetMonData(mon, MON_DATA_SPECIES, &species);
        evolved = TRUE;
    }
    if (evolved) // same personality (nature, gender), with the evolved species' stats and moves
    {
        CreateMonWithIVs(mon, species, GetMonData(mon, MON_DATA_LEVEL), GetMonData(mon, MON_DATA_PERSONALITY), OTID_STRUCT_PLAYER_ID, USE_RANDOM_IVS);
        GiveMonInitialMoveset(mon);
    }
    return species;
}

// A wild pick: the level rule, except that P1's early mons keep their slot's level and form.
void CreateMonotypeWildMon(enum Species species, u32 level)
{
    u32 raised = GetTeamWildLevel(level);

    if (GetMapSegment() == 0 && raised == level)
        CreateWildMon(species, level);
    else
        CreateMonotypePoolMon(species, raised); // raised to the team: evolved as far as that level allows
}

// New Game+ (user, Dec 18): the types finished on this save, a bit per type: those carried over from earlier
// runs and, once the player is the Champion, the one played now. The trainer card shows them.
u32 GetMonotypeFinishedTypes(void)
{
    u32 done = VarGet(VAR_MONOTYPE_DONE_LO) | (VarGet(VAR_MONOTYPE_DONE_HI) << 16);

    if (FlagGet(FLAG_SYS_GAME_CLEAR) && GetMonotype() != TYPE_NONE)
        done |= 1 << GetMonotype();
    return done;
}

// Special: TRUE on a replay (a type was finished before this run began): scenes with no type in them are cut short.
bool8 IsMonotypeReplay(void)
{
    return VarGet(VAR_MONOTYPE_DONE_LO) != 0 || VarGet(VAR_MONOTYPE_DONE_HI) != 0;
}

// Special: Prof. Birch restarts the study. His speech runs again (type, look, name), then a new game begins
// that keeps the Pokédex, the finished types, the play time and the trainer ID (NewGameInitData).
void StartMonotypeNewGamePlus(void)
{
    SetMainCallback2(CB2_MonotypeNewGamePlus);
}

// Emerald's four in-game trades stay inside the player's type (user, Dec 18): each asks for a common Pokémon
// from the start of the game and gives one from further on: Rustboro one from the second stretch, Fortree and
// Pacifidlog one from the last two stretches, the Battle Frontier the type's Egg species. It comes at the level
// of the Pokémon given for it. One rule for every type.
bool32 GetMonotypeTrade(u32 trade, u16 *give, u16 *want)
{
    static const u8 sGive[] = {1, 6, 7}; // rows of gMonotypeSegmentMons
    u32 type = GetMonotype();

    if (type == TYPE_NONE || trade > ARRAY_COUNT(sGive))
        return FALSE;
    if (trade < 2)
        *want = gMonotypeEarlyWildMons[type][trade];
    else
        *want = gMonotypeSegmentMons[type][0][trade - 2].species;
    if (*want == SPECIES_NONE)
        *want = gMonotypeSegmentMons[type][0][0].species; // a first stretch with one pick
    *give = trade == ARRAY_COUNT(sGive) ? gMonotypeEggMons[type] : gMonotypeSegmentMons[type][sGive[trade]][0].species;
    return *want != SPECIES_NONE && *give != SPECIES_NONE && *want != *give;
}

// Before gym 1 your type's early mons (land only), then each stretch's picks for this habitat.
static u32 GetSegmentPicks(u32 type, s32 segment, bool32 water, u16 *dst)
{
    u32 count = 0;

    if (segment == 0)
    {
        if (!water)
        {
            dst[count++] = gMonotypeEarlyWildMons[type][0];
            dst[count++] = gMonotypeEarlyWildMons[type][1];
        }
        return count;
    }
    for (u32 i = 0; i < MONOTYPE_SEGMENT_PICKS; i++)
    {
        const struct MonotypeWildPick *pick = &gMonotypeSegmentMons[type][segment - 1][i];
        if (pick->species != SPECIES_NONE && pick->waterOnly == water)
            dst[count++] = pick->species;
    }
    return count;
}

// How many of a stretch's picks one place shows: at least two (one if there are only two, so that no two places are
// alike), and enough for the stretch's first places to show them all.
static u32 GetPlaceShare(u32 count, u32 places)
{
    u32 share = (count + places - 1) / places;

    return count <= 2 ? max(share, min(count, 1)) : max(share, 2);
}

// Every place has its own mix: some of its stretch's own picks and (back) a few from the stretches before, which
// take turns from place to place. Fixed per map, so DexNav and the mentor's hints hold.
static u32 GetPlacePicks(u32 type, const struct MonotypePlace *place, bool32 water, bool32 back, u16 *dst)
{
    u16 all[2 + NUM_BADGES * MONOTYPE_SEGMENT_PICKS];
    u32 count = 0, share, start, at = water ? place->water : place->land, places = sStretchPlaces[place->stretch][water];

    if (!back)
    {
        count = GetSegmentPicks(type, place->stretch, water, all);
        share = GetPlaceShare(count, places);
        start = at * share;
    }
    else
    {
        for (u32 segment = 0; segment < place->stretch; segment++)
            count += GetSegmentPicks(type, segment, water, all + count);
        share = min(count, water ? MONOTYPE_BACK_PICKS_WATER : MONOTYPE_BACK_PICKS);
        start = at * share + place->stretch;
    }
    if (share != 0 && count % share == 0)
        start += at * share / count; // or the places after the first lap would repeat it
    for (u32 i = 0; i < share; i++)
        dst[i] = all[(start + i) % count];
    return share;
}

// The starters you didn't pick, then the type's other rares.
static u32 GetRareMons(u32 type, u16 *dst)
{
    u32 count = 0;

    for (u32 i = 0; i < 3; i++)
    {
        if (i != VarGet(VAR_STARTER_MON))
            dst[count++] = gMonotypeStarters[type][i];
    }
    for (u32 i = 0; i < MONOTYPE_RARE_PICKS && gMonotypeRareMons[type][i] != SPECIES_NONE; i++)
        dst[count++] = gMonotypeRareMons[type][i];
    return count;
}

// The rares take turns too: three at each place.
static u32 GetPlaceRares(u32 type, const struct MonotypePlace *place, u16 *dst)
{
    u16 all[2 + MONOTYPE_RARE_PICKS];
    u32 count = GetRareMons(type, all), share = min(count, MONOTYPE_PLACE_RARES);

    for (u32 i = 0; i < share; i++)
        dst[i] = all[((place->land + place->stretch) * share + i) % count];
    return share;
}

// Every species your type adds to this map's encounters in this habitat (for DexNav). dst holds MONOTYPE_MAX_MAP_PICKS.
u32 GetMonotypeMapPicks(bool32 water, u16 *dst)
{
    u32 type = GetMonotype(), count;
    const struct MonotypePlace *place = GetPlace(gSaveBlock1Ptr->location.mapGroup, gSaveBlock1Ptr->location.mapNum);

    if (type == TYPE_NONE || place == NULL)
        return 0;
    count = GetPlacePicks(type, place, water, FALSE, dst);
    count += GetPlacePicks(type, place, water, TRUE, dst + count);
    if (place->stretch >= MONOTYPE_RARE_SEGMENT && !water)
        count += GetPlaceRares(type, place, dst + count);
    return count;
}

bool32 IsMonotypeMapPick(enum Species species, bool32 water)
{
    u16 picks[MONOTYPE_MAX_MAP_PICKS];
    u32 count = GetMonotypeMapPicks(water, picks);

    for (u32 i = 0; i < count; i++)
    {
        if (picks[i] == species)
            return TRUE;
    }
    return FALSE;
}

// S7: on each gym stretch's maps, 40% of grass, cave, surf and fishing encounters are your type's picks for that
// place, by habitat: 10 points are picks from earlier stretches and, from gym 5 on in grass and caves, 10 are rares.
// Before gym 1 the early routes mix in your type's early mons on land. FALSE means a normal encounter.
bool32 TryCreateMonotypeWildMon(u32 area, u32 level)
{
    u16 picks[MONOTYPE_MAX_MAP_PICKS];
    u32 type = GetMonotype(), roll, count;
    const struct MonotypePlace *place = GetPlace(gSaveBlock1Ptr->location.mapGroup, gSaveBlock1Ptr->location.mapNum);
    bool32 water = area != WILD_AREA_LAND, back;

    if (type == TYPE_NONE || place == NULL || (area != WILD_AREA_LAND && area != WILD_AREA_WATER && area != WILD_AREA_FISHING))
        return FALSE;
    roll = Random() % 100;
    if (roll >= MONOTYPE_WILD_CHANCE)
        return FALSE;
    if (place->stretch >= MONOTYPE_RARE_SEGMENT && roll < MONOTYPE_RARE_CHANCE && !water)
    {
        count = GetPlaceRares(type, place, picks);
    }
    else
    {
        back = roll >= MONOTYPE_WILD_CHANCE - MONOTYPE_BACK_CHANCE;
        count = GetPlacePicks(type, place, water, back, picks);
        if (count == 0) // nothing of the one kind in this habitat: the other
            count = GetPlacePicks(type, place, water, !back, picks);
    }
    if (count == 0)
        return FALSE;
    CreateMonotypeWildMon(picks[Random() % count], level);
    return TRUE;
}

// Tailored bosses (2026-12-12). A boss's first two Pokémon are swap-in slots: against some types they are
// replaced by a pair the boss lists after its own team in trainers.party ("Party Size" says where the team
// ends; up to three pairs follow). By convention the first pair is harder (for types that beat the boss too
// easily), the second softer (for types the boss walls) and the third whatever that boss still needs. Every
// type is placed by the same rule, its win rate in the T2 simulator, not by the type chart alone: check the
// lists with agents/sim/bands.py after each run, and the real teams with agents/sim/boss_teams.py. A boss's own
// first two should be its strongest Pokémon after the ace, so that a soft pair takes real pressure off.
#define T(type) (1 << TYPE_##type)
static const struct
{
    u16 trainerId;
    u16 rematchId; // a Gym Leader's rematch team after the League: its pairs face the same types
    u32 pairTypes[4]; // the types that face the 1st, 2nd, 3rd and 4th pair
    u32 levelUpTypes; // the types its whole team is a level higher against (first fight; user, Dec 17: over 90%)
} sMonotypeBosses[] =
{
    {TRAINER_ROXANNE_1, TRAINER_ROXANNE_5, {T(FIGHTING) | T(STEEL) | T(ROCK) | T(GRASS) | T(ICE), T(FLYING) | T(NORMAL), T(WATER) | T(GROUND) | T(DRAGON)}, T(ICE) | T(STEEL) | T(POISON)},
    {TRAINER_BRAWLY_1, TRAINER_BRAWLY_5, {T(FLYING) | T(FAIRY) | T(BUG) | T(STEEL) | T(GRASS) | T(WATER), T(ROCK), T(POISON) | T(FIRE)}, T(FLYING) | T(FAIRY) | T(BUG) | T(PSYCHIC)},
    {TRAINER_WATTSON_1, TRAINER_WATTSON_5, {T(GRASS) | T(DRAGON) | T(ELECTRIC) | T(POISON) | T(BUG) | T(FIGHTING), T(FLYING) | T(WATER), T(GROUND)}},
    {TRAINER_FLANNERY_1, TRAINER_FLANNERY_5, {T(WATER) | T(DRAGON) | T(FAIRY), T(STEEL) | T(ICE) | T(BUG) | T(GRASS), T(ROCK)}},
    {TRAINER_NORMAN_1, TRAINER_NORMAN_5, {T(ROCK) | T(FIGHTING) | T(STEEL), T(PSYCHIC) | T(GROUND) | T(POISON), 0}},
    {TRAINER_WINONA_1, TRAINER_WINONA_5, {T(ELECTRIC) | T(ROCK) | T(STEEL) | T(ICE), T(GHOST) | T(PSYCHIC) | T(POISON) | T(FIGHTING), T(GRASS)}},
    {TRAINER_TATE_AND_LIZA_1, TRAINER_TATE_AND_LIZA_5, {T(DARK) | T(GHOST) | T(BUG), T(FIGHTING) | T(POISON) | T(DRAGON) | T(ROCK) | T(GROUND), 0}},
    {TRAINER_JUAN_1, TRAINER_JUAN_5, {T(GRASS) | T(WATER) | T(ICE) | T(BUG) | T(FIGHTING), T(ROCK) | T(FIRE) | T(GROUND), T(FAIRY), T(DRAGON)}},
    {TRAINER_SIDNEY, TRAINER_NONE, {T(FAIRY) | T(FIGHTING) | T(DRAGON) | T(BUG) | T(ICE), T(GHOST) | T(PSYCHIC) | T(GRASS), 0}},
    {TRAINER_PHOEBE, TRAINER_NONE, {0, T(PSYCHIC) | T(FIGHTING), 0}},
    {TRAINER_GLACIA, TRAINER_NONE, {T(BUG) | T(FIGHTING) | T(STEEL) | T(WATER), T(DRAGON) | T(FLYING) | T(GRASS) | T(GROUND), 0}},
    {TRAINER_DRAKE, TRAINER_NONE, {T(FAIRY), T(BUG) | T(FIRE) | T(FLYING) | T(ELECTRIC), 0}},
    {TRAINER_MAXIE_TERRA_CAVE, TRAINER_NONE, {0}}, // the weather caves: no pairs, only sMonotypeSwaps
    {TRAINER_ARCHIE_MARINE_CAVE, TRAINER_NONE, {0}},
    {TRAINER_WALLACE, TRAINER_NONE, {T(DRAGON), T(FAIRY) | T(GROUND) | T(ROCK) | T(STEEL), T(FIRE)}}, // Fire's own pair has no Rock moves and one Water move
};

// More swaps (user, Dec 19): a boss that would have to be five or more levels down against a type instead trades
// one more Pokémon of its team (`slot`) for a spare, and its level shift stays within four. The spares stand at
// the end of its list in trainers.party, after the pairs: `spare` counts from the last one (0) backwards. With
// the pair that is up to three Pokémon traded; the ace stays, but a spare may be the ace with other moves.
static const struct
{
    u16 trainerId;
    u8 slot;
    u8 spare;
    u32 types;
} sMonotypeSwaps[] =
{
    // Wattson against teams that resist or ground Electric (user, Dec 24): his last two carry fangs of other types.
    {TRAINER_WATTSON_1, 3, 1, T(GRASS) | T(DRAGON) | T(GROUND)},    // Manectric with Bite, Fire Fang and Ice Fang
    {TRAINER_WATTSON_1, 2, 0, T(GRASS) | T(DRAGON) | T(GROUND)},    // Electrike with Fire Fang
    {TRAINER_SIDNEY, 3, 0, T(PSYCHIC)},                             // Crawdaunt -> Liepard
    {TRAINER_DRAKE, 2, 1, T(BUG) | T(FIRE) | T(FIGHTING) | T(FLYING) | T(STEEL) | T(ROCK) | T(GRASS)}, // Flygon -> Dragonair
    {TRAINER_DRAKE, 4, 0, T(BUG) | T(FIRE) | T(FIGHTING) | T(FLYING) | T(STEEL) | T(ROCK) | T(GRASS)}, // Salamence without Flamethrower and Rock Slide
    {TRAINER_WALLACE, 3, 1, T(NORMAL) | T(FLYING) | T(POISON) | T(BUG) | T(PSYCHIC) | T(GROUND) | T(ROCK) | T(STEEL) | T(FIRE) | T(WATER)}, // Whiscash -> Seaking
    {TRAINER_WALLACE, 5, 0, T(NORMAL) | T(FLYING) | T(POISON) | T(BUG) | T(PSYCHIC) | T(GROUND) | T(ROCK) | T(STEEL) | T(FIRE) | T(WATER)}, // Gyarados without Waterfall and Earthquake
    {TRAINER_MAXIE_TERRA_CAVE, 1, 2, T(GRASS)},                                                  // Weezing -> Koffing
    {TRAINER_MAXIE_TERRA_CAVE, 3, 1, T(GRASS) | T(ELECTRIC) | T(FIRE) | T(POISON) | T(FLYING)}, // Torkoal -> Numel
    {TRAINER_MAXIE_TERRA_CAVE, 5, 0, T(GRASS) | T(ELECTRIC) | T(FIRE) | T(POISON) | T(FLYING)}, // Camerupt without Fire, Ground and Rock Slide
    {TRAINER_ARCHIE_MARINE_CAVE, 0, 1, T(GHOST) | T(PSYCHIC) | T(FIRE) | T(FLYING) | T(GRASS) | T(DARK) | T(GROUND)}, // Mightyena -> Grimer
    {TRAINER_ARCHIE_MARINE_CAVE, 5, 0, T(GHOST) | T(PSYCHIC) | T(FIRE) | T(FLYING) | T(GRASS) | T(DARK) | T(GROUND)}, // Sharpedo without Waterfall, Crunch and Ice Fang
};
#undef T

// The Gyms' levels against the types that won too few of their fights (user, Dec 19: every type wins 65% or more
// against every boss, read with the sim's rules of that day: the boss's party size, the mentor's TM; and no boss
// is more than four levels down: past that it trades Pokémon or moves, see sMonotypeSwaps).
// Since Dec 24 (user) the aim is first tries won by real players, for a good / even / countered type: Gyms 1 to 3 as they
// were, Gyms 4 to 6 75 / 65 / 50%, Gyms 7 and 8 70 / 55 / 40% (docs/FINDINGS.md: how the sim compares). Rows follow
// sMonotypeBosses, Roxanne to Juan; the first fight only. Written by agents/sim/floor.py.
static const s8 sGymLevelShifts[NUM_BADGES][NUMBER_OF_MON_TYPES] =
{
    // GYM SHIFTS BEGIN
    {[TYPE_DRAGON] = -1, [TYPE_FIRE] = 1, [TYPE_FLYING] = 1, [TYPE_BUG] = 1},
    {[TYPE_FIGHTING] = -1, [TYPE_POISON] = -2, [TYPE_GROUND] = -1, [TYPE_ICE] = -3, [TYPE_DARK] = -1},
    {[TYPE_FLYING] = -1, [TYPE_ROCK] = -2, [TYPE_ICE] = -3},
    {[TYPE_NORMAL] = 2, [TYPE_FIGHTING] = 1, [TYPE_FLYING] = 2, [TYPE_GROUND] = 2, [TYPE_BUG] = 2, [TYPE_GHOST] = 1, [TYPE_WATER] = -2, [TYPE_PSYCHIC] = 2, [TYPE_DRAGON] = 2, [TYPE_FAIRY] = 1, [TYPE_POISON] = -1},
    {[TYPE_FIGHTING] = 1, [TYPE_ROCK] = 1, [TYPE_GHOST] = 1, [TYPE_STEEL] = 1, [TYPE_ELECTRIC] = 1, [TYPE_PSYCHIC] = -1, [TYPE_ICE] = 1, [TYPE_DRAGON] = 1, [TYPE_FAIRY] = 1},
    {[TYPE_NORMAL] = 3, [TYPE_FIGHTING] = 1, [TYPE_FLYING] = 1, [TYPE_POISON] = 3, [TYPE_ROCK] = 3, [TYPE_BUG] = -1, [TYPE_GHOST] = 3, [TYPE_STEEL] = 3, [TYPE_FIRE] = 3, [TYPE_WATER] = 3, [TYPE_GRASS] = 2, [TYPE_ELECTRIC] = 3, [TYPE_PSYCHIC] = 3, [TYPE_ICE] = 3, [TYPE_DRAGON] = 3, [TYPE_DARK] = 2, [TYPE_FAIRY] = 3},
    {[TYPE_FIGHTING] = -1, [TYPE_FLYING] = -1, [TYPE_POISON] = 1, [TYPE_GROUND] = -1, [TYPE_ROCK] = 2, [TYPE_GHOST] = 2, [TYPE_STEEL] = 2, [TYPE_FIRE] = 1, [TYPE_WATER] = 1, [TYPE_GRASS] = 1, [TYPE_PSYCHIC] = -1, [TYPE_ICE] = 1, [TYPE_DARK] = 2, [TYPE_FAIRY] = 2},
    {[TYPE_FLYING] = -3, [TYPE_DARK] = -2, [TYPE_FIGHTING] = -1, [TYPE_GROUND] = -1, [TYPE_GRASS] = -1, [TYPE_ROCK] = -3, [TYPE_FIRE] = -2, [TYPE_STEEL] = -3, [TYPE_BUG] = 1, [TYPE_POISON] = 1, [TYPE_GHOST] = 1, [TYPE_ELECTRIC] = -1},
    // GYM SHIFTS END
};

// The League's levels against each type of player: the rival's rule (sRivalLevelShifts in monotype_teams.c), for
// the five fights that pairs alone cannot even out, because a Mega ace decides them. Each cell is placed by that
// type's sim win rate. Written by agents/sim/rival_shift.py.
// (user, Dec 24: the levels climb from Sidney to Wallace for every type, aces about 65 to 70: the first five rows were
// halved and put in order, so do not run rival_shift.py on them again)
// (user, Dec 19: Maxie and Archie in the weather caves are tailored per type like the League: the last two rows)
static const u16 sLeagueTrainers[] = {TRAINER_SIDNEY, TRAINER_PHOEBE, TRAINER_GLACIA, TRAINER_DRAKE, TRAINER_WALLACE,
                                      TRAINER_MAXIE_TERRA_CAVE, TRAINER_ARCHIE_MARINE_CAVE};
static const s8 sLeagueLevelShifts[ARRAY_COUNT(sLeagueTrainers)][NUMBER_OF_MON_TYPES] =
{
    // LEAGUE SHIFTS BEGIN
    {[TYPE_BUG] = 1, [TYPE_GHOST] = 1, [TYPE_STEEL] = 1, [TYPE_FIRE] = 1, [TYPE_WATER] = 1, [TYPE_GRASS] = 1, [TYPE_NORMAL] = 1, [TYPE_FIGHTING] = 1, [TYPE_FLYING] = 1, [TYPE_POISON] = 1, [TYPE_GROUND] = 1, [TYPE_ROCK] = 1, [TYPE_ELECTRIC] = 1, [TYPE_PSYCHIC] = -3, [TYPE_ICE] = 1, [TYPE_DRAGON] = 1, [TYPE_DARK] = 1, [TYPE_FAIRY] = 1},
    {[TYPE_BUG] = 1, [TYPE_GHOST] = 1, [TYPE_STEEL] = 1, [TYPE_FIRE] = 1, [TYPE_WATER] = 1, [TYPE_GRASS] = 1, [TYPE_NORMAL] = 1, [TYPE_FIGHTING] = 1, [TYPE_FLYING] = 1, [TYPE_POISON] = 1, [TYPE_GROUND] = 1, [TYPE_ROCK] = 1, [TYPE_ELECTRIC] = 1, [TYPE_PSYCHIC] = -3, [TYPE_ICE] = 1, [TYPE_DRAGON] = 1, [TYPE_DARK] = 1, [TYPE_FAIRY] = 1},
    {[TYPE_GHOST] = 1, [TYPE_STEEL] = 2, [TYPE_FIRE] = 2, [TYPE_WATER] = 1, [TYPE_GRASS] = -1, [TYPE_NORMAL] = -2, [TYPE_FIGHTING] = 2, [TYPE_FLYING] = -4, [TYPE_ROCK] = 2, [TYPE_ELECTRIC] = 2, [TYPE_PSYCHIC] = 1, [TYPE_ICE] = 2, [TYPE_DRAGON] = -2, [TYPE_DARK] = 2, [TYPE_FAIRY] = 1},
    {[TYPE_BUG] = 2, [TYPE_WATER] = 1, [TYPE_GRASS] = -1, [TYPE_FIGHTING] = -2, [TYPE_POISON] = -2, [TYPE_ROCK] = 2, [TYPE_ELECTRIC] = -1, [TYPE_PSYCHIC] = -1, [TYPE_ICE] = 2, [TYPE_DRAGON] = -2, [TYPE_FAIRY] = 2, [TYPE_DARK] = -1, [TYPE_STEEL] = 2, [TYPE_FLYING] = 1},
    {[TYPE_STEEL] = 1, [TYPE_FIRE] = -1, [TYPE_WATER] = -1, [TYPE_GRASS] = 2, [TYPE_NORMAL] = -1, [TYPE_FLYING] = -1, [TYPE_POISON] = 2, [TYPE_GROUND] = -2, [TYPE_ROCK] = -2, [TYPE_ELECTRIC] = 1, [TYPE_DRAGON] = -1, [TYPE_DARK] = -1, [TYPE_FAIRY] = 1, [TYPE_PSYCHIC] = -1, [TYPE_ICE] = -1},
    {[TYPE_NORMAL] = -2, [TYPE_FIGHTING] = -3, [TYPE_FLYING] = -1, [TYPE_POISON] = -3, [TYPE_GROUND] = -1, [TYPE_BUG] = -4, [TYPE_GHOST] = -2, [TYPE_STEEL] = -4, [TYPE_FIRE] = -3, [TYPE_GRASS] = -4, [TYPE_ELECTRIC] = -4, [TYPE_PSYCHIC] = -3, [TYPE_ICE] = -2, [TYPE_DARK] = -3, [TYPE_FAIRY] = -2},
    {[TYPE_NORMAL] = -4, [TYPE_FIGHTING] = -2, [TYPE_FLYING] = -3, [TYPE_POISON] = -4, [TYPE_GROUND] = -1, [TYPE_ROCK] = -4, [TYPE_BUG] = -3, [TYPE_GHOST] = -1, [TYPE_STEEL] = -4, [TYPE_FIRE] = -4, [TYPE_WATER] = -4, [TYPE_GRASS] = -4, [TYPE_ELECTRIC] = -4, [TYPE_PSYCHIC] = -2, [TYPE_ICE] = -4, [TYPE_DRAGON] = -2, [TYPE_DARK] = -4, [TYPE_FAIRY] = -4},
    // LEAGUE SHIFTS END
};

// How many levels this trainer's Pokémon gain (or, below zero, give up) against the player's type.
s32 GetMonotypeBossLevelShift(const struct Trainer *trainer)
{
    u32 type = GetMonotype();

    for (u32 i = 0; i < ARRAY_COUNT(sLeagueTrainers) && type < NUMBER_OF_MON_TYPES; i++)
    {
        if (trainer == GetTrainerStructFromId(sLeagueTrainers[i]))
            return sLeagueLevelShifts[i][type];
    }
    for (u32 i = 0; i < ARRAY_COUNT(sMonotypeBosses) && type < NUMBER_OF_MON_TYPES; i++)
    {
        if (trainer == GetTrainerStructFromId(sMonotypeBosses[i].trainerId))
            return ((sMonotypeBosses[i].levelUpTypes >> type) & 1) + (i < NUM_BADGES ? sGymLevelShifts[i][type] : 0);
    }
    return 0;
}

bool32 IsMonotypeGymRematch(const struct Trainer *trainer)
{
    for (u32 i = 0; i < ARRAY_COUNT(sMonotypeBosses); i++)
    {
        if (sMonotypeBosses[i].rematchId != TRAINER_NONE && trainer == GetTrainerStructFromId(sMonotypeBosses[i].rematchId))
            return TRUE;
    }
    return FALSE;
}

// For a tailored boss, fills in which of its listed Pokémon it sends against your type and returns TRUE.
// These bosses never use expansion's random trainer pools: the extra Pokémon in their lists are the pairs.
bool32 GetMonotypeBossParty(const struct Trainer *trainer, u32 *monIndices, u32 monsCount)
{
    u32 type = GetMonotype();

    for (u32 i = 0; i < ARRAY_COUNT(sMonotypeBosses); i++)
    {
        if (trainer != GetTrainerStructFromId(sMonotypeBosses[i].trainerId)
         && (sMonotypeBosses[i].rematchId == TRAINER_NONE || trainer != GetTrainerStructFromId(sMonotypeBosses[i].rematchId)))
            continue;
        for (u32 slot = 0; slot < monsCount; slot++)
            monIndices[slot] = slot;
        for (u32 pair = 0; pair < ARRAY_COUNT(sMonotypeBosses[i].pairTypes); pair++)
        {
            u32 first = trainer->partySize + 2 * pair;

            if ((sMonotypeBosses[i].pairTypes[pair] & (1 << type)) && first + 1 < trainer->poolSize && monsCount >= 2)
            {
                monIndices[0] = first;
                monIndices[1] = first + 1;
                break;
            }
        }
        for (u32 j = 0; j < ARRAY_COUNT(sMonotypeSwaps); j++)
        {
            if (trainer == GetTrainerStructFromId(sMonotypeSwaps[j].trainerId) && (sMonotypeSwaps[j].types & (1 << type))
             && sMonotypeSwaps[j].slot < monsCount && trainer->poolSize > trainer->partySize + sMonotypeSwaps[j].spare) // (the test build lists no spares)
                monIndices[sMonotypeSwaps[j].slot] = trainer->poolSize - 1 - sMonotypeSwaps[j].spare;
        }
        return TRUE;
    }
    return FALSE;
}

static enum Species GetMonotypeLegendary(void)
{
    u32 type = GetMonotype();
    return type == TYPE_NONE ? SPECIES_RAYQUAZA : gMonotypeLegendaries[type];
}

// Special: shows the type's legendary in place of the Rayquaza sprite.
void SetMonotypeLegendaryGfx(void)
{
    enum Species species = GetMonotypeLegendary();

    VarSet(VAR_OBJ_GFX_ID_0, species + OBJ_EVENT_MON);
    // The one asleep on the Sky Pillar and the one over Sootopolis: Rayquaza keeps the sprite drawn for those scenes.
    VarSet(VAR_OBJ_GFX_ID_1, species == SPECIES_RAYQUAZA ? OBJ_EVENT_GFX_RAYQUAZA : species + OBJ_EVENT_MON);
}

// Special: the legendary's species, with its name in STR_VAR_1 in capitals, as the story's dialogue writes names.
u16 BufferMonotypeLegendary(void)
{
    u8 *name;

    StringCopy(gStringVar1, GetSpeciesName(GetMonotypeLegendary()));
    for (name = gStringVar1; *name != EOS; name++)
    {
        if (*name >= CHAR_a && *name <= CHAR_z)
            *name -= CHAR_a - CHAR_A;
    }
    return GetMonotypeLegendary();
}

// Special: sets up the Sky Pillar battle. Puts the species in VAR_0x8004 for the cry and messages.
void SetMonotypeLegendaryBattle(void)
{
    enum Species species = GetMonotypeLegendary();

    gSpecialVar_0x8004 = species;
    CreateScriptedWildMon(species, 50, ITEM_NONE);
}

// --- The six legendary spots (docs/DESIGN.md, Decided Dec 18): open after Badge 8, each holds a legendary of the player's
// type, and any three of them open Victory Road. Where a type runs out, a strong regular with perfect IVs, never of
// a starter's, the Egg's or a guardian's family (test: no family is given twice).
// Columns: Terra Cave, Marine Cave, Desert Ruins, Island Cave, Ancient Tomb, Cave of Origin.
// shortcut: Psychic gets Latias and Dragon Latios, no choice; ask the player if anyone misses the other.
static const u16 sSpotLegendaries[NUMBER_OF_MON_TYPES][MONOTYPE_SPOTS] =
{
    [TYPE_NORMAL]   = {SPECIES_SLAKING, SPECIES_TERAPAGOS, SPECIES_REGIGIGAS, SPECIES_SILVALLY, SPECIES_WYRDEER, SPECIES_MELOETTA},
    [TYPE_FIGHTING] = {SPECIES_TERRAKION, SPECIES_KELDEO, SPECIES_KUBFU, SPECIES_KORAIDON, SPECIES_COBALION, SPECIES_ZAPDOS_GALAR},
    [TYPE_FLYING]   = {SPECIES_LANDORUS, SPECIES_ARTICUNO, SPECIES_MOLTRES, SPECIES_THUNDURUS, SPECIES_ZAPDOS, SPECIES_TORNADUS},
    [TYPE_POISON]   = {SPECIES_OKIDOGI, SPECIES_NIHILEGO, SPECIES_IRON_MOTH, SPECIES_MUNKIDORI, SPECIES_PECHARUNT, SPECIES_FEZANDIPITI},
    [TYPE_GROUND]   = {SPECIES_GROUDON, SPECIES_ZYGARDE, SPECIES_TING_LU, SPECIES_IRON_TREADS, SPECIES_GREAT_TUSK, SPECIES_SANDY_SHOCKS},
    [TYPE_ROCK]     = {SPECIES_TERRAKION, SPECIES_NIHILEGO, SPECIES_REGIROCK, SPECIES_IRON_THORNS, SPECIES_STAKATAKA, SPECIES_IRON_BOULDER},
    [TYPE_BUG]      = {SPECIES_SLITHER_WING, SPECIES_GOLISOPOD, SPECIES_BUZZWOLE, SPECIES_SCIZOR, SPECIES_YANMEGA, SPECIES_PHEROMOSA},
    [TYPE_GHOST]    = {SPECIES_MARSHADOW, SPECIES_FLUTTER_MANE, SPECIES_HOOPA, SPECIES_BLACEPHALON, SPECIES_PECHARUNT, SPECIES_SPECTRIER},
    [TYPE_STEEL]    = {SPECIES_HEATRAN, SPECIES_CELESTEELA, SPECIES_JIRACHI, SPECIES_MAGEARNA, SPECIES_REGISTEEL, SPECIES_COBALION},
    [TYPE_FIRE]     = {SPECIES_HEATRAN, SPECIES_VOLCANION, SPECIES_CHI_YU, SPECIES_MOLTRES, SPECIES_GOUGING_FIRE, SPECIES_ENTEI},
    [TYPE_WATER]    = {SPECIES_WALKING_WAKE, SPECIES_KYOGRE, SPECIES_VOLCANION, SPECIES_TAPU_FINI, SPECIES_MANAPHY, SPECIES_SUICUNE},
    [TYPE_GRASS]    = {SPECIES_OGERPON, SPECIES_KARTANA, SPECIES_WO_CHIEN, SPECIES_TAPU_BULU, SPECIES_CELEBI, SPECIES_VIRIZION},
    [TYPE_ELECTRIC] = {SPECIES_RAGING_BOLT, SPECIES_XURKITREE, SPECIES_REGIELEKI, SPECIES_TAPU_KOKO, SPECIES_ZERAORA, SPECIES_RAIKOU},
    [TYPE_PSYCHIC]  = {SPECIES_DEOXYS, SPECIES_CRESSELIA, SPECIES_AZELF, SPECIES_UXIE, SPECIES_MESPRIT, SPECIES_LATIAS},
    [TYPE_ICE]      = {SPECIES_GLASTRIER, SPECIES_IRON_BUNDLE, SPECIES_CHIEN_PAO, SPECIES_REGICE, SPECIES_BAXCALIBUR, SPECIES_ARTICUNO},
    [TYPE_DRAGON]   = {SPECIES_ZYGARDE, SPECIES_WALKING_WAKE, SPECIES_REGIDRAGO, SPECIES_ROARING_MOON, SPECIES_RAGING_BOLT, SPECIES_LATIOS},
    [TYPE_DARK]     = {SPECIES_TING_LU, SPECIES_CHIEN_PAO, SPECIES_CHI_YU, SPECIES_WO_CHIEN, SPECIES_DARKRAI, SPECIES_MOLTRES_GALAR},
    [TYPE_FAIRY]    = {SPECIES_DIANCIE, SPECIES_TAPU_FINI, SPECIES_TAPU_BULU, SPECIES_ZACIAN, SPECIES_TAPU_LELE, SPECIES_ENAMORUS},
};
static const u16 sSpotVanilla[MONOTYPE_SPOTS] = {SPECIES_GROUDON, SPECIES_KYOGRE, SPECIES_REGIROCK, SPECIES_REGICE, SPECIES_REGISTEEL, SPECIES_LATIAS};
static const u8 sSpotLevels[MONOTYPE_SPOTS] = {54, 55, 51, 52, 53, 50}; // about Juan's ace (53); the two behind a boss the strongest
static const u16 sSpotFlags[MONOTYPE_SPOTS] =
{
    FLAG_DEFEATED_GROUDON, FLAG_DEFEATED_KYOGRE, FLAG_DEFEATED_REGIROCK, FLAG_DEFEATED_REGICE, FLAG_DEFEATED_REGISTEEL,
    FLAG_DEFEATED_ORIGIN_LEGEND,
};

enum Species GetMonotypeSpotLegendary(u32 type, u32 spot)
{
    // no type chosen (or one without a row): Emerald's own
    return type < NUMBER_OF_MON_TYPES && sSpotLegendaries[type][spot] != SPECIES_NONE ? sSpotLegendaries[type][spot] : sSpotVanilla[spot];
}

// A spot is cleared once its legendary is caught or beaten (running away leaves it there).
bool32 IsMonotypeSpotCleared(u32 spot)
{
    return FlagGet(sSpotFlags[spot]);
}

u32 CountMonotypeSpots(void)
{
    u32 cleared = 0;

    for (u32 spot = 0; spot < MONOTYPE_SPOTS; spot++)
        cleared += IsMonotypeSpotCleared(spot);
    return cleared;
}

// Special: the spot in VAR_0x8004. Its legendary's sprite goes to VAR_OBJ_GFX_ID_0, for the map's object.
void SetMonotypeSpotGfx(void)
{
    VarSet(VAR_OBJ_GFX_ID_0, GetMonotypeSpotLegendary(GetMonotype(), gSpecialVar_0x8004) + OBJ_EVENT_MON);
}

// Legendary in the wide sense: what the six spots before the League hold.
static bool32 IsLegendarySpecies(enum Species species)
{
    const struct SpeciesInfo *info = &gSpeciesInfo[species];

    return info->isRestrictedLegendary || info->isSubLegendary || info->isMythical || info->isUltraBeast || info->isParadox;
}

// Special: the spot in VAR_0x8004. Sets up its battle and leaves the species there for the cry and the messages.
void SetMonotypeSpotBattle(void)
{
    enum Species species = GetMonotypeSpotLegendary(GetMonotype(), gSpecialVar_0x8004);
    u32 iv = MAX_PER_STAT_IVS;

    CreateScriptedWildMon(species, sSpotLevels[gSpecialVar_0x8004], species == SPECIES_KUBFU ? ITEM_SCROLL_OF_DARKNESS : ITEM_NONE);
    if (!IsLegendarySpecies(species))
    {
        for (u32 stat = 0; stat < NUM_STATS; stat++)
            SetMonData(&gParties[B_TRAINER_OPPONENT_A][0], MON_DATA_HP_IV + stat, &iv);
        CalculateMonStats(&gParties[B_TRAINER_OPPONENT_A][0]);
    }
    gSpecialVar_0x8004 = species;
}

// Special: TRUE once the League's two conditions are met; the counts go to STR_VAR_1 and STR_VAR_2 for the official.
bool8 CheckMonotypeLeagueGate(void)
{
    ConvertIntToDecimalStringN(gStringVar1, CountMonotypeSpots(), STR_CONV_MODE_LEFT_ALIGN, 1);
    ConvertIntToDecimalStringN(gStringVar2, CountMonotypeGymRematches(), STR_CONV_MODE_LEFT_ALIGN, 1);
    // A Champion from a save made before the gate existed is not sent back.
    return GetMonotype() == TYPE_NONE || FlagGet(FLAG_SYS_GAME_CLEAR)
        || (CountMonotypeSpots() >= MONOTYPE_LEAGUE_SPOTS && CountMonotypeGymRematches() >= MONOTYPE_LEAGUE_REMATCHES);
}

// For the playtest harness (tests/play/story_check.py), which writes variables and flags in a running game:
// where they sit in the save block, and how to find the player's position.
const u16 gMonotypeHarnessInfo[] =
{
    offsetof(struct SaveBlock1, vars), offsetof(struct SaveBlock1, flags), FLAG_BADGE01_GET,
    sizeof(struct ObjectEvent), offsetof(struct ObjectEvent, currentCoords),
    sizeof(struct BattlePokemon),
    offsetof(struct SaveBlock1, dexCaught),
    offsetof(struct PokemonStorage, boxes), sizeof(struct BoxPokemon),
    // From here on for agents/mcp/play_tools.py, which reads the game for the playthrough agents.
    offsetof(struct SaveBlock1, money), offsetof(struct SaveBlock1, bag),
    BAG_ITEMS_COUNT, BAG_KEYITEMS_COUNT, BAG_POKEBALLS_COUNT, BAG_TMHM_COUNT, BAG_BERRIES_COUNT,
    offsetof(struct SaveBlock2, encryptionKey), offsetof(struct SaveBlock2, playTimeHours),
    offsetof(struct TextPrinter, state), offsetof(struct TextPrinter, nextPrinter),
    offsetof(struct ScriptContext, nativePtr),
    offsetof(TrainerBattleParameter, params.opponentA), TRAINER_FLAGS_START,
    sizeof(struct Task), sizeof(struct MoveInfo),
    offsetof(struct BattlePokemon, moves), offsetof(struct BattlePokemon, types), offsetof(struct BattlePokemon, pp),
    offsetof(struct BattlePokemon, hp), offsetof(struct BattlePokemon, level), offsetof(struct BattlePokemon, maxHP),
    offsetof(struct BattlePokemon, status1), offsetof(struct Main, state), FLAG_SYS_GAME_CLEAR, NUMBER_OF_MON_TYPES,
    offsetof(struct BattleScripting, drawlvlupboxState),
};

// --- The pool: what the totem den sends out ---

// Finals no run of this type can raise or meet in the wild (S7): in the pool at eight badges.
static const u16 sLateFinals[][2] =
{
    {TYPE_FIGHTING, SPECIES_HAKAMO_O}, {TYPE_FLYING, SPECIES_DRAGONITE}, {TYPE_FLYING, SPECIES_SALAMENCE},
    {TYPE_DARK, SPECIES_TYRANITAR}, {TYPE_STEEL, SPECIES_GOODRA_HISUI},
};

static u32 AddToPool(u16 *dst, u32 count, u32 species)
{
    for (u32 i = 0; i < count; i++)
    {
        if (dst[i] == species)
            return count;
    }
    dst[count] = species;
    return count + 1;
}

// The type's Pokémon for a player with this many badges: the early two, the picks of every stretch reached,
// the rares from badge 5 and (lateFinals) the finals above at eight. dst holds MONOTYPE_POOL_SIZE.
static u32 BuildPool(u32 type, u32 badges, bool32 lateFinals, u16 *dst)
{
    u16 picks[MONOTYPE_MAX_MAP_PICKS];
    u32 count = 0, n;

    for (u32 segment = 0; segment <= badges; segment++)
    {
        for (u32 water = 0; water < 2; water++)
        {
            n = GetSegmentPicks(type, segment, water, picks);
            for (u32 i = 0; i < n; i++)
                count = AddToPool(dst, count, picks[i]);
        }
    }
    if (badges >= 5)
    {
        n = GetRareMons(type, picks);
        for (u32 i = 0; i < n; i++)
            count = AddToPool(dst, count, picks[i]);
    }
    for (u32 i = 0; lateFinals && badges >= NUM_BADGES && i < ARRAY_COUNT(sLateFinals); i++)
    {
        if (sLateFinals[i][0] == type)
            count = AddToPool(dst, count, sLateFinals[i][1]);
    }
    return count;
}

u32 GetMonotypePool(u32 type, u32 badges, u16 *dst)
{
    return BuildPool(type, min(badges, NUM_BADGES), TRUE, dst);
}

// A pick counts as caught once it or anything it evolves into is: late stretches spawn picks already evolved.
static bool32 IsLineCaught(enum Species species)
{
    const struct Evolution *evolutions = GetSpeciesEvolutions(species);

    if (GetSetPokedexFlag(SpeciesToNationalPokedexNum(species), FLAG_GET_CAUGHT))
        return TRUE;
    for (u32 i = 0; evolutions != NULL && evolutions[i].method != EVOLUTIONS_END; i++)
    {
        if (IsLineCaught(evolutions[i].targetSpecies))
            return TRUE;
    }
    return FALSE;
}

// For the Master Ball: how many kinds the type's picks are (with all three starters, without the late finals)
// and how many of them the player has caught.
u32 GetMonotypeTypeDex(u32 type, u32 *caught)
{
    u16 pool[MONOTYPE_POOL_SIZE];
    u32 count = BuildPool(type, NUM_BADGES, FALSE, pool);

    for (u32 i = 0; i < 3; i++)
        count = AddToPool(pool, count, gMonotypeStarters[type][i]);
    *caught = 0;
    for (u32 i = 0; i < count; i++)
        *caught += IsLineCaught(pool[i]);
    return count;
}

// --- The exchange center: an aide in every Pokémon Center swaps three off-type Pokémon from the PC for one
// of the player's type, which the player picks from a list (user, Dec 23): any line of the type but legendaries, at
// Lv5 or its evolution level. One exchange from the start and one more per Badge (data/scripts/monotype_systems.inc) ---

struct MonotypeExchangeLine
{
    u16 species;
    u8 badges;      // how many Badges it takes
    const u8 *name; // for forms; NULL: the species' name
};

#include "data/monotype_exchange.h"

#define EXCHANGE_MONS 3
#define EXCHANGE_LEVEL 5
static EWRAM_DATA u8 sExchangeMons[EXCHANGE_MONS][2] = {0}; // box and position of the ones picked so far
static EWRAM_DATA u8 sExchangeCount = 0;
static EWRAM_DATA u16 sExchangeWanted = 0; // the place in the type's list, from 1; 0: none

// The nth line (from 1) the aide has for a type, whatever the Badges; NULL past the last.
static const struct MonotypeExchangeLine *GetExchangeLine(u32 type, u32 n)
{
    if (n == 0 || n > sExchangeRanges[type][1])
        return NULL;
    return &sExchangeLines[sExchangeRanges[type][0] + n - 1];
}

enum Species GetMonotypeExchangeSpecies(u32 type, u32 n)
{
    const struct MonotypeExchangeLine *line = GetExchangeLine(type, n);

    return line == NULL ? SPECIES_NONE : line->species;
}

u32 GetMonotypeExchangeBadges(u32 type, u32 n)
{
    const struct MonotypeExchangeLine *line = GetExchangeLine(type, n);

    return line == NULL ? 0 : line->badges;
}

static const u8 *GetExchangeName(const struct MonotypeExchangeLine *line)
{
    return line->name != NULL ? line->name : GetSpeciesName(line->species);
}

// A Pokémon in the PC that the aide takes: not an Egg, not the player's type, not picked already.
bool32 IsMonotypeExchangeMon(struct BoxPokemon *boxMon)
{
    if (GetMonotype() == TYPE_NONE || GetBoxMonData(boxMon, MON_DATA_SPECIES) == SPECIES_NONE
     || GetBoxMonData(boxMon, MON_DATA_IS_EGG) || IsBoxMonAllowedInParty(boxMon))
        return FALSE;
    for (u32 i = 0; i < sExchangeCount; i++)
    {
        if (boxMon == GetBoxedMonPtr(sExchangeMons[i][0], sExchangeMons[i][1]))
            return FALSE;
    }
    return TRUE;
}

// Special: begins an exchange. VAR_RESULT: how many Pokémon in the PC the aide would take.
u16 StartMonotypeExchange(void)
{
    u32 count = 0;

    sExchangeCount = 0;
    sExchangeWanted = 0;
    for (u32 box = 0; box < TOTAL_BOXES_COUNT; box++)
    {
        for (u32 i = 0; i < IN_BOX_COUNT; i++)
            count += IsMonotypeExchangeMon(GetBoxedMonPtr(box, i));
    }
    return count;
}

// Special. VAR_RESULT: how many exchanges are left, one from the start and one per Badge. Also goes to STR_VAR_1.
u16 GetMonotypeExchangesLeft(void)
{
    u32 allowed = 1 + CountBadges(), used = VarGet(VAR_MONOTYPE_EXCHANGES);
    u32 left = allowed > used ? allowed - used : 0;

    ConvertIntToDecimalStringN(gStringVar1, left, STR_CONV_MODE_LEFT_ALIGN, 1);
    return left;
}

// Special: puts what the aide has for the type at these Badges, by name, on the stack `dynmultistack` shows. The
// choice comes back as the place in the type's list (not the species: 127 is both Pinsir and the B button).
void BuildMonotypeExchangeList(void)
{
    u32 type = GetMonotype(), badges = CountBadges(), total = sExchangeRanges[type][1], count = 0;
    u8 *order = Alloc(total);

    for (u32 n = 1; n <= total; n++)
    {
        const struct MonotypeExchangeLine *line = GetExchangeLine(type, n);
        u32 at;

        if (line->badges > badges)
            continue;
        for (at = count++; at > 0 && StringCompare(GetExchangeName(GetExchangeLine(type, order[at - 1])), GetExchangeName(line)) > 0; at--)
            order[at] = order[at - 1];
        order[at] = n;
    }
    MultichoiceDynamic_InitStack(count);
    for (u32 i = 0; i < count; i++)
    {
        const u8 *name = GetExchangeName(GetExchangeLine(type, order[i]));
        u8 *copy = Alloc(StringLength(name) + 1); // the menu frees it
        struct ListMenuItem item = {.name = copy, .id = order[i]};

        StringCopy(copy, name);
        MultichoiceDynamic_PushElement(item);
    }
    Free(order);
}

// Special, with the list's choice in VAR_RESULT: notes it. Its name goes to STR_VAR_1, its level to STR_VAR_2.
void SetMonotypeExchangeWanted(void)
{
    const struct MonotypeExchangeLine *line = GetExchangeLine(GetMonotype(), gSpecialVar_Result);

    sExchangeWanted = 0;
    if (line == NULL || line->badges > CountBadges())
        return;
    sExchangeWanted = gSpecialVar_Result;
    StringCopy(gStringVar1, GetExchangeName(line));
    ConvertIntToDecimalStringN(gStringVar2, max(EXCHANGE_LEVEL, GetMonotypeWildMinLevel(line->species)), STR_CONV_MODE_LEFT_ALIGN, 3);
}

// Special, after `chooseboxmon SELECT_PC_MON_EXCHANGE`: notes the pick. VAR_RESULT: how many are picked.
u16 RememberMonotypeExchangeMon(void)
{
    if (sExchangeCount < EXCHANGE_MONS)
    {
        sExchangeMons[sExchangeCount][0] = gSpecialVar_MonBoxId;
        sExchangeMons[sExchangeCount][1] = gSpecialVar_MonBoxPos;
        sExchangeCount++;
    }
    return sExchangeCount;
}

// Special. VAR_RESULT: whether one of the three is shiny or a legendary; its species' name goes to STR_VAR_3.
bool8 IsMonotypeExchangeMonSpecial(void)
{
    for (u32 i = 0; i < sExchangeCount; i++)
    {
        struct BoxPokemon *boxMon = GetBoxedMonPtr(sExchangeMons[i][0], sExchangeMons[i][1]);
        enum Species species = GetBoxMonData(boxMon, MON_DATA_SPECIES);

        if (GetBoxMonData(boxMon, MON_DATA_IS_SHINY) || IsLegendarySpecies(species))
        {
            StringCopy(gStringVar3, GetSpeciesName(species));
            return TRUE;
        }
    }
    return FALSE;
}

// Puts what the three hold in the bag; all of it or nothing. How many items, or -1 if the bag is too full.
static s32 TakeExchangeItems(void)
{
    enum Item items[EXCHANGE_MONS];
    s32 count = 0;

    for (u32 i = 0; i < EXCHANGE_MONS; i++)
    {
        enum Item item = GetBoxMonData(GetBoxedMonPtr(sExchangeMons[i][0], sExchangeMons[i][1]), MON_DATA_HELD_ITEM);

        if (item == ITEM_NONE)
            continue;
        if (!AddBagItem(item, 1))
        {
            while (count > 0)
                RemoveBagItem(items[--count], 1);
            return -1;
        }
        items[count++] = item;
    }
    return count;
}

// Special: the three picked leave for good, their items go to the bag, and the Pokémon asked for arrives.
// VAR_RESULT: MON_GIVEN_TO_PARTY, MON_GIVEN_TO_PC, or MON_CANT_GIVE if the bag has no room for the items (nothing
// has happened then). VAR_0x8004: how many items came back.
u16 DoMonotypeExchange(void)
{
    const struct MonotypeExchangeLine *line = GetExchangeLine(GetMonotype(), sExchangeWanted);
    s32 items;

    if (sExchangeCount != EXCHANGE_MONS || line == NULL || GetMonotypeExchangesLeft() == 0)
        return MON_CANT_GIVE;
    items = TakeExchangeItems();
    if (items < 0)
        return MON_CANT_GIVE;
    gSpecialVar_0x8004 = items;
    for (u32 i = 0; i < EXCHANGE_MONS; i++)
        ZeroBoxMonAt(sExchangeMons[i][0], sExchangeMons[i][1]);
    sExchangeCount = 0;
    sExchangeWanted = 0;
    VarSet(VAR_MONOTYPE_EXCHANGES, VarGet(VAR_MONOTYPE_EXCHANGES) + 1);
    // Not CreateWildMon, which raises the level to the team's.
    CreateScriptedWildMon(line->species, max(EXCHANGE_LEVEL, GetMonotypeWildMinLevel(line->species)), ITEM_NONE);
    GetSetPokedexFlag(SpeciesToNationalPokedexNum(line->species), FLAG_SET_SEEN);
    GetSetPokedexFlag(SpeciesToNationalPokedexNum(line->species), FLAG_SET_CAUGHT);
    StringCopy(gStringVar1, GetExchangeName(line));
    return GiveCapturedMonToPlayer(&gParties[B_TRAINER_OPPONENT_A][0]);
}
