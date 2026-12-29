"""Three situations my memory still gets wrong.
Run from the main folder: python3 tests/failures.py
"""
from helpers import doors, move, new_memory


def show(title, does, should):
    print(f"\n{title}\n  does:   {does}\n  should: {should}")


# 1. Room names must match exactly.
found = new_memory().retrieve({
    "location_type": "corridor", "visible": ["plant"], "mission": "find cup"})
show("1. A corridor that is really a hallway",
     f"returns {[(note['id'], score) for note, score in found]}",
     "put exp_001 first, the hallway note with a plant")

# 2. Each side of a door is remembered separately.
mem = new_memory()
mem.add_event(move(1, "L1", "N", "L4"))
mem.add_event(move(2, "L4", "S", "L4", "door_locked"))
show("2. The same door from its other side",
     [f"{b.fact} ({b.status})"
      for b in doors(mem, "L1", "N") + doors(mem, "L4", "S")],
     "know this is one door, and that it is locked now")

# 3. One shared object plus the same mission is enough to match.
found = new_memory().retrieve({
    "location_type": "balcony", "visible": ["plant"], "mission": "find cup"})
show("3. A balcony, which no old note is about",
     f"returns {[(note['id'], score) for note, score in found]}",
     "return nothing, because no note is about balconies")
