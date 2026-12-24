EverGrandeCity_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, EverGrandeCity_OnTransition
	.byte 0

EverGrandeCity_OnTransition:
	call_if_set FLAG_SYS_WEATHER_CTRL, Common_EventScript_SetAbnormalWeather
	call Common_EventScript_SetupRivalGfxId
	call_if_set FLAG_LEAGUE_GATE_OPEN, EverGrandeCity_EventScript_GateStaysOpen
	end

EverGrandeCity_EventScript_GateStaysOpen::
	setvar VAR_TEMP_2, 1
	return

@ Monotype (DESIGN.md, Decided Dec 18): Victory Road opens after three legendary spots and four Gym Leader rematches.
@ A League official stands by its door; the step in front of it asks him.
EverGrandeCity_EventScript_LeagueGate::
	lockall
	specialvar VAR_RESULT, CheckMonotypeLeagueGate
	goto_if_eq VAR_RESULT, TRUE, EverGrandeCity_EventScript_LeagueGateOpens
	applymovement LOCALID_EVER_GRANDE_OFFICIAL, Common_Movement_FacePlayer
	waitmovement 0
	msgbox EverGrandeCity_Text_OfficialNotYet, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, EverGrandeCity_Movement_BackFromGate
	waitmovement 0
	releaseall
	end

EverGrandeCity_EventScript_LeagueGateOpens::
	setvar VAR_TEMP_2, 1
	goto_if_set FLAG_LEAGUE_GATE_OPEN, EverGrandeCity_EventScript_LeagueGateDone
	setflag FLAG_LEAGUE_GATE_OPEN
	applymovement LOCALID_EVER_GRANDE_OFFICIAL, Common_Movement_FacePlayer
	waitmovement 0
	msgbox EverGrandeCity_Text_OfficialGoAhead, MSGBOX_DEFAULT
EverGrandeCity_EventScript_LeagueGateDone:
	releaseall
	end

EverGrandeCity_EventScript_LeagueOfficial::
	lock
	faceplayer
	specialvar VAR_RESULT, CheckMonotypeLeagueGate
	goto_if_eq VAR_RESULT, TRUE, EverGrandeCity_EventScript_OfficialGoAhead
	msgbox EverGrandeCity_Text_OfficialNotYet, MSGBOX_DEFAULT
	release
	end

EverGrandeCity_EventScript_OfficialGoAhead::
	setflag FLAG_LEAGUE_GATE_OPEN
	setvar VAR_TEMP_2, 1
	msgbox EverGrandeCity_Text_OfficialGoAhead, MSGBOX_DEFAULT
	release
	end

EverGrandeCity_Movement_BackFromGate:
	walk_down
	step_end

EverGrandeCity_Text_OfficialNotYet:
	.string "I'm with the POKéMON LEAGUE.\n"
	.string "VICTORY ROAD is closed to you\l"
	.string "for now.\p"
	.string "Since the storm over SOOTOPOLIS,\n"
	.string "the LEAGUE wants its challengers\l"
	.string "to know HOENN's legends\l"
	.string "first-hand.\p"
	.string "Face three of HOENN's legendary\n"
	.string "POKéMON. So far you have faced\l"
	.string "{STR_VAR_1} of them.\p"
	.string "And four GYM LEADERS must vouch\n"
	.string "for you after a rematch at their\l"
	.string "full strength. So far, {STR_VAR_2}\l"
	.string "of them have.\p"
	.string "Your QUESTS will point the way.$"

EverGrandeCity_Text_OfficialGoAhead:
	.string "Three legends faced, and four GYM\n"
	.string "LEADERS vouch for you.\p"
	.string "The LEAGUE has nothing more to\n"
	.string "ask. VICTORY ROAD is open.\p"
	.string "One word of advice: the LEAGUE's\n"
	.string "hall has a shop, and it's the\l"
	.string "last one.\p"
	.string "Stock up on REVIVES before you\n"
	.string "face the ELITE FOUR. Good luck,\l"
	.string "challenger.$"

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
