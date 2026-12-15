EverGrandeCity_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, EverGrandeCity_OnTransition
	.byte 0

EverGrandeCity_OnTransition:
	call_if_set FLAG_SYS_WEATHER_CTRL, Common_EventScript_SetAbnormalWeather
	call Common_EventScript_SetupRivalGfxId
	end

@ Monotype: the rival's last fight. They stand in front of the League door, heal you, and go inside once beaten.
EverGrandeCity_EventScript_Rival::
	lock
	faceplayer
	checkplayergender
	goto_if_eq VAR_RESULT, MALE, EverGrandeCity_EventScript_May
	playbgm MUS_ENCOUNTER_BRENDAN, TRUE
	msgbox EverGrandeCity_Text_BrendanIntro, MSGBOX_DEFAULT
	call EverGrandeCity_EventScript_RivalHealsParty
	msgbox EverGrandeCity_Text_BrendanLetsGo, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_BRENDAN_EVER_GRANDE, EverGrandeCity_Text_BrendanDefeat
	msgbox EverGrandeCity_Text_BrendanPostBattle, MSGBOX_DEFAULT
	goto EverGrandeCity_EventScript_RivalEntersLeague
	end

EverGrandeCity_EventScript_May::
	playbgm MUS_ENCOUNTER_MAY, TRUE
	msgbox EverGrandeCity_Text_MayIntro, MSGBOX_DEFAULT
	call EverGrandeCity_EventScript_RivalHealsParty
	msgbox EverGrandeCity_Text_MayLetsGo, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_MAY_EVER_GRANDE, EverGrandeCity_Text_MayDefeat
	msgbox EverGrandeCity_Text_MayPostBattle, MSGBOX_DEFAULT
	goto EverGrandeCity_EventScript_RivalEntersLeague
	end

EverGrandeCity_EventScript_RivalHealsParty::
	closemessage
	playfanfare MUS_HEAL
	waitfanfare
	special HealPlayerParty
	return

EverGrandeCity_EventScript_RivalEntersLeague::
	closemessage
	applymovement LOCALID_EVER_GRANDE_RIVAL, Common_Movement_WalkInPlaceFasterUp
	waitmovement 0
	opendoor 18, 5
	waitdooranim
	applymovement LOCALID_EVER_GRANDE_RIVAL, EverGrandeCity_Movement_RivalEntersLeague
	waitmovement 0
	removeobject LOCALID_EVER_GRANDE_RIVAL
	closedoor 18, 5
	waitdooranim
	setflag FLAG_HIDE_EVER_GRANDE_CITY_RIVAL
	savebgm MUS_DUMMY
	fadedefaultbgm
	release
	end

EverGrandeCity_Movement_RivalEntersLeague:
	walk_up
	set_invisible
	step_end

EverGrandeCity_EventScript_VictoryRoadSign::
	msgbox EverGrandeCity_Text_EnteringVictoryRoad, MSGBOX_SIGN
	end

EverGrandeCity_EventScript_CitySign::
	msgbox EverGrandeCity_Text_CitySign, MSGBOX_SIGN
	end

EverGrandeCity_EventScript_PokemonLeagueSign::
	msgbox EverGrandeCity_Text_EnteringPokemonLeague, MSGBOX_SIGN
	end

EverGrandeCity_EventScript_SetVisitedEverGrande::
	setflag FLAG_VISITED_EVER_GRANDE_CITY
	setvar VAR_TEMP_1, 1
	end

EverGrandeCity_Text_EnteringVictoryRoad:
	.string "ENTERING VICTORY ROAD$"

EverGrandeCity_Text_EnteringPokemonLeague:
	.string "ENTERING POKéMON LEAGUE\n"
	.string "CENTER GATE$"

EverGrandeCity_Text_CitySign:
	.string "EVER GRANDE CITY\p"
	.string "“The paradise of flowers, the sea,\n"
	.string "and POKéMON.”$"

EverGrandeCity_Text_MayIntro:
	.string "{RIVAL}: {PLAYER}. You made it\n"
	.string "through VICTORY ROAD.\p"
	.string "Good. I'd have been furious if\n"
	.string "somebody else had knocked you out.\p"
	.string "I've waited at this door for you.\n"
	.string "Six POKéMON, a MEGA STONE, and\l"
	.string "every one of them raised to beat\l"
	.string "your type.\p"
	.string "The CHAMPION's seat is mine.\p"
	.string "But I'm not beating a worn-out\n"
	.string "team. Hold still.$"

EverGrandeCity_Text_MayLetsGo:
	.string "{RIVAL}: There. Full strength. No\n"
	.string "excuses, for either of us.\p"
	.string "This is the one that counts!$"

EverGrandeCity_Text_MayDefeat:
	.string "Everything I had…\n"
	.string "And it still wasn't enough.$"

EverGrandeCity_Text_MayPostBattle:
	.string "{RIVAL}: … … …\p"
	.string "I've lost count of how many times\n"
	.string "that makes.\p"
	.string "Fine. Go in there and take the\n"
	.string "title, {PLAYER}.\p"
	.string "Then keep it warm, because I'm\n"
	.string "coming to take it from you.\p"
	.string "…Go on. I'll be watching.$"

EverGrandeCity_Text_BrendanIntro:
	.string "{RIVAL}: {PLAYER}. You made it\n"
	.string "through VICTORY ROAD.\p"
	.string "Good. I'd have been furious if\n"
	.string "somebody else had knocked you out.\p"
	.string "I've waited at this door for you.\n"
	.string "Six POKéMON, a MEGA STONE, and\l"
	.string "every one of them raised to beat\l"
	.string "your type.\p"
	.string "The CHAMPION's seat is mine.\p"
	.string "But I'm not beating a worn-out\n"
	.string "team. Hold still.$"

EverGrandeCity_Text_BrendanLetsGo:
	.string "{RIVAL}: There. Full strength. No\n"
	.string "excuses, for either of us.\p"
	.string "This is the one that counts!$"

EverGrandeCity_Text_BrendanDefeat:
	.string "Everything I had…\n"
	.string "And it still wasn't enough.$"

EverGrandeCity_Text_BrendanPostBattle:
	.string "{RIVAL}: … … …\p"
	.string "I've lost count of how many times\n"
	.string "that makes.\p"
	.string "Fine. Go in there and take the\n"
	.string "title, {PLAYER}.\p"
	.string "Then keep it warm, because I'm\n"
	.string "coming to take it from you.\p"
	.string "…Go on. I'll be watching.$"
