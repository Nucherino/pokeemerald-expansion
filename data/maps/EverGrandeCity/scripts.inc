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
	.string "MAY: {PLAYER}{KUN}! You made it through\n"
	.string "VICTORY ROAD!\p"
	.string "I knew you would. That's why I've\n"
	.string "been waiting right here.\p"
	.string "I raised this whole team to beat\n"
	.string "your type, {PLAYER}{KUN}.\p"
	.string "If you can win against us, the\n"
	.string "ELITE FOUR won't stop you.\p"
	.string "But your POKéMON look worn out.\n"
	.string "Let me fix them up first.$"

EverGrandeCity_Text_MayLetsGo:
	.string "MAY: There! Now it's a fair fight.\p"
	.string "No holding back, {PLAYER}{KUN}!$"

EverGrandeCity_Text_MayDefeat:
	.string "I gave it everything I had…\n"
	.string "And you still won!$"

EverGrandeCity_Text_MayPostBattle:
	.string "MAY: That's it. I've got nothing\n"
	.string "left to test you with.\p"
	.string "Go and become the CHAMPION,\n"
	.string "{PLAYER}{KUN}.\p"
	.string "I'll be watching from inside!$"

EverGrandeCity_Text_BrendanIntro:
	.string "BRENDAN: {PLAYER}! So you got through\n"
	.string "VICTORY ROAD.\p"
	.string "Yeah, I figured you would. That's\n"
	.string "why I've been waiting here.\p"
	.string "I raised this whole team to beat\n"
	.string "your type.\p"
	.string "If you can win against us, the\n"
	.string "ELITE FOUR won't stop you.\p"
	.string "Your POKéMON look worn out, though.\n"
	.string "Hang on, I'll fix them up first.$"

EverGrandeCity_Text_BrendanLetsGo:
	.string "BRENDAN: There. Now it's a fair fight.\p"
	.string "Don't hold back, {PLAYER}!$"

EverGrandeCity_Text_BrendanDefeat:
	.string "I gave it everything I had…\n"
	.string "And you still won.$"

EverGrandeCity_Text_BrendanPostBattle:
	.string "BRENDAN: That's it. I've got nothing\n"
	.string "left to test you with.\p"
	.string "Go and become the CHAMPION,\n"
	.string "{PLAYER}.\p"
	.string "I'll be watching from inside!$"
