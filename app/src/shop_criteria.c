#include "global.h"
#include "item.h"
#include "script.h"
#include "event_data.h"
#include "malloc.h"
#include "shop_criteria.h"

static EWRAM_DATA const u16 *sDynamicShopItemListRef = NULL;

// Remove the UNUSED if you'll use the functions!
static bool32 ShopCriteriaByBadgeCount(u32 count);
static UNUSED bool32 ShopCriteriaByFlag(u32 flagId);
static UNUSED bool32 ShopCriteriaByVar(u32 varId, u32 varValue);

void TryBuildDynamicShopItemList(const u16 **ogItemList, u16 *resultingTotal)
{
    sDynamicShopItemListRef = *ogItemList;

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

static bool32 ShopCriteriaByBadgeCount(u32 count)
{
    u32 badgeCount = 0;

    for (u32 badgeFlag = FLAG_BADGE01_GET; badgeFlag < FLAG_BADGE01_GET + NUM_BADGES; badgeFlag++)
    {
        if (FlagGet(badgeFlag))
            badgeCount++;
    }

    if (badgeCount >= count)
        return TRUE;

    return FALSE;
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
