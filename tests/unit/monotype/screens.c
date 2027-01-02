// Monotype tests, screens: the party grid, colours, what menus show.
#include "monotype_test.h"
#include "menu.h"

// monotype/trainer_card.c
struct Coords8 GetMonotypeCardPlace(const u16 *flags, u32 count, u32 badge);
u8 *BufferMonotypeBadgeCount(u8 *dest, u32 count);

TEST("Monotype: the menus show Raging Bull as its user's type")
{
    static const struct { u16 species; u8 type; } breeds[] =
    {
        {SPECIES_TAUROS, TYPE_NORMAL},
        {SPECIES_TAUROS_PALDEA_COMBAT, TYPE_FIGHTING},
        {SPECIES_TAUROS_PALDEA_BLAZE, TYPE_FIRE},
        {SPECIES_TAUROS_PALDEA_AQUA, TYPE_WATER},
    };

    for (u32 i = 0; i < ARRAY_COUNT(breeds); i++)
    {
        ZeroPlayerPartyMons();
        CreatePartyMon(0, breeds[i].species);
        EXPECT_EQ(MonotypeShownMoveType(&gParties[B_TRAINER_PLAYER][0], MOVE_RAGING_BULL), breeds[i].type);
        EXPECT_EQ(MonotypeShownMoveType(&gParties[B_TRAINER_PLAYER][0], MOVE_TACKLE), TYPE_NORMAL);
    }
    ZeroPlayerPartyMons();
}

// The party screen's cursor over two columns of three: every press lands on a card that is there, on CONFIRM or on
// CANCEL, and each of them can be reached from each.
TEST("Party grid: the cursor reaches every card and never an empty one")
{
    static const s8 dirs[] = {PARTY_GRID_UP, PARTY_GRID_DOWN, PARTY_GRID_LEFT, PARTY_GRID_RIGHT};
    for (u32 count = 1; count <= PARTY_SIZE; count++)
    {
        for (u32 confirm = FALSE; confirm <= TRUE; confirm++)
        {
            u32 valid = ((1 << count) - 1) | (confirm ? 1 << PARTY_SIZE : 0) | (1 << (PARTY_SIZE + 1));
            for (u32 start = 0; start < PARTY_SIZE + 2; start++)
            {
                if (!(valid & (1 << start)))
                    continue;
                // One bit a place and remembered column: the column is the last card's.
                u32 seen[2] = {0, 0};
                seen[start < PARTY_SIZE ? start % 2 : 0] = 1 << start;
                for (u32 round = 0; round < 16; round++)
                {
                    for (u32 column = 0; column < 2; column++)
                    {
                        for (u32 slot = 0; slot < PARTY_SIZE + 2; slot++)
                        {
                            for (u32 d = 0; (seen[column] & (1 << slot)) && d < ARRAY_COUNT(dirs); d++)
                            {
                                s32 next = MonotypePartyGridStep(slot, dirs[d], count, confirm, column);
                                EXPECT(next >= 0 && next < PARTY_SIZE + 2 && (valid & (1 << next)));
                                seen[next < PARTY_SIZE ? next % 2 : column] |= 1 << next;
                            }
                        }
                    }
                }
                EXPECT_EQ(seen[0] | seen[1], valid);
            }
        }
    }
    EXPECT_EQ(MonotypePartyGridStep(0, PARTY_GRID_DOWN, PARTY_SIZE, FALSE, 0), 2);
    EXPECT_EQ(MonotypePartyGridStep(2, PARTY_GRID_RIGHT, PARTY_SIZE, FALSE, 0), 3);
    EXPECT_EQ(MonotypePartyGridStep(5, PARTY_GRID_DOWN, PARTY_SIZE, FALSE, 1), PARTY_SIZE + 1);
    EXPECT_EQ(MonotypePartyGridStep(PARTY_SIZE + 1, PARTY_GRID_UP, PARTY_SIZE, FALSE, 1), 5);
}

TEST("Party grid: a tag battle's two party screens have the cards too")
{
    EXPECT(MonotypePartyGridLayout(PARTY_LAYOUT_MULTI));
    EXPECT(MonotypePartyGridLayout(PARTY_LAYOUT_MULTI_SHOWCASE));
}

// In the battle the places 0, 2 and 3 are yours and 1, 4 and 5 the partner's; before it 0 to 2 are yours.
TEST("Party grid: in a tag battle your cards are the left column, your partner's the right")
{
    u32 tag = 0, showcase = 0;
    for (u32 slot = 0; slot < PARTY_SIZE; slot++)
    {
        u32 cell = MonotypePartyCardCell(PARTY_LAYOUT_MULTI, slot);
        EXPECT_EQ(cell % 2, slot == 1 || slot == 4 || slot == 5);
        tag |= 1 << cell;
        cell = MonotypePartyCardCell(PARTY_LAYOUT_MULTI_SHOWCASE, slot);
        EXPECT_EQ(cell % 2, slot >= MULTI_PARTY_SIZE);
        showcase |= 1 << cell;
        EXPECT_EQ(MonotypePartyCardCell(PARTY_LAYOUT_SINGLE, slot), slot);
    }
    EXPECT_EQ(tag, (1 << PARTY_SIZE) - 1); // six places, six cards
    EXPECT_EQ(showcase, (1 << PARTY_SIZE) - 1);
    EXPECT_EQ(MonotypePartyCardCell(PARTY_LAYOUT_MULTI, PARTY_SIZE + 1), PARTY_SIZE + 1); // CANCEL
}

// Every team size of one to three on each side: from each Pokémon and CANCEL, each of them is reached and no other place.
TEST("Party grid: a tag battle's cursor reaches every Pokemon and never an empty place")
{
    static const s8 dirs[] = {PARTY_GRID_UP, PARTY_GRID_DOWN, PARTY_GRID_LEFT, PARTY_GRID_RIGHT};
    static const u8 sPlaces[2][MULTI_PARTY_SIZE] = {{0, 2, 3}, {1, 4, 5}};
    const u32 cancel = PARTY_SIZE + 1;

    for (u32 yours = 1; yours <= MULTI_PARTY_SIZE; yours++)
    {
        for (u32 theirs = 1; theirs <= MULTI_PARTY_SIZE; theirs++)
        {
            u32 taken = 0;
            for (u32 i = 0; i < yours; i++)
                taken |= 1 << sPlaces[0][i];
            for (u32 i = 0; i < theirs; i++)
                taken |= 1 << sPlaces[1][i];
            u32 valid = taken | (1 << cancel);

            for (u32 start = 0; start <= cancel; start++)
            {
                if (!(valid & (1 << start)))
                    continue;
                // A place and the last card the cursor stood on, which CANCEL goes back from.
                u32 seen[PARTY_SIZE] = {0};
                u32 reached = 1 << start;
                seen[start < PARTY_SIZE ? start : 0] = 1 << start;
                for (u32 round = 0; round < 16; round++)
                {
                    for (u32 last = 0; last < PARTY_SIZE; last++)
                    {
                        for (u32 slot = 0; slot <= cancel; slot++)
                        {
                            for (u32 d = 0; (seen[last] & (1 << slot)) && d < ARRAY_COUNT(dirs); d++)
                            {
                                s32 next = MonotypePartyTagStep(slot, dirs[d], taken, last);
                                EXPECT(next >= 0 && next <= cancel && (valid & (1 << next)));
                                seen[next < PARTY_SIZE ? next : last] |= 1 << next;
                                reached |= 1 << next;
                            }
                        }
                    }
                }
                EXPECT_EQ(reached, valid);
            }
        }
    }
    // Your two and the partner's three: down from your second goes to CANCEL, and left of the partner's third is no card.
    EXPECT_EQ(MonotypePartyTagStep(2, PARTY_GRID_DOWN, 0x37, 2), cancel);
    EXPECT_EQ(MonotypePartyTagStep(5, PARTY_GRID_LEFT, 0x37, 5), 5);
    EXPECT_EQ(MonotypePartyTagStep(cancel, PARTY_GRID_UP, 0x37, 0), 2);
    EXPECT_EQ(MonotypePartyTagStep(cancel, PARTY_GRID_UP, 0x37, 1), 5);
}

TEST("Party grid: the EXP bar goes from empty to full within a level")
{
    struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][0];
    CreateMon(mon, SPECIES_GOLDUCK, 30, 0, OTID_STRUCT_PRESET(0));
    u32 rate = gSpeciesInfo[SPECIES_GOLDUCK].growthRate;
    u32 from = gExperienceTables[rate][30], to = gExperienceTables[rate][31], exp;
    EXPECT_EQ(MonotypePartyExpWidth(mon, 34), 0);
    exp = from + (to - from) / 2;
    SetMonData(mon, MON_DATA_EXP, &exp);
    EXPECT(MonotypePartyExpWidth(mon, 34) >= 16 && MonotypePartyExpWidth(mon, 34) <= 17);
    exp = to - 1;
    SetMonData(mon, MON_DATA_EXP, &exp);
    EXPECT(MonotypePartyExpWidth(mon, 34) >= 33);
    CreateMon(mon, SPECIES_GOLDUCK, MAX_LEVEL, 0, OTID_STRUCT_PRESET(0));
    EXPECT_EQ(MonotypePartyExpWidth(mon, 34), 0);
}

// The palettes in the ROM are the ones app/dev_scripts/monotype_rich_palettes.py makes, not the .pal files.
TEST("Monotype: Pokemon have the richer colours")
{
    static const u16 sMudkip[] = {0x5353, 0x3D20, 0x7284, 0x7B6F, 0x4563, 0x1860, 0x7B14, 0x7337,
                                  0x520C, 0x7FD6, 0x0114, 0x0DFD, 0x1EFF, 0x7FFF, 0x1D0A, 0x1860};
    static const u16 sMudkipShiny[] = {0x5353, 0x4C0C, 0x7DF9, 0x7EBF, 0x6514, 0x1844, 0x43BF, 0x63BF,
                                       0x023B, 0x7F5E, 0x0131, 0x0A1D, 0x2B1F, 0x7FFF, 0x1D0A, 0x1844};
    const u16 *normal = GetMonSpritePalFromSpecies(SPECIES_MUDKIP, FALSE, FALSE);
    const u16 *shiny = GetMonSpritePalFromSpecies(SPECIES_MUDKIP, TRUE, FALSE);
    u32 i;

    for (i = 0; i < ARRAY_COUNT(sMudkip); i++)
    {
        EXPECT_EQ(normal[i], sMudkip[i]);
        EXPECT_EQ(shiny[i], sMudkipShiny[i]);
    }
}

// The party menu prints a field move pale grey where choosing it would only say it can't be used (UI-010).
TEST("Monotype: a field move is greyed where it can't be used")
{
    struct MapHeader header = gMapHeader;
    u32 i;

    for (i = 0; i < NUM_BADGES; i++)
        FlagSet(gBadgeFlags[i]);
    FlagClear(FLAG_SYS_USE_FLASH);
    gPostMenuFieldCallback = NULL;
    gFieldCallback2 = NULL;

    // A route: Fly works, there is nothing to light and no cave to leave.
    gMapHeader.mapType = MAP_TYPE_ROUTE;
    gMapHeader.cave = FALSE;
    gMapHeader.allowEscaping = FALSE;
    EXPECT(MonotypeFieldMoveWorksHere(FIELD_MOVE_FLY));
    EXPECT(!MonotypeFieldMoveWorksHere(FIELD_MOVE_FLASH));
    EXPECT(!MonotypeFieldMoveWorksHere(FIELD_MOVE_DIG));

    // Indoors: neither.
    gMapHeader.mapType = MAP_TYPE_INDOOR;
    EXPECT(!MonotypeFieldMoveWorksHere(FIELD_MOVE_FLY));
    EXPECT(!MonotypeFieldMoveWorksHere(FIELD_MOVE_FLASH));

    // A dark cave: Flash until it is lit, Dig, not Fly.
    gMapHeader.mapType = MAP_TYPE_UNDERGROUND;
    gMapHeader.cave = TRUE;
    gMapHeader.allowEscaping = TRUE;
    EXPECT(!MonotypeFieldMoveWorksHere(FIELD_MOVE_FLY));
    EXPECT(MonotypeFieldMoveWorksHere(FIELD_MOVE_FLASH));
    EXPECT(MonotypeFieldMoveWorksHere(FIELD_MOVE_DIG));
    // Asking prepares nothing: no move is under way until one is chosen.
    EXPECT_EQ((uintptr_t)gPostMenuFieldCallback, 0);
    EXPECT_EQ((uintptr_t)gFieldCallback2, 0);
    FlagSet(FLAG_SYS_USE_FLASH);
    EXPECT(!MonotypeFieldMoveWorksHere(FIELD_MOVE_FLASH));

    // Without its Badge a move does not work anywhere.
    gMapHeader.mapType = MAP_TYPE_ROUTE;
    FlagClear(FLAG_BADGE03_GET);
    EXPECT(!MonotypeFieldMoveWorksHere(FIELD_MOVE_FLY));

    FlagClear(FLAG_SYS_USE_FLASH);
    for (i = 0; i < NUM_BADGES; i++)
        FlagClear(gBadgeFlags[i]);
    gMapHeader = header;
}

TEST("Monotype: the Hyper Training list marks a perfect or trained stat MAX and shows the other IVs")
{
    struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][0];
    u32 perfect = 31, low = 4;
    bool32 trained = TRUE;
    u8 line[32];

    CreatePartyMon(0, SPECIES_MACHOP);
    for (u32 stat = 0; stat < NUM_STATS; stat++)
        SetMonData(mon, MON_DATA_HP_IV + stat, &low);
    SetMonData(mon, MON_DATA_ATK_IV, &perfect);
    SetMonData(mon, MON_DATA_HYPER_TRAINED_SPATK, &trained);

    BufferMonotypeHyperTrainLine(mon, STAT_ATK, line);
    EXPECT_EQ(StringCompare(line, COMPOUND_STRING("ATTACK{CLEAR_TO 56}MAX")), 0);
    BufferMonotypeHyperTrainLine(mon, STAT_SPATK, line);
    EXPECT_EQ(StringCompare(line, COMPOUND_STRING("SP. ATK{CLEAR_TO 56}MAX")), 0);
    BufferMonotypeHyperTrainLine(mon, STAT_HP, line);
    EXPECT_EQ(StringCompare(line, COMPOUND_STRING("HP{CLEAR_TO 56}4/31")), 0);
}

TEST("Monotype: a National Dex number stands for your type's form where there is one")
{
    VarSet(VAR_MONOTYPE, TYPE_FIGHTING);
    EXPECT_EQ(GetMonotypeDexSpecies(NATIONAL_DEX_ZAPDOS), SPECIES_ZAPDOS_GALAR);
    VarSet(VAR_MONOTYPE, TYPE_ELECTRIC);
    EXPECT_EQ(GetMonotypeDexSpecies(NATIONAL_DEX_ZAPDOS), SPECIES_ZAPDOS);
    EXPECT_EQ(GetMonotypeDexSpecies(NATIONAL_DEX_ORICORIO), SPECIES_ORICORIO_POM_POM);
    VarSet(VAR_MONOTYPE, TYPE_WATER); // no Water form: the base one
    EXPECT_EQ(GetMonotypeDexSpecies(NATIONAL_DEX_ZAPDOS), SPECIES_ZAPDOS);
    VarSet(VAR_MONOTYPE, TYPE_DRAGON); // never a Mega Evolution
    EXPECT_EQ(GetMonotypeDexSpecies(NATIONAL_DEX_CHARIZARD), SPECIES_CHARIZARD);
}

// UI-034: the list the game gets, in road order. The Trainer Card's drawings are agents/work/ideas-1/trainer-card/b3a-*.
static const u16 sFourteenBadges[] = {
    FLAG_BADGE01_GET, FLAG_BADGE02_GET, FLAG_BADGE03_GET, FLAG_BADGE04_GET, FLAG_BADGE09_GET, FLAG_BADGE05_GET,
    FLAG_BADGE10_GET, FLAG_BADGE06_GET, FLAG_BADGE11_GET, FLAG_BADGE12_GET, FLAG_BADGE07_GET, FLAG_BADGE13_GET,
    FLAG_BADGE08_GET, FLAG_BADGE14_GET,
};

// The road while only the first new Gyms are there: Hoenn's eight, and as many more as `count` asks for.
static u32 ListBadges(u16 *flags, u32 count)
{
    u32 listed = 0;

    for (u32 i = 0; i < ARRAY_COUNT(sFourteenBadges); i++)
    {
        if (sFourteenBadges[i] <= FLAG_BADGE08_GET || sFourteenBadges[i] < FLAG_BADGE09_GET + count - 8)
            flags[listed++] = sFourteenBadges[i];
    }
    return listed;
}

TEST("Monotype: the Trainer Card has a place for 8 to 14 Badges, each its own and inside the card")
{
    u16 list[ARRAY_COUNT(sFourteenBadges)];
    const u16 *flags = list;
    u32 count = 0;

    PARAMETRIZE { count = 0; } // the game's own list
    for (u32 gyms = 8; gyms <= ARRAY_COUNT(sFourteenBadges); gyms++)
        PARAMETRIZE { count = gyms; }
    if (count == 0)
    {
        flags = gBadgeFlags;
        count = NUM_BADGES;
    }
    else
    {
        EXPECT_EQ(ListBadges(list, count), count);
    }
    for (u32 i = 0; i < count; i++)
    {
        struct Coords8 place = GetMonotypeCardPlace(flags, count, i);

        // The card's band, in tiles: from column 3 to 27 and from the row under the word BADGES to the rim. A chip starts
        // a pixel left of its place.
        EXPECT_GE(place.x, 4);
        EXPECT_LE(place.x + 2, 28);
        EXPECT_GE(place.y, 13);
        EXPECT_LE(place.y + 2, count > 8 ? 18 : 17);
        for (u32 j = 0; j < i; j++) // two tiles each, and a clear one between two in a row
        {
            struct Coords8 other = GetMonotypeCardPlace(flags, count, j);
            EXPECT(abs(place.x - other.x) >= 3 || abs(place.y - other.y) >= 3);
        }
    }
}

// Drawing B3a: eight above, the rest below from under the third on. A Gym that comes between two moves none of the eight.
TEST("Monotype: the Trainer Card's second row takes the new Gyms' Badges in road order")
{
    u32 above = 0, below = 0;

    for (u32 i = 0; i < ARRAY_COUNT(sFourteenBadges); i++)
    {
        struct Coords8 place = GetMonotypeCardPlace(sFourteenBadges, ARRAY_COUNT(sFourteenBadges), i);
        bool32 old = sFourteenBadges[i] <= FLAG_BADGE08_GET;

        EXPECT_EQ(place.x, old ? 4 + 3 * above++ : 10 + 3 * below++);
        EXPECT_EQ(place.y, old ? 13 : 16);
    }
    EXPECT_EQ(above, 8);
    EXPECT_EQ(below, 6);
}

// The Continue screen, the save window, the quest log and the card write it.
TEST("Monotype: a count of Badges reads right at ten and more")
{
    static const struct { u8 count; u8 text[3]; } sCounts[] = {
        {0, _("0")}, {8, _("8")}, {9, _("9")}, {10, _("10")}, {14, _("14")},
    };
    u8 text[16];

    for (u32 i = 0; i < ARRAY_COUNT(sCounts); i++)
    {
        u8 *end = BufferMonotypeBadgeCount(text, sCounts[i].count);

        EXPECT_EQ(StringCompare(text, sCounts[i].text), 0);
        EXPECT_EQ(end - text, StringLength(sCounts[i].text));
    }
    SetBadges(NUM_BADGES);
    BufferSaveMenuText(SAVE_MENU_BADGES, text, TEXT_COLOR_BLUE);
    EXPECT(TextContains(text, COMPOUND_STRING("8")));
    SetBadges(0);
}
