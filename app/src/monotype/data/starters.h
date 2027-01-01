// The Pokemon the game gives each type: the three starters, the early wild ones, Mr. Stone's Egg and the
// legendary on the Sky Pillar. Each table is indexed by the player's TYPE_*.
// Read by tests/play/smoke.py and story_check.py, showcase/showcase_data.py and the exchange and Gym TM scripts
// in dev_scripts/. No script writes it.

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

// The catchable species mixed into the grass before the first gym: two per type, and one or two more for the types that
// were thin there (Fire, Ice, Dragon, Fairy), and Klink for Electric.
// None shares a family with what the type's run is given (test: no family is
// given twice). The first two are also what the in-game trades ask for (GetMonotypeTrade).
const u16 gMonotypeEarlyWildMons[NUMBER_OF_MON_TYPES][MONOTYPE_EARLY_PICKS] =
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
    [TYPE_FIRE]     = { SPECIES_VULPIX,     SPECIES_GROWLITHE,  SPECIES_NUMEL,      SPECIES_TORKOAL },
    [TYPE_WATER]    = { SPECIES_POLIWAG,    SPECIES_PSYDUCK },
    [TYPE_GRASS]    = { SPECIES_ODDISH,     SPECIES_BUDEW },
    [TYPE_ELECTRIC] = { SPECIES_ELECTRIKE,  SPECIES_JOLTIK,     SPECIES_KLINK },
    [TYPE_PSYCHIC]  = { SPECIES_DROWZEE,    SPECIES_SPOINK },
    [TYPE_ICE]      = { SPECIES_VANILLITE,  SPECIES_CUBCHOO,    SPECIES_SENTRET },
    [TYPE_DRAGON]   = { SPECIES_GOOMY,      SPECIES_NOIBAT,     SPECIES_DRUDDIGON },
    [TYPE_DARK]     = { SPECIES_NICKIT,     SPECIES_PURRLOIN },
    [TYPE_FAIRY]    = { SPECIES_SNUBBULL,   SPECIES_CLEFFA,     SPECIES_SWABLU },
};

// Mr. Stone's Egg (his thanks for the letter, about Badge 2): a strong Pokémon of your type that grows with the
// team. Flying's and Steel's cover their worst Gyms, Ghost's is the starter it lost (balance sim).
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
