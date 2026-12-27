@ The exchange center (src/monotype/monotype.c): one of Prof. Birch's aides stands by the PC in every Pokémon Center
@ and swaps three Pokémon in the PC that are not the player's type for one that is, chosen from a list. One
@ exchange from the start, one more for every Badge. The one in Petalburg also has a gift for the types that are thin
@ before the first Badge: one from the same list, for nothing (IsMonotypeGiftHere), without the families the run is
@ given later (IsMonotypeGiftLine).
EventScript_ExchangeAide::
	lock
	faceplayer
	specialvar VAR_RESULT, IsMonotypeGiftHere
	goto_if_eq VAR_RESULT, TRUE, EventScript_ExchangeAide_Gift
	specialvar VAR_RESULT, GetMonotypeExchangesLeft
	goto_if_eq VAR_RESULT, 0, EventScript_ExchangeAide_NoneLeft
	specialvar VAR_RESULT, StartMonotypeExchange
	goto_if_lt VAR_RESULT, 3, EventScript_ExchangeAide_Explain
	typeline LINE_EXCHANGE_OFFER
	specialvar VAR_RESULT, GetMonotypeExchangesLeft
	msgbox EventScript_ExchangeAide_Text_Want, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EventScript_ExchangeAide_Declined
EventScript_ExchangeAide_List:
	message EventScript_ExchangeAide_Text_Which
	waitmessage
	special BuildMonotypeExchangeList
	dynmultistack 0, 0, FALSE, 6, FALSE, 0, DYN_MULTICHOICE_CB_SHOW_EXCHANGE
	goto_if_eq VAR_RESULT, MULTI_B_PRESSED, EventScript_ExchangeAide_Declined
	special SetMonotypeExchangeWanted
	msgbox EventScript_ExchangeAide_Text_Pick, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EventScript_ExchangeAide_List
EventScript_ExchangeAide_Choose:
	chooseboxmon SELECT_PC_MON_EXCHANGE
	waitstate
	goto_if_ne VAR_0x8004, PC_MON_CHOSEN, EventScript_ExchangeAide_Declined
	specialvar VAR_RESULT, RememberMonotypeExchangeMon
	goto_if_lt VAR_RESULT, 3, EventScript_ExchangeAide_Choose
	specialvar VAR_RESULT, IsMonotypeExchangeMonSpecial
	goto_if_eq VAR_RESULT, FALSE, EventScript_ExchangeAide_Sure
	msgbox EventScript_ExchangeAide_Text_Special, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EventScript_ExchangeAide_Declined
EventScript_ExchangeAide_Sure:
	msgbox EventScript_ExchangeAide_Text_Sure, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EventScript_ExchangeAide_Declined
	specialvar VAR_RESULT, DoMonotypeExchange
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, EventScript_ExchangeAide_BagFull
	playfanfare MUS_OBTAIN_ITEM
	message EventScript_ExchangeAide_Text_Received
	waitmessage
	waitfanfare
	call_if_eq VAR_RESULT, MON_GIVEN_TO_PC, EventScript_ExchangeAide_SentToPC
	call_if_ne VAR_0x8004, 0, EventScript_ExchangeAide_ItemsBack
	msgbox EventScript_ExchangeAide_Text_Thanks, MSGBOX_DEFAULT
	release
	end

EventScript_ExchangeAide_SentToPC:
	msgbox EventScript_ExchangeAide_Text_SentToPC, MSGBOX_DEFAULT
	return

EventScript_ExchangeAide_ItemsBack:
	msgbox EventScript_ExchangeAide_Text_ItemsBack, MSGBOX_DEFAULT
	return

EventScript_ExchangeAide_NoneLeft:
	call_if_set FLAG_BADGE08_GET, EventScript_ExchangeAide_LastOne
	goto_if_set FLAG_BADGE08_GET, EventScript_ExchangeAide_End
	msgbox EventScript_ExchangeAide_Text_NoneLeft, MSGBOX_DEFAULT
EventScript_ExchangeAide_End:
	release
	end

EventScript_ExchangeAide_LastOne:
	msgbox EventScript_ExchangeAide_Text_LastOne, MSGBOX_DEFAULT
	return

EventScript_ExchangeAide_BagFull:
	msgbox EventScript_ExchangeAide_Text_BagFull, MSGBOX_DEFAULT
	release
	end

EventScript_ExchangeAide_Explain:
	typeline LINE_EXCHANGE_EXPLAIN
	release
	end

EventScript_ExchangeAide_Declined:
	msgbox EventScript_ExchangeAide_Text_Declined, MSGBOX_DEFAULT
	release
	end

EventScript_ExchangeAide_Gift:
	msgbox EventScript_ExchangeAide_Text_Gift, MSGBOX_DEFAULT
EventScript_ExchangeAide_GiftList:
	message EventScript_ExchangeAide_Text_GiftWhich
	waitmessage
	special BuildMonotypeGiftList
	dynmultistack 0, 0, FALSE, 6, FALSE, 0, DYN_MULTICHOICE_CB_SHOW_EXCHANGE
	goto_if_eq VAR_RESULT, MULTI_B_PRESSED, EventScript_ExchangeAide_GiftLater
	special SetMonotypeExchangeWanted
	msgbox EventScript_ExchangeAide_Text_GiftPick, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EventScript_ExchangeAide_GiftList
	specialvar VAR_RESULT, DoMonotypeGift
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, EventScript_ExchangeAide_GiftLater
	playfanfare MUS_OBTAIN_ITEM
	message EventScript_ExchangeAide_Text_GiftReceived
	waitmessage
	waitfanfare
	call_if_eq VAR_RESULT, MON_GIVEN_TO_PC, EventScript_ExchangeAide_SentToPC
	msgbox EventScript_ExchangeAide_Text_GiftThanks, MSGBOX_DEFAULT
	release
	end

EventScript_ExchangeAide_GiftLater:
	msgbox EventScript_ExchangeAide_Text_GiftLater, MSGBOX_DEFAULT
	release
	end

EventScript_ExchangeAide_Text_Gift:
	.string "I'm one of PROF. BIRCH's aides.\p"
	.string "A TRAINER like you? Take this one!\n"
	.string "It's free, and you choose which.$"

EventScript_ExchangeAide_Text_GiftWhich:
	.string "Which one would you like?$"

EventScript_ExchangeAide_Text_GiftPick:
	.string "{STR_VAR_1}, at Lv. {STR_VAR_2}?$"

EventScript_ExchangeAide_Text_GiftReceived:
	.string "{PLAYER} received {STR_VAR_1}!$"

EventScript_ExchangeAide_Text_GiftThanks:
	.string "Take good care of it!\p"
	.string "After this one, I trade: three\n"
	.string "POKéMON of other types from your PC\l"
	.string "for one of yours.$"

EventScript_ExchangeAide_Text_GiftLater:
	.string "No hurry. It's yours until you earn\n"
	.string "your first BADGE.$"

EventScript_ExchangeAide_Text_Want:
	.string "Exchanges you have left: {STR_VAR_1}.\n"
	.string "Would you like to see the list?$"

EventScript_ExchangeAide_Text_Which:
	.string "Which one shall he send?$"

EventScript_ExchangeAide_Text_Pick:
	.string "{STR_VAR_1}, at Lv. {STR_VAR_2}?\n"
	.string "Then pick three to send for it.$"

EventScript_ExchangeAide_Text_Special:
	.string "Wait! That {STR_VAR_3} is a rare\n"
	.string "one. Do you really want to send it?$"

EventScript_ExchangeAide_Text_Sure:
	.string "These three go to the PROFESSOR's\n"
	.string "LAB for good. Is that all right?$"

EventScript_ExchangeAide_Text_Received:
	.string "The PROFESSOR sent {STR_VAR_1}\n"
	.string "in return!$"

EventScript_ExchangeAide_Text_SentToPC:
	.string "Your party is full, so {STR_VAR_1}\n"
	.string "is waiting in your PC.$"

EventScript_ExchangeAide_Text_ItemsBack:
	.string "What those three were holding is\n"
	.string "back in your BAG.$"

EventScript_ExchangeAide_Text_BagFull:
	.string "They're holding items, and your BAG\n"
	.string "has no room for them.\p"
	.string "Make some room and come back!$"

EventScript_ExchangeAide_Text_NoneLeft:
	.string "The PROFESSOR is still raising the\n"
	.string "next POKéMON for you.\p"
	.string "Earn another BADGE, and it'll be\n"
	.string "ready!$"

EventScript_ExchangeAide_Text_LastOne:
	.string "You've had all nine POKéMON the\n"
	.string "PROFESSOR raised for you.\p"
	.string "He says he couldn't have found them\n"
	.string "a better home!$"

EventScript_ExchangeAide_Text_Thanks:
	.string "Every POKéMON you send helps the\n"
	.string "PROFESSOR's study. Come again!$"

EventScript_ExchangeAide_Text_Declined:
	.string "No trouble. I'm here whenever you\n"
	.string "want to send some.$"
