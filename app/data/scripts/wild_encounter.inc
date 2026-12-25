InteractWithOverworldWildEncounter::
    lock
    getoverworldwildencounterspecies VAR_0x8005
    goto_if_eq VAR_0x8005, SPECIES_NONE, InteractWithOverworldWildEncounter_Gone @ monotype: it left before the script ran
    overworldwildencounterapproach
    applymovement VAR_LAST_TALKED, Common_Movement_ExclamationMark
    facetogether
    playmoncry VAR_0x8005, CRY_MODE_DOUBLES
    waitmoncry
    getoverworldwildencounterspecies VAR_0x8005
    goto_if_eq VAR_0x8005, SPECIES_NONE, InteractWithOverworldWildEncounter_Gone @ monotype: or during the cry
    tryoverworldwildencounter
    waitstate
    end

InteractWithOverworldWildEncounter_Gone::
    release
    end

