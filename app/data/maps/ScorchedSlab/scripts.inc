ScorchedSlab_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, ScorchedSlab_OnTransition
	.byte 0

ScorchedSlab_OnTransition:
	call Common_EventScript_SetUpTrial
	setflag FLAG_LANDMARK_SCORCHED_SLAB
	end

