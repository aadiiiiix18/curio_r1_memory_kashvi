"""My own scenarios. Run from the main folder: python3 -m pytest tests"""
from helpers import doors, move, new_memory

HALLWAY = {"location_id": "L1", "location_type": "hallway",
           "visible": ["plant", "doorway"], "mission": "find cup"}


# Checks: a door that changes three times. Right answer: open now, four beliefs kept.
def test_door_that_changes_three_times():
    mem = new_memory()
    mem.add_event(move(1, "L1", "N", "L1", "door_locked"))
    mem.add_event(move(2, "L1", "N", "L4"))
    mem.add_event(move(3, "L1", "N", "L1", "door_locked"))
    mem.add_event(move(4, "L1", "N", "L4"))
    history = doors(mem, "L1", "N")
    assert [b.status for b in history] == ["contradicted"] * 3 + ["known"]
    assert history[-1].fact == "N door from L1 is open"


# Checks: the old belief says which step disproved it.
def test_old_belief_points_to_the_step_that_disproved_it():
    mem = new_memory()
    mem.add_event(move(1, "L1", "N", "L1", "door_locked"))
    mem.add_event(move(2, "L1", "N", "L4"))
    assert doors(mem, "L1", "N")[0].counterexamples == ["current_run_step_2"]


# Checks: a robot with no diary yet. Right answer: empty results, no crash.
def test_empty_diary():
    mem = new_memory()
    assert mem.get_start_information() == {"start": None, "route": []}
    assert mem.visited() == []
    assert mem.failed_actions() == []
    assert mem.last_seen_at("L1") is None
    assert mem.get_context(HALLWAY)["conflicts"] == []


# Checks: a failed move is remembered, but adds nothing to the route.
def test_failed_move_is_not_in_the_route():
    mem = new_memory()
    mem.add_event(move(1, "L0", "N", "L1"))
    mem.add_event(move(2, "L1", "N", "L1", "door_locked"))
    mem.add_event(move(3, "L1", "W", "L3"))
    assert mem.get_start_information()["route"] == ["L0", "L1", "L3"]
    assert mem.failed_actions()[0]["step"] == 2


# Checks: walking into a wall is a failure, but not a locked door.
def test_no_doorway_is_not_a_locked_door():
    mem = new_memory()
    mem.add_event(move(1, "L0", "E", "L0", "no_doorway"))
    assert doors(mem, "L0", "E") == []
    assert mem.failed_actions()[0]["reason"] == "no_doorway"


# Checks: news about one door doesn't change another door in the same room.
def test_two_doors_are_separate():
    mem = new_memory()
    mem.add_event(move(1, "L1", "W", "L3"))
    mem.add_event(move(2, "L1", "N", "L1", "door_locked"))
    assert doors(mem, "L1", "W")[0].status == "known"


# Checks: a conflict names the old note and today's step.
def test_conflict_names_both_sources():
    mem = new_memory()
    mem.add_event(move(7, "L1", "N", "L1", "door_locked"))
    first = mem.get_context(HALLWAY)["conflicts"][0]
    assert first["prior_source"] == "exp_001"
    assert first["current_source"] == "current_run_step_7"


# Checks: the conflict goes away once the door is open again.
def test_no_conflict_after_the_door_opens():
    mem = new_memory()
    mem.add_event(move(1, "L1", "N", "L1", "door_locked"))
    mem.add_event(move(2, "L1", "N", "L4"))
    assert mem.get_context(HALLWAY)["conflicts"] == []


# Checks: when two old notes disagree (009 locked, 010 open), show both.
def test_disagreeing_old_notes_are_both_shown():
    found = new_memory().get_context(HALLWAY)["prior"]
    ids = [note["id"] for note in found]
    assert "exp_009" in ids and "exp_010" in ids


# Checks: a lesson keeps its counterexample, which lowers its confidence.
def test_lesson_keeps_counterexample():
    lesson = new_memory().consolidate()[0]
    assert lesson.counterexamples == ["exp_009"]
    assert lesson.confidence < 1


def test_consolidating_twice_does_not_store_duplicate_lessons():
    mem = new_memory()
    first = mem.consolidate()
    second = mem.consolidate()

    assert len(first) == 1
    assert second == first
    stored = [
        belief for belief in mem.beliefs
        if belief.source == "consolidated_prior_experiences"
    ]
    assert stored == first
