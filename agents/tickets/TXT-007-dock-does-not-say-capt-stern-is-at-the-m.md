---
id: TXT-007
team: text
title: Dock does not say Capt. Stern is at the Museum
status: building
needs_owner: no
size: small
seen: 34
found_by: text lead
evidence: 34 games; Slateport; SlateportCity_SternsShipyard_1F/scripts.inc:73-91, mentor.c badges == 2
tokens: 0
---

## What
Dock says 'CAPT. STERN went off somewhere. He said he had some work to do.' and asks you to find him. Only the quest log names the Museum; players who go by what Dock said search the Shipyard and the town. A few who did read the log could not tell Stern from the others on the Museum's 2F (that is TLS-050: the tool shows him as a scientist). agents/results/agent_reports.md, 'Lost, and asked for help' (all54).

## Proposed change
Box: the message box, 2 lines shown, keep each line to 36 characters. 
In SlateportCity_SternsShipyard_1F_Text_MeetDockDeliverToStern:
  'CAPT. STERN is at the OCEANIC\nMUSEUM. He had some work there.\p'
  'Could you take that to CAPT. STERN\nfor me?'
SlateportCity_SternsShipyard_1F_Text_CouldYouFindStern:
  'DOCK: CAPT. STERN is at the\nOCEANIC MUSEUM.\p'
  'Could you deliver that parcel to\nhim there?'
Quest log (mentor.c, after Dock): 'CAPT. STERN is upstairs in SLATEPORT's OCEANIC MUSEUM. Bring him DEVON's GOODS. TEAM AQUA blocks ROUTE 110 until he has them.'

## Log
