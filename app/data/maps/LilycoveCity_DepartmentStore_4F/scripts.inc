LilycoveCity_DepartmentStore_4F_MapScripts::
	.byte 0

LilycoveCity_DepartmentStore_4F_EventScript_Gentleman::
	msgbox LilycoveCity_DepartmentStore_4F_Text_AttackOrDefenseTM, MSGBOX_NPC
	end

LilycoveCity_DepartmentStore_4F_EventScript_Woman::
	msgbox LilycoveCity_DepartmentStore_4F_Text_FiftyDifferentTMs, MSGBOX_NPC
	end

LilycoveCity_DepartmentStore_4F_EventScript_Youngster::
	msgbox LilycoveCity_DepartmentStore_4F_Text_PokemonOnlyHaveFourMoves, MSGBOX_NPC
	end

LilycoveCity_DepartmentStore_4F_EventScript_ClerkLeft::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart LilycoveCity_DepartmentStore_4F_Pokemart_AttackTMs
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
LilycoveCity_DepartmentStore_4F_Pokemart_AttackTMs:
	.2byte ITEM_TM_SWIFT
	.2byte ITEM_TM_LOW_SWEEP
	.2byte ITEM_TM_AERIAL_ACE
	.2byte ITEM_TM_VENOSHOCK
	.2byte ITEM_TM_MUD_SHOT
	.2byte ITEM_TM_ROCK_TOMB
	.2byte ITEM_TM_STRUGGLE_BUG
	.2byte ITEM_TM_BUG_BITE
	.2byte ITEM_TM_HEX
	.2byte ITEM_TM_METAL_CLAW
	.2byte ITEM_TM_FLAME_CHARGE
	.2byte ITEM_TM_WATER_PULSE
	.2byte ITEM_TM_MAGICAL_LEAF
	.2byte ITEM_TM_SHOCK_WAVE
	.2byte ITEM_TM_PSYBEAM
	.2byte ITEM_TM_ICY_WIND
	.2byte ITEM_TM_BREAKING_SWIPE
	.2byte ITEM_TM_SNARL
	.2byte ITEM_TM_THIEF
	.2byte ITEM_TM_DRAINING_KISS
	.2byte ITEM_TM_BRICK_BREAK
	.2byte ITEM_TM_ROCK_BLAST
	.2byte ITEM_TM_SHADOW_CLAW
	.2byte ITEM_TM_SMART_STRIKE
	.2byte ITEM_TM_FIRE_FANG
	.2byte ITEM_TM_BULLET_SEED
	.2byte ITEM_TM_ICE_FANG
	.2byte ITEM_TM_FACADE
	.2byte ITEM_TM_AIR_SLASH
	.2byte ITEM_TM_DIG
	.2byte ITEM_TM_ROCK_SLIDE
	.2byte ITEM_TM_SIGNAL_BEAM
	.2byte ITEM_TM_U_TURN
	.2byte ITEM_TM_GIGA_DRAIN
	.2byte ITEM_TM_VOLT_SWITCH
	.2byte ITEM_TM_KNOCK_OFF
	.2byte ITEM_TM_BODY_SLAM
	.2byte ITEM_TM_HYPER_VOICE
	.2byte ITEM_TM_DRAIN_PUNCH
	.2byte ITEM_TM_DUAL_WINGBEAT
	.2byte ITEM_TM_POISON_JAB
	.2byte ITEM_TM_SLUDGE_BOMB
	.2byte ITEM_TM_POWER_GEM
	.2byte ITEM_TM_X_SCISSOR
	.2byte ITEM_TM_BUG_BUZZ
	.2byte ITEM_TM_SHADOW_BALL
	.2byte ITEM_TM_IRON_HEAD
	.2byte ITEM_TM_FLASH_CANNON
	.2byte ITEM_TM_FLAMETHROWER
	.2byte ITEM_TM_SCALD
	.2byte ITEM_TM_SEED_BOMB
	.2byte ITEM_TM_ENERGY_BALL
	.2byte ITEM_TM_THUNDERBOLT
	.2byte ITEM_TM_ZEN_HEADBUTT
	.2byte ITEM_TM_PSYSHOCK
	.2byte ITEM_TM_ICE_SPINNER
	.2byte ITEM_TM_ICE_BEAM
	.2byte ITEM_TM_DRAGON_CLAW
	.2byte ITEM_TM_DRAGON_PULSE
	.2byte ITEM_TM_CRUNCH
	.2byte ITEM_TM_DARK_PULSE
	.2byte ITEM_TM_DAZZLING_GLEAM
	.2byte ITEM_TM_ALLURING_VOICE
	.2byte ITEM_TM_EARTH_POWER
	.2byte ITEM_TM_LIQUIDATION
	.2byte ITEM_TM_PSYCHIC
	.2byte ITEM_TM_PLAY_ROUGH
	.2byte ITEM_TM_EARTHQUAKE
	.2byte ITEM_TM_STONE_EDGE
	.2byte ITEM_TM_PHANTOM_FORCE
	.2byte ITEM_TM_HEAVY_SLAM
	.2byte ITEM_TM_FIRE_BLAST
	.2byte ITEM_TM_CLOSE_COMBAT
	.2byte ITEM_TM_BRAVE_BIRD
	.2byte ITEM_TM_GUNK_SHOT
	.2byte ITEM_TM_POLTERGEIST
	.2byte ITEM_TM_HYDRO_PUMP
	.2byte ITEM_TM_THUNDER
	.2byte ITEM_TM_BLIZZARD
	.2byte ITEM_TM_OUTRAGE
	.2byte ITEM_TM_OVERHEAT
	.2byte ITEM_TM_DRACO_METEOR
	pokemartlistend

LilycoveCity_DepartmentStore_4F_EventScript_ClerkRight::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart LilycoveCity_DepartmentStore_4F_Pokemart_DefenseTMs
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
LilycoveCity_DepartmentStore_4F_Pokemart_DefenseTMs:
	.2byte ITEM_TM_PROTECT
	.2byte ITEM_TM_REST
	.2byte ITEM_TM_THUNDER_WAVE
	.2byte ITEM_TM_WILL_O_WISP
	.2byte ITEM_TM_TOXIC
	.2byte ITEM_TM_TAUNT
	.2byte ITEM_TM_SWORDS_DANCE
	.2byte ITEM_TM_BULK_UP
	.2byte ITEM_TM_CALM_MIND
	.2byte ITEM_TM_NASTY_PLOT
	.2byte ITEM_TM_SUNNY_DAY
	.2byte ITEM_TM_RAIN_DANCE
	.2byte ITEM_TM_SANDSTORM
	.2byte ITEM_TM_SNOWSCAPE
	.2byte ITEM_TM_SUBSTITUTE
	.2byte ITEM_TM_STEALTH_ROCK
	.2byte ITEM_TM_DRAGON_DANCE
	.2byte ITEM_TM_TRICK_ROOM
	pokemartlistend

LilycoveCity_DepartmentStore_4F_Text_AttackOrDefenseTM:
	.string "Hmm…\p"
	.string "An attacking move…\n"
	.string "Or a defensive move…\p"
	.string "It's no easy matter to decide which TM\n"
	.string "moves should be taught to POKéMON…$"

LilycoveCity_DepartmentStore_4F_Text_FiftyDifferentTMs:
	.string "There are so many different kinds of\n"
	.string "TM moves.\p"
	.string "A catalog I read said there are fifty\n"
	.string "different kinds.$"

LilycoveCity_DepartmentStore_4F_Text_PokemonOnlyHaveFourMoves:
	.string "I'd like to get all the different TMs,\n"
	.string "but a POKéMON learns only four moves.$"

