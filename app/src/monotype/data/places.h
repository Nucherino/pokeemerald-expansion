// Where the type's wild picks live: each map's gym stretch and its place in the stretch, one row per map.
// The number of places that show all of a stretch's picks is indexed by the stretch, then 0 land, 1 water.
// No script reads or writes it.

// S7: the gym stretch a map belongs to (pre-gym routes are 0; which Gym a stretch leads to: sRoad) and its place in the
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

static const u8 sStretchPlaces[][2] = {{1, 1}, {4, 1}, {2, 2}, {5, 2}, {1, 1}, {2, 2}, {5, 4}, {3, 3}, {3, 1}};
#define MONOTYPE_LAST_STRETCH (ARRAY_COUNT(sStretchPlaces) - 1) // with every Badge, before the League

// The Gyms in road order (as gBadgeFlags has their Badges): who leads each, and the stretch on the way to it. A new Gym is
// a row in its place here; the others keep their Leaders and stretches. Two Gyms may share a stretch.
static const struct MonotypeRoadGym sRoad[] =
{
    {MONOTYPE_MEMORY_ROXANNE, 0},
    {MONOTYPE_MEMORY_BRAWLY, 1},
    {MONOTYPE_MEMORY_WATTSON, 2},
    {MONOTYPE_MEMORY_FLANNERY, 3},
    {MONOTYPE_MEMORY_NORMAN, 4},
    {MONOTYPE_MEMORY_WINONA, 5},
    {MONOTYPE_MEMORY_TATE_AND_LIZA, 6},
    {MONOTYPE_MEMORY_JUAN, 7},
};
STATIC_ASSERT(ARRAY_COUNT(sRoad) == NUM_BADGES, EveryGymIsOnTheRoad);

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
