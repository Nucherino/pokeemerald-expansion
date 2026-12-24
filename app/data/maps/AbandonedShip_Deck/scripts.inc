AbandonedShip_Deck_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, AbandonedShip_Deck_OnTransition
	.byte 0

AbandonedShip_Deck_OnTransition:
	call Common_EventScript_SetUpTrial
	setflag FLAG_LANDMARK_ABANDONED_SHIP
	end

