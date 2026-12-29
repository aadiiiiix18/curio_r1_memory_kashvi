"""Three situations my memory still gets wrong.
Run from the main folder: python3 tests/failures.py
"""
from helpers import doors, move, new_memory


def show(title, does, should):
    print(f"\n{title}\n  does:   {does}\n  should: {should}")


# 1. Rooms seen through a doorway are ignored by retrieve().
found = new_memory().retrieve({
    "location_type": "hallway", "visible": ["doorway"], "mission": "find cup",
    "glimpses": {"W": ["fridge", "stove"]}})
show("1. Kitchen seen through a doorway",
     f"returns {[note['id'] for note, score in found]}",
     "put exp_002 first, the note about a fridge and stove to the west")

# 2. Each side of a door is remembered separately.
mem = new_memory()
mem.add_event(move(1, "L1", "N", "L4"))
mem.add_event(move(2, "L4", "S", "L4", "door_locked"))
show("2. The same door from its other side",
     [f"{b.fact} ({b.status})"
      for b in doors(mem, "L1", "N") + doors(mem, "L4", "S")],
     "know this is one door, and that it is locked now")

# 3. Running consolidate() again stores the same lesson again.
mem = new_memory()
mem.consolidate()
mem.consolidate()
show("3. Making lessons twice",
     f"stores {len(mem.beliefs)} beliefs",
     "store 1 lesson")
