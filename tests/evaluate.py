"""Measures retrieval, with and without the score cutoff.
Run from the main folder: python3 tests/evaluate.py

A question is correct when the first note returned is the one I expected.
None means the right answer is "nothing relevant".
"""
import json

from helpers import TRACK, new_memory

KIT_EXPECTED = {"q1_retrieve": "exp_003", "q2_kitchen_glimpse": "exp_022",
                "q3_conflict": "exp_001", "q4_occlusion": "exp_008",
                "q5_unknown": None}
KIT = [(q["id"], q["situation"], KIT_EXPECTED[q["id"]])
       for q in json.loads((TRACK / "test_situations.json").read_text())
       if q["id"] in KIT_EXPECTED]


def ask(room, visible, mission, glimpses=None):
    return {"location_type": room, "visible": visible, "mission": mission,
            "glimpses": glimpses or {}}


OWN = [
    ("storage room", ask("storage", ["box"], "find cup"), "exp_005"),
    ("closet", ask("closet", ["vacuum"], "find cup"), "exp_018"),
    ("cup on sofa", ask("living_room", ["sofa", "tv", "cup"],
                        "find cup next to saucer"), "exp_006"),
    ("mug mix-up", ask("dining_room", ["mug", "saucer"],
                       "find cup next to saucer"), "exp_019"),
    ("cup in kitchen", ask("kitchen", ["cup", "saucer", "counter"],
                           "find cup next to saucer, avoid kitchen"), "exp_014"),
    ("office sign", ask("corridor", ["sign"], "find printer"), "exp_011"),
    ("unknown bathroom", ask("bathroom", ["bathtub"], "find cup"), None),
    ("corridor for hallway", ask("corridor", ["plant"], "find cup"), "exp_001"),
    ("kitchen glimpse", ask("hallway", ["doorway"], "find cup",
                            {"W": ["fridge", "stove"]}), "exp_002"),
    ("balcony with plant", ask("balcony", ["plant"], "find cup"), None),
    ("green cup on shelf", ask("dining_room", ["shelf", "cup"], "find cup next to saucer"), "exp_013"),
]


def run(name, questions, cutoff):
    correct = 0
    print(f"\n{name}, cutoff={cutoff}")
    for label, situation, expected in questions:
        found = new_memory().retrieve(situation, cutoff=cutoff)
        got = found[0][0]["id"] if found else None
        correct += got == expected
        mark = "ok  " if got == expected else "MISS"
        print(f"  {mark} {label}: expected {expected}, got {got}")
    return f"{correct}/{len(questions)}"


if __name__ == "__main__":
    results = [(name, run(name, qs, 4), run(name, qs, 0))
               for name, qs in (("Kit questions", KIT), ("My questions", OWN))]
    print("\n                 with cutoff   without cutoff")
    for name, normal, ablated in results:
        print(f"{name:<16} {normal:<13} {ablated}")
