#ifndef GUARD_SHOP_CRITERIA_H
#define GUARD_SHOP_CRITERIA_H

void TryBuildDynamicShopItemList(const u16 **ogItemList, u16 *resultingTotal);
void TryFreeDynamicShopItemList(const u16 **ogItemList);

// Add new Criterias below!
extern const u8 gTMsForSaleByBadges[];
bool32 ShopCriteria_TMUnlocked(enum Item itemId);
u32 GetEvoItemShopBadges(enum Item itemId);
bool32 ShopCriteria_EvoItemUnlocked(enum Item itemId);

#endif // GUARD_SHOP_CRITERIA_H
