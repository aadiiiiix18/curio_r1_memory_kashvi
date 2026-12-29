"""Shared set-up for the tests and the scripts."""
import sys
from pathlib import Path

TRACK = Path(__file__).resolve().parent.parent / "round1" / "track1_memory"
sys.path.insert(0, str(TRACK / "starter"))
from memory import Memory  # noqa: E402


def new_memory():
    """A memory with the 22 old notes and an empty diary."""
    return Memory(TRACK / "prior_experiences.json")


def move(step, room, direction, arrived_at, reason=None):
    """One diary event. Give a reason to make the move fail."""
    if reason:
        outcome = {"status": "failed", "reason": reason}
    else:
        outcome = {"status": "success"}
    return {"step": step, "location_id": room, "observed": [],
            "action": {"action": "MOVE_TO_ADJACENT_LOCATION",
                       "direction": direction},
            "outcome": outcome, "arrived_at": arrived_at}


def doors(memory, room, direction):
    """Every belief about one door, oldest first."""
    return [b for b in memory.beliefs
            if b.kind == "door" and b.location == room
            and b.fact.startswith(f"{direction} door")]
