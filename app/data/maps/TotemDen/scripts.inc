@ Monotype: the Totem Den, a clearing in the woods behind the gap in the trees on Route 118's west bank. Its totem,
@ its mentor and their scripts are in data/scripts/monotype_trials.inc.
TotemDen_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, TotemDen_OnTransition
	.byte 0

TotemDen_OnTransition:
	call Common_EventScript_SetUpDen
	end
