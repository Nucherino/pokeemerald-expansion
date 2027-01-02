// Monotype tests, items: shops, evolution items, the Bag, TM texts, Hyper Training.
#include "monotype_test.h"

TEST("Monotype: TM shops unlock TMs by badge count, and prices follow the tier")
{
    static const u16 sPriceByTier[NUM_BADGES] = {1000, 1000, 2000, 2000, 3000, 3000, 5000, 5000};
    u32 tier = 0;
    for (u32 i = 1; i <= NUM_TECHNICAL_MACHINES; i++)
    {
        while (i > gTMsForSaleByBadges[tier])
            tier++;
        EXPECT_EQ(GetItemPrice(GetTMHMItemId(i)), sPriceByTier[tier]);
    }

    for (u32 badges = 0; badges <= NUM_BADGES; badges++)
    {
        SetBadges(badges);
        for (u32 i = 1; i <= NUM_TECHNICAL_MACHINES; i++)
            EXPECT_EQ(IsItemShopCriteriaFulfilled(GetTMHMItemId(i)), i <= gTMsForSaleByBadges[badges]);
    }
}

TEST("Monotype: the TM counter sells evolution items from the badge that first needs them")
{
    static const u16 sItems[] = {ITEM_FIRE_STONE, ITEM_LINKING_CORD, ITEM_GALARICA_CUFF, ITEM_GALARICA_WREATH,
                                 ITEM_UNREMARKABLE_TEACUP, ITEM_PEAT_BLOCK, ITEM_UPGRADE};
    static const u8 sBadges[] = {0, 1, 2, 2, 2, 4, 7};
    for (u32 badges = 0; badges <= NUM_BADGES; badges++)
    {
        SetBadges(badges);
        for (u32 i = 0; i < ARRAY_COUNT(sItems); i++)
        {
            EXPECT_EQ(GetEvoItemShopBadges(sItems[i]), sBadges[i]);
            EXPECT_EQ(IsItemShopCriteriaFulfilled(sItems[i]), badges >= sBadges[i]);
        }
    }
}

TEST("Monotype: every evolution item the TM clerk sells can be used from the bag")
{
    u32 count = 0;

    for (enum Item item = ITEM_NONE; item < ITEMS_COUNT; item++)
    {
        if (GetItemShopCriteriaFunc(item) != ShopCriteria_EvoItemUnlocked)
            continue;
        count++;
        EXPECT_EQ(item, GetItemFieldFunc(item) == ItemUseOutOfBattle_EvolutionStone ? item : ITEM_NONE); // prints the item
    }
    EXPECT_GT(count, 20);
}

// The TM clerk's list (data/scripts/tm_shop.inc).
extern const u16 Common_TMShop_AllTMs[];

// BAL-053: the battle items, with the Badge count each is sold from (the owner, Jan 2, 2027).
static const struct { u16 item; u8 badges; } sBattleItems[] =
{
    {ITEM_FOCUS_SASH, 7}, {ITEM_ASSAULT_VEST, 9}, {ITEM_LIFE_ORB, 11},
    {ITEM_CHOICE_SCARF, 13}, {ITEM_CHOICE_BAND, 14}, {ITEM_CHOICE_SPECS, 14},
};

extern const u8 Common_Text_TMClerkWelcome[];

TEST("Monotype: the TM clerk sells each battle item from its Badge count, the Focus Sash alone at 7 and 8")
{
    for (u32 i = 0; i < ARRAY_COUNT(sBattleItems); i++)
    {
        EXPECT_EQ(GetBattleItemShopBadges(sBattleItems[i].item), sBattleItems[i].badges);
        for (u32 badges = 0; badges <= 14; badges++) // the game has eight Badges today
            EXPECT_EQ(IsBattleItemOnSale(sBattleItems[i].item, badges), badges >= sBattleItems[i].badges);
    }
    EXPECT(!IsBattleItemOnSale(ITEM_POTION, 14));

    for (u32 badges = 0; badges <= NUM_BADGES; badges++) // the clerk's list as the shop builds it
    {
        const u16 *list = Common_TMShop_AllTMs;
        u16 count = 0;
        u32 sold = 0;

        while (list[count] != ITEM_NONE)
            count++;
        SetBadges(badges);
        TryBuildDynamicShopItemList(&list, &count);
        for (u32 i = 0; i < count; i++)
        {
            if (GetBattleItemShopBadges(list[i]) == 0)
                continue;
            EXPECT_EQ(list[i], ITEM_FOCUS_SASH);
            sold++;
        }
        EXPECT_EQ(sold, badges >= 7 ? 1 : 0);
        TryFreeDynamicShopItemList(&list);
    }
    SetBadges(0);

    for (u32 i = 0; i < ARRAY_COUNT(sBattleItems); i++)
    {
        u32 listed = 0;

        for (u32 j = 0; Common_TMShop_AllTMs[j] != ITEM_NONE; j++)
            listed += Common_TMShop_AllTMs[j] == sBattleItems[i].item;
        EXPECT_EQ(listed, 1);
    }

    EXPECT(TextFits(Common_Text_TMClerkWelcome));
    EXPECT(TextContains(Common_Text_TMClerkWelcome, COMPOUND_STRING("battle items")));
}

TEST("Monotype: a battle item is sold out while the player has it anywhere")
{
    struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][0];
    enum Item item = ITEM_NONE;

    for (u32 i = 0; i < ARRAY_COUNT(sBattleItems); i++)
        PARAMETRIZE { item = sBattleItems[i].item; }

    ClearBag();
    memset(gSaveBlock1Ptr->pcItems, 0, sizeof(gSaveBlock1Ptr->pcItems));
    memset(&gSaveBlock1Ptr->daycare, 0, sizeof(gSaveBlock1Ptr->daycare));
    ResetPokemonStorageSystem();
    ZeroPlayerPartyMons();
    EXPECT(!IsBattleItemOwned(item));

    EXPECT(AddBagItem(item, 1));
    EXPECT(IsBattleItemOwned(item));
    ClearBag();

    EXPECT(AddPCItem(item, 1));
    EXPECT(IsBattleItemOwned(item));
    memset(gSaveBlock1Ptr->pcItems, 0, sizeof(gSaveBlock1Ptr->pcItems));
    EXPECT(!IsBattleItemOwned(item));

    CreateMon(mon, SPECIES_WOBBUFFET, 50, 0, OTID_STRUCT_PLAYER_ID);
    SetMonData(mon, MON_DATA_HELD_ITEM, &item);
    EXPECT(IsBattleItemOwned(item)); // held in the party

    // The other places, one at a time: the holder leaves the party for each.
    struct Pokemon holder = *mon;

    ZeroPlayerPartyMons();
    EXPECT(!IsBattleItemOwned(item));

    gPokemonStoragePtr->boxes[TOTAL_BOXES_COUNT - 1][IN_BOX_COUNT - 1] = holder.box;
    EXPECT(IsBattleItemOwned(item)); // in the last box's last place
    ZeroBoxMonData(&gPokemonStoragePtr->boxes[TOTAL_BOXES_COUNT - 1][IN_BOX_COUNT - 1]);
    EXPECT(!IsBattleItemOwned(item));

    gSaveBlock1Ptr->daycare.mons[DAYCARE_MON_COUNT - 1].mon = holder.box;
    EXPECT(IsBattleItemOwned(item)); // at the Day Care
    memset(&gSaveBlock1Ptr->daycare, 0, sizeof(gSaveBlock1Ptr->daycare));
    EXPECT(!IsBattleItemOwned(item));

    gPokemonStoragePtr->fusions[MAX_FUSION_STORAGE - 1] = holder;
    EXPECT(IsBattleItemOwned(item)); // fused away
    ZeroMonData(&gPokemonStoragePtr->fusions[MAX_FUSION_STORAGE - 1]);
    EXPECT(!IsBattleItemOwned(item));
}

// What shop.c asks about the list it has built. An empty Bag, PC, Day Care and party, then the list.
static const u16 *OpenTMShop(u16 *count)
{
    const u16 *list = Common_TMShop_AllTMs;

    for (*count = 0; list[*count] != ITEM_NONE; (*count)++)
        ;
    TryBuildDynamicShopItemList(&list, count);
    return list;
}

static void OwnNothing(void)
{
    ClearBag();
    memset(gSaveBlock1Ptr->pcItems, 0, sizeof(gSaveBlock1Ptr->pcItems));
    memset(&gSaveBlock1Ptr->daycare, 0, sizeof(gSaveBlock1Ptr->daycare));
    ResetPokemonStorageSystem();
    ZeroPlayerPartyMons();
}

TEST("Monotype: the clerk sells a TM and a battle item one at a time, other goods by number")
{
    for (u32 i = 0; i < ARRAY_COUNT(sBattleItems); i++)
        EXPECT(IsShopItemSoldSingly(sBattleItems[i].item));
    EXPECT(IsShopItemSoldSingly(ITEM_TM01));
    EXPECT(!IsShopItemSoldSingly(ITEM_POTION));
    EXPECT(!IsShopItemSoldSingly(ITEM_FIRE_STONE));
}

TEST("Monotype: a TM or a battle item that was just bought is not sold again")
{
    static const u16 sOnce[] = {ITEM_TM01, ITEM_FOCUS_SASH, ITEM_CHOICE_SPECS};
    u16 count;
    const u16 *list;

    OwnNothing();
    list = OpenTMShop(&count);
    for (u32 i = 0; i < ARRAY_COUNT(sOnce); i++)
    {
        EXPECT(!IsShopItemSoldOut(sOnce[i]));
        EXPECT(AddBagItem(sOnce[i], 1)); // as a purchase does, with the list still open
        EXPECT(IsShopItemSoldOut(sOnce[i]));
    }
    EXPECT(AddBagItem(ITEM_POTION, 1));
    EXPECT(!IsShopItemSoldOut(ITEM_POTION));
    TryFreeDynamicShopItemList(&list);
    ClearBag();
}

TEST("Monotype: the clerk's list looks for a battle item in the PC and on the Pokemon once, when it is opened")
{
    struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][0];
    enum Item item = ITEM_FOCUS_SASH, none = ITEM_NONE;
    u16 count;
    const u16 *list;

    OwnNothing();
    CreateMon(mon, SPECIES_WOBBUFFET, 50, 0, OTID_STRUCT_PLAYER_ID);
    SetMonData(mon, MON_DATA_HELD_ITEM, &item);
    list = OpenTMShop(&count);
    EXPECT(IsShopItemSoldOut(item)); // held when the list was opened
    TryFreeDynamicShopItemList(&list);

    SetMonData(mon, MON_DATA_HELD_ITEM, &none);
    list = OpenTMShop(&count);
    EXPECT(!IsShopItemSoldOut(item)); // opened again: looked again
    SetMonData(mon, MON_DATA_HELD_ITEM, &item); // which no one can do with the list open
    EXPECT(!IsShopItemSoldOut(item)); // the answer is remembered
    TryFreeDynamicShopItemList(&list);
    ZeroPlayerPartyMons();
}

// Evolution items and partners that the clerk doesn't have to sell, each with the other way to the evolution. A test
// can't look through maps and scripts, so this list is kept by hand. An item's entry is the item, a partner's the
// species that has to be in the party.
static const u16 sNoShopEvoItems[] =
{
    ITEM_PRISM_SCALE,       // Feebas also evolves at Beauty 170: Pokéblocks, in Lilycove's Contest Lobby
    ITEM_OVAL_STONE,        // Happiny: the wild Chansey, a Normal pick after Badge 7, holds it half the time
    ITEM_DEEP_SEA_TOOTH,    // Clamperl: Captain Stern in Slateport gives this one or the Scale for the Scanner
    ITEM_DEEP_SEA_SCALE,
    ITEM_POKE_BALL,         // Nincada leaves a Shedinja: every Poké Mart sells the Ball
    ITEM_SCROLL_OF_DARKNESS, // Kubfu holds it at its legendary spot
    ITEM_SCROLL_OF_WATERS,  // Kubfu's other form: the Scroll is given in the Desert Ruins
    // The other Sweets, each for another look of Alcremie: Milcery gets there with the clerk's Strawberry Sweet.
    ITEM_LOVE_SWEET, ITEM_BERRY_SWEET, ITEM_CLOVER_SWEET, ITEM_FLOWER_SWEET, ITEM_STAR_SWEET, ITEM_RIBBON_SWEET,
};
static const u16 sEvoPartners[] =
{
    SPECIES_SHELMET,        // Karrablast: a wild Bug pick of the same stretch
    SPECIES_KARRABLAST,     // Shelmet: the same, the other way round
};

static bool32 IsInList(const u16 *list, u32 count, u32 value)
{
    for (u32 i = 0; i < count; i++)
    {
        if (list[i] == value)
            return TRUE;
    }
    return FALSE;
}

// On the clerk's list, and held back until its Badge if it has one.
static bool32 IsSoldByTMClerk(enum Item item)
{
    for (u32 i = 0; Common_TMShop_AllTMs[i] != ITEM_NONE; i++)
    {
        if (Common_TMShop_AllTMs[i] == item)
            return GetEvoItemShopBadges(item) == 0 || GetItemShopCriteriaFunc(item) == ShopCriteria_EvoItemUnlocked;
    }
    return FALSE;
}

// How many evolutions of `species` and of what it grows into, within the type, can't be had: they need an item that
// is neither sold nor excepted, or a partner that is not excepted or not of the type. Each is printed.
static u32 CountStuckEvolutions(enum Species species, enum Type type, u32 depth)
{
    const struct Evolution *evolutions = GetSpeciesEvolutions(species);
    u32 stuck = 0;

    for (u32 i = 0; evolutions != NULL && evolutions[i].method != EVOLUTIONS_END && depth < 3; i++)
    {
        enum Species target = evolutions[i].targetSpecies;
        bool32 needs = FALSE, met = FALSE, seen = FALSE;

        if (evolutions[i].method == EVO_NONE || IsRegionLocked(&evolutions[i]) || !HasType(target, type))
            continue;
        for (u32 j = 0; j < i; j++)
            seen |= evolutions[j].targetSpecies == target && !IsRegionLocked(&evolutions[j]);
        if (seen)
            continue;
        for (u32 j = i; evolutions[j].method != EVOLUTIONS_END; j++) // any of the ways to this one will do
        {
            const struct Evolution *way = &evolutions[j];
            enum Item item = way->method == EVO_ITEM ? way->param : ITEM_NONE;
            enum Species partner = SPECIES_NONE;
            bool32 otherType = FALSE;

            if (way->targetSpecies != target || IsRegionLocked(way))
                continue;
            for (u32 k = 0; way->params != NULL && way->params[k].condition != CONDITIONS_END; k++)
            {
                if (way->params[k].condition == IF_HOLD_ITEM || way->params[k].condition == IF_BAG_ITEM_COUNT)
                    item = way->params[k].arg1;
                if (way->params[k].condition == IF_SPECIES_IN_PARTY || way->params[k].condition == IF_TRADE_PARTNER_SPECIES)
                    partner = way->params[k].arg1;
                if (way->params[k].condition == IF_TYPE_IN_PARTY && way->params[k].arg1 != type)
                    otherType = TRUE;
            }
            if (item == ITEM_NONE && partner == SPECIES_NONE && !otherType)
                continue;
            needs = TRUE;
            if (otherType)
                continue;
            if (partner != SPECIES_NONE)
                met |= HasType(partner, type) && IsInList(sEvoPartners, ARRAY_COUNT(sEvoPartners), partner);
            else
                met |= IsSoldByTMClerk(item) || IsInList(sNoShopEvoItems, ARRAY_COUNT(sNoShopEvoItems), item);
        }
        if (needs && !met)
        {
            Test_MgbaPrintf("type %d: %S can't become %S", type, GetSpeciesName(species), GetSpeciesName(target));
            stuck++;
        }
        stuck += CountStuckEvolutions(target, type, depth + 1);
    }
    return stuck;
}

TEST("Monotype: every evolution of a pick that needs an item or a partner can be had")
{
    u32 type, stuck = 0;
    enum Species species;

    for (type = 0; type < NUMBER_OF_MON_TYPES; type++)
    {
        if (!IsValidMonotype(type))
            continue;
        for (u32 i = 0; i < 3; i++)
            stuck += CountStuckEvolutions(gMonotypeStarters[type][i], type, 0);
        for (u32 i = 0; i < MONOTYPE_EARLY_PICKS; i++)
            stuck += CountStuckEvolutions(gMonotypeEarlyWildMons[type][i], type, 0);
        for (u32 row = 0; row < NUM_BADGES; row++)
        {
            for (u32 i = 0; i < MONOTYPE_SEGMENT_PICKS; i++)
                stuck += CountStuckEvolutions(gMonotypeSegmentMons[type][row][i].species, type, 0);
        }
        for (u32 i = 0; i < MONOTYPE_RARE_PICKS; i++)
            stuck += CountStuckEvolutions(gMonotypeRareMons[type][i], type, 0);
        stuck += CountStuckEvolutions(gMonotypeEggMons[type], type, 0);
        for (u32 i = 0; i < MONOTYPE_TRIALS; i++)
            stuck += CountStuckEvolutions(GetMonotypeTrialInfo(type, i, 1), type, 0);
        stuck += CountStuckEvolutions(gMonotypeLegendaries[type], type, 0);
        for (u32 i = 0; i < MONOTYPE_SPOTS; i++)
            stuck += CountStuckEvolutions(GetMonotypeSpotLegendary(type, i), type, 0);
        for (u32 n = 1; (species = GetMonotypeExchangeSpecies(type, n)) != SPECIES_NONE; n++)
            stuck += CountStuckEvolutions(species, type, 0);
    }
    EXPECT_EQ(stuck, 0);
}

// A Poison run can't keep a Karrablast in the party, so Shelmet has the cord too (the owner, Jan 1, 2027; BAL-042).
TEST("Monotype: Shelmet becomes Accelgor with the Linking Cord, no Karrablast needed")
{
    struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][0];
    bool32 canStopEvo = TRUE;

    ZeroPlayerPartyMons();
    CreateMon(mon, SPECIES_SHELMET, 20, 0, OTID_STRUCT_PLAYER_ID);
    EXPECT_EQ(GetEvolutionTargetSpecies(mon, EVO_MODE_ITEM_USE, ITEM_LINKING_CORD, NULL, &canStopEvo, CHECK_EVO),
              SPECIES_ACCELGOR);
}

TEST("Monotype: the mentor's Hyper Training raises one stat once, and not an Egg's")
{
    struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][0];
    u32 iv = 0, attack;

    CreateMon(mon, SPECIES_WOBBUFFET, 50, 0, OTID_STRUCT_PLAYER_ID);
    SetMonData(mon, MON_DATA_ATK_IV, &iv);
    CalculateMonStats(mon);
    attack = GetMonData(mon, MON_DATA_ATK);
    gSpecialVar_0x8004 = 0;
    gSpecialVar_Result = STAT_ATK;
    EXPECT(MonotypeHyperTrain());
    EXPECT_GT(GetMonData(mon, MON_DATA_ATK), attack);
    gSpecialVar_Result = STAT_ATK;
    EXPECT(!MonotypeHyperTrain()); // already at its best: the script keeps the Bottle Cap
    gSpecialVar_0x8004 = PARTY_SIZE;
    EXPECT(!MonotypeHyperTrain());
    EXPECT_EQ(GetMonotypeDenInfo(3, 3, 2), ITEM_BOTTLE_CAP); // every fourth day's den reward
    gSpecialVar_0x8004 = 0;
    gSpecialVar_Result = NUM_STATS; // a Gold Bottle Cap: every stat that is left
    attack = GetMonData(mon, MON_DATA_ATK);
    SetMonData(mon, MON_DATA_SPEED_IV, &iv);
    CalculateMonStats(mon);
    iv = GetMonData(mon, MON_DATA_SPEED);
    EXPECT(MonotypeHyperTrain());
    EXPECT_EQ(GetMonData(mon, MON_DATA_ATK), attack);
    EXPECT_GT(GetMonData(mon, MON_DATA_SPEED), iv);
}

TEST("Monotype: a bag saved with 30 item slots loads into the bigger pocket with nothing lost")
{
    struct Bag *bag = &gSaveBlock1Ptr->bag;
    struct ItemSlot *old = (struct ItemSlot *)bag;
    u32 rest = sizeof(*bag) / sizeof(*old) - BAG_ITEMS_COUNT;
    u32 after = gSaveBlock1Ptr->berryBlenderRecords[0];

    for (u32 i = 0; i < BAG_OLD_ITEMS_COUNT + rest; i++)
    {
        old[i].itemId = i + 1;
        old[i].quantity = i + 1000;
    }
    gSaveBlock1Ptr->bagLayout = 0;
    UpdateOldBagLayout();
    for (u32 run = 0; run < 2; run++) // the second time nothing may move
    {
        for (u32 i = 0; i < BAG_OLD_ITEMS_COUNT; i++)
            EXPECT_EQ(bag->items[i].itemId, i + 1);
        for (u32 i = BAG_OLD_ITEMS_COUNT; i < BAG_ITEMS_COUNT; i++)
            EXPECT_EQ(bag->items[i].itemId, ITEM_NONE);
        EXPECT_EQ(bag->keyItems[0].itemId, BAG_OLD_ITEMS_COUNT + 1);
        EXPECT_EQ(bag->berries[BAG_BERRIES_COUNT - 1].itemId, BAG_OLD_ITEMS_COUNT + rest);
        EXPECT_EQ(bag->berries[BAG_BERRIES_COUNT - 1].quantity, BAG_OLD_ITEMS_COUNT + rest + 999);
        UpdateOldBagLayout();
    }
    EXPECT_EQ(gSaveBlock1Ptr->berryBlenderRecords[0], after);
    ClearBag();
}

TEST("Monotype: every TM's text fits the Bag's three lines")
{
    u8 line[96];

    for (u32 tm = 1; tm <= NUM_ALL_MACHINES; tm++)
    {
        const u8 *str = GetItemDescription(GetTMHMItemId(tm));
        u32 lines = 0, widest = 0;

        do
        {
            u8 *end;

            for (end = line; *str != CHAR_NEWLINE && *str != EOS && end < &line[sizeof(line) - 1]; )
                *end++ = *str++;
            *end = EOS;
            widest = max(widest, GetStringWidth(FONT_NARROW, line, 0));
            lines++;
        } while (*str++ == CHAR_NEWLINE);
        EXPECT_LE(lines, 3);
        EXPECT_LE(widest, 108);
    }
}
