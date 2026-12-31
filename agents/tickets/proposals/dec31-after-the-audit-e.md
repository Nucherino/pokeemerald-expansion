# The orchestrator, Dec 31, from the builder of TLS-130 and from QA of TLS-267

Two small ones that today's tickets left behind.

## Three tests of the locks carry the emulator count they need themselves
team: tools
owner_team: engineering
priority: normal
size: small
seen: 1
needs_owner: no
evidence: agents/orchestrator/tests/test_locks.py, class Waiting (test_an_emulator_that_carries_the_mark_of_a_holder_is_counted_once, test_a_job_accounts_for_no_more_emulators_than_its_number, test_an_emulator_older_than_the_holder_is_not_one_of_its_number); with TLS-130's change of agents/config/resources.yaml they end with three errors
paths: agents/orchestrator/tests/test_locks.py
tests: python3 -m unittest discover -s agents/orchestrator/tests -p "test_locks.py"

### What
Three tests of the locks show what happens when a players' job counts three emulators and a fourth starts beside it. They read the number
from the real settings. The owner's answer to point 46 (TLS-130, ledger O105) makes it four there, so nothing fits beside such a job any
more and the three tests end with an error, though the rule they show is unchanged.

### Expected outcome
The tests show the same rule whatever number the settings hold for a real players' job.

### Proposed change
The three tests write the count of three into their own copy of the settings before they begin. What they assert does not change.

### Accepted when
- The three tests pass with four in the real settings, and with three.
- No assertion of the file is changed or removed.

## The map table counts people and things apart
team: tools
owner_team: engineering
priority: low
size: small
seen: 1
needs_owner: no
evidence: agents/orchestrator/map_table.py, the column `people` and the blue squares of --with-events; MossdeepCity_Gym reads 36 people, 21 of them statues
paths: agents/orchestrator/map_table.py, agents/orchestrator/tests/test_map_table.py, agents/orchestrator/map_check.py
tests: python3 -m unittest discover -s agents/orchestrator/tests -p "test_map_*.py"

### What
Everything that stands on a map and is neither an item ball nor one of four obstacles counts as a person, so statues, ships, boats,
trucks, moving boxes and cable cars do too: 46 of them over all maps. Who reads the column to see how lively a place is reads too much.

### Expected outcome
A reader of the table sees how many people a place has.

### Proposed change
Things (statues, ships, boats, trucks, boxes, cable cars, fossils, a bag) get a column of their own, or are named in the file's opening
text and left out of `people`; the picture marks them like the obstacles. The map check, which reads the same list, says "person" only
of a person.

### Accepted when
- MossdeepCity_Gym reads 15 people.
- No other column changes for any of the 519 maps.
