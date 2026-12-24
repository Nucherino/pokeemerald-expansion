SlateportCity_PokemonFanClub_EventScript_SwaggerTutor::
	lock
	faceplayer
	message MoveTutor_Text_WhichMove
	waitmessage
	setvar VAR_0x8005, MOVE_SWAGGER
	call MoveTutor_EventScript_PushMove
	setvar VAR_0x8005, MOVE_FIRE_PUNCH
	call MoveTutor_EventScript_PushMove
	setvar VAR_0x8005, MOVE_ICE_PUNCH
	call MoveTutor_EventScript_PushMove
	setvar VAR_0x8005, MOVE_THUNDER_PUNCH
	call MoveTutor_EventScript_PushMove
	goto MoveTutor_EventScript_ChooseMove

MauvilleCity_EventScript_RolloutTutor::
	lock
	faceplayer
	message MoveTutor_Text_WhichMove
	waitmessage
	setvar VAR_0x8005, MOVE_ROLLOUT
	call MoveTutor_EventScript_PushMove
	setvar VAR_0x8005, MOVE_LIGHT_SCREEN
	call MoveTutor_EventScript_PushMove
	setvar VAR_0x8005, MOVE_REFLECT
	call MoveTutor_EventScript_PushMove
	goto MoveTutor_EventScript_ChooseMove

VerdanturfTown_PokemonCenter_1F_EventScript_FuryCutterTutor::
	lock
	faceplayer
	message MoveTutor_Text_WhichMove
	waitmessage
	setvar VAR_0x8005, MOVE_FURY_CUTTER
	call MoveTutor_EventScript_PushMove
	setvar VAR_0x8005, MOVE_LEECH_LIFE
	call MoveTutor_EventScript_PushMove
	setvar VAR_0x8005, MOVE_ELECTRIC_TERRAIN
	call MoveTutor_EventScript_PushMove
	setvar VAR_0x8005, MOVE_GRASSY_TERRAIN
	call MoveTutor_EventScript_PushMove
	setvar VAR_0x8005, MOVE_MISTY_TERRAIN
	call MoveTutor_EventScript_PushMove
	setvar VAR_0x8005, MOVE_PSYCHIC_TERRAIN
	call MoveTutor_EventScript_PushMove
	goto MoveTutor_EventScript_ChooseMove

LavaridgeTown_House_EventScript_MimicTutor::
	lock
	faceplayer
	message MoveTutor_Text_WhichMove
	waitmessage
	setvar VAR_0x8005, MOVE_MIMIC
	call MoveTutor_EventScript_PushMove
	setvar VAR_0x8005, MOVE_WILD_CHARGE
	call MoveTutor_EventScript_PushMove
	setvar VAR_0x8005, MOVE_ICICLE_CRASH
	call MoveTutor_EventScript_PushMove
	goto MoveTutor_EventScript_ChooseMove

FallarborTown_Mart_EventScript_MetronomeTutor::
	lock
	faceplayer
	move_tutor MOVE_METRONOME, MoveTutor_Text_MetronomeTeach, MoveTutor_Text_MetronomeWhichMon, MoveTutor_EventScript_MetronomeDeclined, MoveTutor_EventScript_MetronomeTaught
	end

MoveTutor_EventScript_MetronomeDeclined::
	msgbox MoveTutor_Text_MetronomeDeclined, MSGBOX_DEFAULT
	release
	end

MoveTutor_EventScript_MetronomeTaught::
	msgbox MoveTutor_Text_MetronomeTaught, MSGBOX_DEFAULT
	release
	end

FortreeCity_House2_EventScript_SleepTalkTutor::
	lock
	faceplayer
	message MoveTutor_Text_WhichMove
	waitmessage
	setvar VAR_0x8005, MOVE_SLEEP_TALK
	call MoveTutor_EventScript_PushMove
	setvar VAR_0x8005, MOVE_ROOST
	call MoveTutor_EventScript_PushMove
	setvar VAR_0x8005, MOVE_HURRICANE
	call MoveTutor_EventScript_PushMove
	goto MoveTutor_EventScript_ChooseMove

LilycoveCity_DepartmentStoreRooftop_EventScript_SubstituteTutor::
	lock
	faceplayer
	message MoveTutor_Text_WhichMove
	waitmessage
	setvar VAR_0x8005, MOVE_SUBSTITUTE
	call MoveTutor_EventScript_PushMove
	setvar VAR_0x8005, MOVE_LEAF_STORM
	call MoveTutor_EventScript_PushMove
	goto MoveTutor_EventScript_ChooseMove

MossdeepCity_EventScript_DynamicPunchTutor::
	lock
	faceplayer
	message MoveTutor_Text_WhichMove
	waitmessage
	setvar VAR_0x8005, MOVE_DYNAMIC_PUNCH
	call MoveTutor_EventScript_PushMove
	setvar VAR_0x8005, MOVE_AURA_SPHERE
	call MoveTutor_EventScript_PushMove
	setvar VAR_0x8005, MOVE_FOCUS_BLAST
	call MoveTutor_EventScript_PushMove
	goto MoveTutor_EventScript_ChooseMove

SootopolisCity_PokemonCenter_1F_EventScript_DoubleEdgeTutor::
	lock
	faceplayer
	move_tutor MOVE_DOUBLE_EDGE, MoveTutor_Text_DoubleEdgeTeach, MoveTutor_Text_DoubleEdgeWhichMon, MoveTutor_EventScript_DoubleEdgeDeclined, MoveTutor_EventScript_DoubleEdgeTaught
	end

MoveTutor_EventScript_DoubleEdgeDeclined::
	msgbox MoveTutor_Text_DoubleEdgeDeclined, MSGBOX_DEFAULT
	release
	end

MoveTutor_EventScript_DoubleEdgeTaught::
	msgbox MoveTutor_Text_DoubleEdgeTaught, MSGBOX_DEFAULT
	release
	end

PacifidlogTown_PokemonCenter_1F_EventScript_ExplosionTutor::
	lock
	faceplayer
	move_tutor MOVE_EXPLOSION, MoveTutor_Text_ExplosionTeach, MoveTutor_Text_ExplosionWhichMon, MoveTutor_EventScript_ExplosionDeclined, MoveTutor_EventScript_ExplosionTaught
	end

MoveTutor_EventScript_ExplosionDeclined::
	msgbox MoveTutor_Text_ExplosionDeclined, MSGBOX_DEFAULT
	release
	end

MoveTutor_EventScript_ExplosionTaught::
	msgbox MoveTutor_Text_ExplosionTaught, MSGBOX_DEFAULT
	release
	end

@ Monotype (S6): tutors are free and reusable. For each move on the menu, setvar VAR_0x8005
@ to it (make_tutors.py finds tutor moves by that setvar) and call this.
MoveTutor_EventScript_PushMove:
	buffermovename STR_VAR_1, VAR_0x8005
	dynmultipush MoveTutor_Text_MoveName, VAR_0x8005
	return

MoveTutor_EventScript_ChooseMove:
	dynmultistack 0, 0, FALSE, 6, FALSE, 0, DYN_MULTICHOICE_CB_NONE
	@ B gives MULTI_B_PRESSED: 127 is MOVE_WATERFALL, which no tutor teaches
	goto_if_eq VAR_RESULT, MULTI_B_PRESSED, MoveTutor_EventScript_ComeBackAnyTime
	copyvar VAR_0x8005, VAR_RESULT
	buffermovename STR_VAR_1, VAR_0x8005
	msgbox MoveTutor_Text_WhichMonLearns, MSGBOX_DEFAULT
	call MoveTutor_EventScript_OpenBox
MoveTutor_EventScript_ComeBackAnyTime:
	msgbox MoveTutor_Text_ComeBackAnyTime, MSGBOX_DEFAULT
	release
	end

MoveTutor_EventScript_OpenPartyMenu::
	special ChooseMonForMoveTutor
	lock
	faceplayer
	return

MoveTutor_EventScript_OpenBox::
	chooseboxmon SELECT_PC_MON_MOVE_TUTOR
	waitstate
	lock
	faceplayer
	return

MoveTutor_EventScript_CanOnlyBeLearnedOnce::
	msgbox MoveTutor_Text_ThisMoveCanOnlyBeLearnedOnce, MSGBOX_YESNO
	return

MoveTutor_AfterChooseBoxMon::
	waitstate
	special CanTeachMoveBoxMon
	waitstate
	return
