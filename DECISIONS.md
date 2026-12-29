# Decisions

TODO: read each entry. Change any reason that isn't yours, then delete this line.

## Which track
- Chose: Memory.
- Why: I was curious how a robot could use past experience to make sense of a new situation. It also suited what I know: I could build it with Python lists, dictionaries and classes, and check the results by hand.
- Considered and rejected: Spatial, because it relies on graphs, which I haven't studied much yet. Decision, because I didn't know enough about AI agents. I preferred to finish one track well in the time given.

## How to rank old notes
- Chose: points for room type, shared objects, mission and tags.
- Why: easy to explain and to check by hand.
- Considered and rejected: BM25 or an embedding model. 22 notes are too few to need them, and an embedding model is a large download.

## When to return nothing
- Chose: drop notes below 4 points.
- Why: the same mission is worth 3, so the mission alone can't make a match.
- Considered and rejected: always returning the best three. The garage question then returns a hallway note.

## What to do with a disproved belief
- Chose: mark it `contradicted`, and record the step that disproved it.
- Why: the task asks for the door's history.
- Considered and rejected: overwriting it, which loses the history.

## When two old notes disagree
- Chose: show both.
- Why: one may be right for this house, and the robot can't know which until it tries.
- Considered and rejected: trusting the newest or the most frequent note, because either would hide evidence.

## How sure a lesson is
- Chose: successes divided by all examples, with at least two successes.
- Why: simple, and a counterexample lowers it straight away.
- Considered and rejected: needing three successes. The hallway lesson has only two, so it would be lost.

## Which feature to remove for the ablation
- Chose: the score cutoff.
- Why: it is what lets the memory say "nothing relevant".
- Considered and rejected: removing the room match or the object match.

## Which failure to fix
- Chose: kitchens seen through doorways.
- Why: a small change with a clear before and after, 7/10 to 8/10.
- Considered and rejected: linking both sides of a door, which needs a bigger change to how doors are stored.
