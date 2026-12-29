# Curio Memory: write-up

Kashvi Pareek, Round 1, Track 01

## The problem

A robot has notes from earlier houses and a record of its current run. The notes can be out of date: one says going north worked, but today that door is locked. The memory must find useful notes, record today's events, and show both sides when they disagree.

## Design

**Two layers, kept apart.** The prior layer is the 22 notes in `prior_experiences.json`, loaded into `self.prior` and never changed. The current-run layer is `self.events`, a list of everything that happened, and `self.beliefs`, facts taken from those events. Each belief keeps its source step, confidence, status and whether it is temporary. Keeping the layers apart means the robot can always tell a hint from another house from something it saw today.

**Ranking a match.** `retrieve()` gives each note points:

| What matches | Points |
|---|---|
| Same room type | 3 |
| Each shared object | 2 |
| Same mission | 3, or 1 if one mission contains the other |
| Each note tag that names a visible object | 1 |

Objects seen through doorways count as visible. Notes below 4 points are dropped, and the best three are returned. The same mission alone is worth 3, so it is never enough: a garage matches nothing.

**Doors that change.** A successful move means the door was open at that step. A `door_locked` result means it was locked. New evidence that disagrees marks the old belief `contradicted` and records the step that disproved it. Nothing is deleted. In the kit's door diary, L1's north door was locked at step 2, open at step 6 and locked again at step 9. **Step 9 replaced the belief from step 6**, so the door is now known to be locked, with the full history kept.

**Conflicts.** `get_context()` compares notes that say a direction worked with today's belief about that door. In demo 4 it pairs `exp_001` with step 4, giving both sources.

**Lessons.** `consolidate()` groups notes with the same room, mission and action. Two or more successes make a persistent lesson. Confidence is successes divided by all examples. Going north from a hallway is supported by `exp_001` and `exp_010`, with `exp_009` against, so its confidence is 0.67.

## Results

All eight demos run, and I checked them with eleven tests. They cover a door that changes three times, an empty diary, a missing doorway and old notes that disagree.

For retrieval, each question has one note that should come first, and the score counts how often it does. Claude suggested the first ten of my questions and their expected notes. I chose the eleventh. `tests/evaluate.py` produces these numbers.

| Questions | With cutoff | Without cutoff |
|---|---|---|
| Kit (5) | 5/5 | 4/5 |
| My own (11) | 9/11 | 8/11 |

These are small sets, so one question moves my own score by about 9 points. Seven of my eleven questions closely resemble a note in the kit. The hard ones show more.

## Ablation: removing the cutoff

Without the cutoff, one question in each set goes wrong: the kit's garage and my bathroom. Nothing in the notes fits either place, but the memory returns `exp_001` anyway because the mission is the same. The cutoff is what lets it say "nothing relevant". It changes nothing when a good match exists.

## Failures

**1. Kitchen seen through a doorway (fixed).** *Input:* a hallway, with a fridge and stove visible to the west. *Did:* returned `exp_001`, about going north. *Should:* return `exp_002`, about a fridge and stove to the west. *Why:* `retrieve()` ignored things seen through doorways. *Fix:* count them as visible. My score rose from 7/10 to 8/10 on the ten questions I had then. `get_context()` still doesn't pass them on.

**2. Corridor and hallway (not fixed).** *Input:* a corridor with a plant. *Did:* returned `exp_017`, with 6 points. *Should:* return `exp_001`, the hallway note with a plant, which got 5. *Why:* rooms are compared as exact text, so similar words score nothing.

**3. Two sides of one door (not fixed).** *Input:* go north from L1 to L4, then find L4's south door locked. *Did:* says L1's north door is open and L4's south door is locked. *Should:* know it is one door, now locked. *Why:* doors are stored by room and direction, and nothing links the two sides.

There is also a weak-match problem. On a balcony with a plant, `exp_001` gets 5 points from one shared object and the same mission, although nothing useful is known about balconies.

I also fixed a storage bug: calling `consolidate()` twice stored the same lesson twice. I asked Copilot's agent mode to fix only that function and add a test. It now skips lessons that are already stored.

## What I would try next

1. A short list of room names that mean the same thing, to fix failure 2.
2. Storing a door by the two rooms it joins, to fix failure 3.
3. More questions, with expected answers chosen by someone else, for a fairer score.
