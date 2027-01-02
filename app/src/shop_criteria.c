#include "global.h"
#include "item.h"
#include "script.h"
#include "event_data.h"
#include "malloc.h"
#include "pokemon.h"
#include "pokemon_storage_system.h"
#include "shop_criteria.h"
#include "constants/items.h"

static EWRAM_DATA const u16 *sDynamicShopItemListRef = NULL;

// Monotype (BAL-053): what this list build has found of each battle item in the PC or held (IsShopItemSoldOut).
static EWRAM_DATA struct { u16 item; bool8 away; } sBattleItemsAway[6] = {0};

// Remove the UNUSED if you'll use the functions!
static bool32 ShopCriteriaByBadgeCount(u32 count);
static UNUSED bool32 ShopCriteriaByFlag(u32 flagId);
static UNUSED bool32 ShopCriteriaByVar(u32 varId, u32 varValue);

void TryBuildDynamicShopItemList(const u16 **ogItemList, u16 *resultingTotal)
{
    sDynamicShopItemListRef = *ogItemList;
    memset(sBattleItemsAway, 0, sizeof(sBattleItemsAway)); // Monotype (BAL-053): look again

    u16 *list = AllocZeroed((*resultingTotal + 1) * sizeof(u16));
    u32 overallIdx = 0, idx = 0;

    while (idx < *resultingTotal)
    {
        enum Item item = sDynamicShopItemListRef[idx];

        if (IsItemShopCriteriaFulfilled(item))
        {
            list[overallIdx] = item;
            overallIdx++;
        }

        idx++;
    }

    list[overallIdx] = ITEM_NONE;

    *ogItemList = list;
    *resultingTotal = overallIdx;
}

void TryFreeDynamicShopItemList(const u16 **ogItemList)
{
    Free((u16 *)*ogItemList);
    *ogItemList = sDynamicShopItemListRef;
}

// Add new Criterias below!

// Monotype: TMs are numbered in the order shops unlock them (S6). How many are for sale with 0-8 badges.
const u8 gTMsForSaleByBadges[NUM_BADGES + 1] = {22, 33, 50, 77, 85, 90, 98, 100, 100};
STATIC_ASSERT(NUM_TECHNICAL_MACHINES == 100, TMShopTiersMatchTMCount);

bool32 ShopCriteria_TMUnlocked(enum Item itemId)
{
    u32 badges = 0;
    while (GetItemTMHMIndex(itemId) > gTMsForSaleByBadges[badges])
        badges++;
    return ShopCriteriaByBadgeCount(badges);
}

// Monotype (S7): the TM counter sells evolution items from the badge count where a run of some type first needs them.
u32 GetEvoItemShopBadges(enum Item itemId)
{
    switch (itemId)
    {
    case ITEM_DUSK_STONE:
    case ITEM_SWEET_APPLE:
    case ITEM_SYRUPY_APPLE:
    case ITEM_TART_APPLE:
    case ITEM_WHIPPED_DREAM:
    case ITEM_LINKING_CORD:
        return 1;
    case ITEM_ICE_STONE:
    case ITEM_SUN_STONE:
    case ITEM_GALARICA_CUFF:
    case ITEM_GALARICA_WREATH:
    case ITEM_UNREMARKABLE_TEACUP:
        return 2;
    case ITEM_KINGS_ROCK:
        return 3;
    case ITEM_PEAT_BLOCK:
        return 4;
    case ITEM_BLACK_AUGURITE:
    case ITEM_METAL_COAT:
    case ITEM_RAZOR_CLAW:
    case ITEM_RAZOR_FANG:
    case ITEM_METAL_ALLOY:
    case ITEM_ELECTIRIZER:
    case ITEM_MAGMARIZER:
        return 5;
    case ITEM_SACHET:
    case ITEM_AUSPICIOUS_ARMOR:
    case ITEM_MALICIOUS_ARMOR:
    case ITEM_REAPER_CLOTH:
    case ITEM_PROTECTOR:
        return 6;
    case ITEM_UPGRADE:
    case ITEM_DUBIOUS_DISC:
    case ITEM_DRAGON_SCALE:
        return 7;
    default:
        return 0;
    }
}

bool32 ShopCriteria_EvoItemUnlocked(enum Item itemId)
{
    return ShopCriteriaByBadgeCount(GetEvoItemShopBadges(itemId));
}

// Monotype (BAL-053): the late battle items the TM counter sells, one of each, at the Badge counts the owner chose
// (Jan 2, 2027). The counts above the Badges the game has wait for its later Gyms.
u32 GetBattleItemShopBadges(enum Item itemId)
{
    switch (itemId)
    {
    case ITEM_FOCUS_SASH:
        return 7;
    case ITEM_ASSAULT_VEST:
        return 9;
    case ITEM_LIFE_ORB:
        return 11;
    case ITEM_CHOICE_SCARF:
        return 13;
    case ITEM_CHOICE_BAND:
    case ITEM_CHOICE_SPECS:
        return 14;
    default:
        return 0;
    }
}

bool32 IsBattleItemOnSale(enum Item itemId, u32 badges)
{
    u32 needed = GetBattleItemShopBadges(itemId);

    return needed != 0 && badges >= needed;
}

bool32 ShopCriteria_BattleItemUnlocked(enum Item itemId)
{
    return IsBattleItemOnSale(itemId, CountBadges());
}

static bool32 IsHeldBy(struct BoxPokemon *mon, enum Item itemId)
{
    return GetBoxMonData(mon, MON_DATA_SANITY_HAS_SPECIES) // an empty place is not worth decrypting
        && GetBoxMonData(mon, MON_DATA_HELD_ITEM) == itemId;
}

// Owned, but not in the Bag: in the PC's items, or held by a Pokémon in the party, a box, the Day Care or a fusion.
static bool32 IsBattleItemAway(enum Item itemId)
{
    if (CheckPCHasItem(itemId, 1))
        return TRUE;
    for (u32 i = 0; i < PARTY_SIZE; i++)
    {
        if (IsHeldBy(&gParties[B_TRAINER_PLAYER][i].box, itemId))
            return TRUE;
    }
    for (u32 box = 0; box < TOTAL_BOXES_COUNT; box++)
    {
        for (u32 i = 0; i < IN_BOX_COUNT; i++)
        {
            if (IsHeldBy(&gPokemonStoragePtr->boxes[box][i], itemId))
                return TRUE;
        }
    }
    for (u32 i = 0; i < DAYCARE_MON_COUNT; i++)
    {
        if (IsHeldBy(&gSaveBlock1Ptr->daycare.mons[i].mon, itemId))
            return TRUE;
    }
    for (u32 i = 0; i < MAX_FUSION_STORAGE; i++)
    {
        if (IsHeldBy(&gPokemonStoragePtr->fusions[i].box, itemId))
            return TRUE;
    }
    return FALSE;
}

// Anywhere. (An item's importance field, which sells a TM once, does not see a held one.)
bool32 IsBattleItemOwned(enum Item itemId)
{
    return CheckBagHasItem(itemId, 1) || IsBattleItemAway(itemId);
}

// The shop asks for each row it draws, and a full PC takes over a frame to look through. Neither the PC nor what a
// Pokémon holds changes while the list is open (a purchase goes to the Bag), so each item is looked for once a list.
static bool32 IsBattleItemAwayThisList(enum Item itemId)
{
    u32 i;

    for (i = 0; i < ARRAY_COUNT(sBattleItemsAway) && sBattleItemsAway[i].item != ITEM_NONE; i++)
    {
        if (sBattleItemsAway[i].item == itemId)
            return sBattleItemsAway[i].away;
    }

    bool32 away = IsBattleItemAway(itemId);

    if (i < ARRAY_COUNT(sBattleItemsAway))
    {
        sBattleItemsAway[i].item = itemId;
        sBattleItemsAway[i].away = away;
    }
    return away;
}

// For shop.c, about the list it has built: a TM or a battle item that the player has is not sold again...
bool32 IsShopItemSoldOut(enum Item itemId)
{
    if (GetBattleItemShopBadges(itemId) != 0)
        return CheckBagHasItem(itemId, 1) || IsBattleItemAwayThisList(itemId);
    return GetItemImportance(itemId) && (CheckBagHasItem(itemId, 1) || CheckPCHasItem(itemId, 1));
}

// ...and is bought one at a time, with no "how many?".
bool32 IsShopItemSoldSingly(enum Item itemId)
{
    return GetItemImportance(itemId) || GetBattleItemShopBadges(itemId) != 0;
}

static bool32 ShopCriteriaByBadgeCount(u32 count)
{
    return CountBadges() >= count;
}

// These two below are somewhat identical to ShopCriteriaByBadgeCount
// but uses only one specific event var/flag check. Useful if you need
// a specific badge flag instead of just the badge total.

static UNUSED bool32 ShopCriteriaByFlag(u32 flagId)
{
    if (FlagGet(flagId))
        return TRUE;

    return FALSE;
}

static UNUSED bool32 ShopCriteriaByVar(u32 varId, u32 varValue)
{
    if (VarGet(varId) >= varValue)
        return TRUE;

    return FALSE;
}
