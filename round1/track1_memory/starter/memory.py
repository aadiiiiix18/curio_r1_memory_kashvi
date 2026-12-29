"""Track 1 starter. Loading, storage and the interface are done. The thinking is yours.

Replace every `raise NotImplementedError`. You may change anything, as long as the three
Round 2 functions (add_event, get_context, get_start_information) keep their inputs and outputs.
"""
import json
from dataclasses import dataclass, field, asdict
from pathlib import Path


@dataclass
class Belief:
    """One remembered fact, with where it came from (provenance)."""
    fact: str                      # e.g. "door N of L1 is locked"
    location: str | None           # e.g. "L1"
    source: str                    # step number ("step:9") or experience id ("exp_001")
    observed_at: int | str         # step number, or a date for prior experiences
    confidence: float              # 0 to 1
    status: str = "known"          # known | unknown | inferred | contradicted
    kind: str = "observed"         # observed | inferred
    persistence: str = "temporary" # persistent (e.g. "kitchens have fridges") | temporary (e.g. "door locked now")
    supporting: list = field(default_factory=list)   # sources that agree
    counterexamples: list = field(default_factory=list)


class Memory:
    def __init__(self, prior_path):
        self.prior = json.loads(Path(prior_path).read_text())
        self.events = []      # current-run events, in order
        self.beliefs = []     # Belief objects, built from events and consolidation

    # ------------------------------------------------------------ prior layer
    def retrieve(self, situation, k=3, cutoff=4):
        """Return up to k relevant prior experiences as [(experience, score), ...].
        Return [] when nothing is relevant (test q5_unknown)."""
        scored = []

        for experience in self.prior:
            old = experience["situation"]
            score = 0

            # Room type match
            if old.get("location_type") == situation.get("location_type"):
                score += 3

            # Visible object matches
            old_visible = set(old.get("visible", []))
            new_visible = set(situation.get("visible", []))
            for things in situation.get("glimpses", {}).values():
                new_visible.update(things)
            score += 2 * len(old_visible & new_visible)

            # Mission match
            old_mission = old.get("mission", "").lower()
            new_mission = situation.get("mission", "").lower()

            if old_mission == new_mission:
                score += 3
            elif old_mission in new_mission or new_mission in old_mission:
                score += 1

            # Matching tags
            tags = set(experience.get("tags", []))
            score += len(tags & new_visible)

            # Drop weak matches. The ablation runs with cutoff=0.
            if score >= cutoff:
                scored.append((experience, score))

        scored.sort(key=lambda item: item[1], reverse=True)

        return scored[:k]
    # ------------------------------------------------------- current-run layer
    def add_event(self, event):
        self.events.append(event)
        self._update_beliefs(event)

   
    def _update_beliefs(self, event):
        step = event.get("step")
        location = event.get("location_id")
        source = f"current_run_step_{step}"

        action = event.get("action", {})
        outcome = event.get("outcome", {})
        status = outcome.get("status")

        # Remember what was observed in the room.
        for obj in event.get("observed", []):
            label = obj.get("label")
            if not label:
                continue

            fact = f"{label} observed at {location}"

            self.beliefs.append(Belief(
                fact=fact,
                location=location,
                source=source,
                observed_at=step,
                confidence=0.95,
                status="known",
                kind="observation",
                persistence="temporary",
                supporting=[source]
            ))

        # Remember the result of movement attempts.
        if action.get("action") == "MOVE_TO_ADJACENT_LOCATION":
            direction = action.get("direction")

            if direction:
                if outcome.get("reason") == "door_locked":
                    fact = f"{direction} door from {location} is locked"
                elif status == "success":
                    fact = f"{direction} door from {location} is open"
                else:
                    fact = None

                if fact:
                    # Mark older opposite door beliefs as contradicted.
                    for belief in self.beliefs:
                        if (
                            belief.location == location
                            and belief.kind == "door"
                            and direction in belief.fact
                            and belief.fact != fact
                        ):
                            belief.status = "contradicted"
                            belief.counterexamples.append(source)

                    self.beliefs.append(Belief(
                        fact=fact,
                        location=location,
                        source=source,
                        observed_at=step,
                        confidence=0.95,
                        status="known",
                        kind="door",
                        persistence="temporary",
                        supporting=[source]
                    ))

    def visited(self):
        locations = []

        for event in self.events:
            # The room the robot was in, then the room it ended up in.
            for location in (event.get("location_id"), event.get("arrived_at")):
                if location and location not in locations:
                    locations.append(location)

        return locations

    def last_seen_at(self, location_id):
        matching = [
            event for event in self.events
            if event.get("location_id") == location_id
        ]

        if not matching:
            return None

        latest = max(matching, key=lambda e: e["step"])

        return {
            "location_id": location_id,
            "step": latest["step"],
            "source": f"current_run_step_{latest['step']}",
            "observed": latest.get("observed", [])
        }

    def failed_actions(self):
        failures = []

        for event in self.events:
            if event.get("outcome", {}).get("status") == "failed":
                failures.append({
                    "step": event.get("step"),
                    "location_id": event.get("location_id"),
                    "action": event.get("action", {}).get("action"),
                    "direction": event.get("action", {}).get("direction"),
                    "reason": event.get("outcome", {}).get("reason")
                })

        return failures

    def get_start_information(self):
        if not self.events:
            return {"start": None, "route": []}

        # The run begins in the room of the first event.
        start = self.events[0].get("location_id")
        route = [start]

        # Only a move that changed rooms adds to the route.
        for event in self.events:
            destination = event.get("arrived_at")

            if destination and destination != event.get("location_id"):
                route.append(destination)

        return {
            "start": start,
            "route": route
        }

    # ------------------------------------------------------------- both layers
    
    def get_context(self, current_observation):
        location = current_observation.get("location_id")
        visible = set(current_observation.get("visible", []))
        mission = current_observation.get("mission", "")

        # Find relevant prior experiences.
        situation = {
            "location_type": current_observation.get("location_type"),
            "visible": list(visible),
            "mission": mission
        }
        prior_matches = self.retrieve(situation, k=5)

        # Find current-run beliefs at this location.
        current_beliefs = [
            vars(b) for b in self.beliefs
            if b.location == location
        ]

        # Find conflicts between old experiences and new evidence.
        conflicts = []

        for experience, score in prior_matches:
            direction = experience["action"].get("direction")
            if not direction or experience["outcome"] != "success":
                continue

            # The newest belief about this door that is still current.
            current = None
            for belief in self.beliefs:
                if (
                    belief.kind == "door"
                    and belief.location == location
                    and belief.fact.startswith(f"{direction} door")
                    and belief.status == "known"
                ):
                    current = belief

            if current and current.fact.endswith("locked"):
                conflicts.append({
                    "prior_source": experience["id"],
                    "prior_claim": experience["lesson"],
                    "current_source": current.source,
                    "current_evidence": current.fact
                })

        # Find unknown information.
        unknowns = []

        if not current_beliefs:
            unknowns.append(
                f"No current-run evidence available for {location}"
            )

        # Exits seen here: from this observation and from earlier EXPLOREs.
        exits = set()
        for item in current_observation.get("exits", []):
            exits.add(item if isinstance(item, str) else item["direction"])
        for event in self.events:
            if event.get("location_id") == location:
                exits.update(event.get("outcome", {}).get("glimpses", {}))

        # Exits the robot has tried from this room.
        tried = {
            event["action"].get("direction") for event in self.events
            if event.get("location_id") == location
        }

        for direction in sorted(exits - tried):
            unknowns.append(
                f"{direction} exit from {location} has not been tried"
            )

        return {
            "prior": [
                {"id": exp.get("id"), "score": score}
                for exp, score in prior_matches
            ],
            "current_run": current_beliefs,
            "conflicts": conflicts,
            "unknowns": unknowns
        }


    
    def consolidate(self, min_support=2):
        groups = {}
        stored_lessons = {
            (belief.source, belief.fact)
            for belief in self.beliefs
            if belief.source == "consolidated_prior_experiences"
        }

        # Group similar prior experiences.
        for exp in self.prior:
            situation = exp.get("situation", {})
            action = exp.get("action", {})
            if (
                situation.get("location_type") in (None, "any")
                or situation.get("mission") in (None, "", "any")
            ):
                continue

            key = (
                situation.get("location_type"),
                situation.get("mission"),
                action.get("action"),
                action.get("direction")
            )

            if not action.get("action"):
                continue

            groups.setdefault(key, []).append(exp)

        consolidated = []

        for key, experiences in groups.items():
            successes = [
                exp for exp in experiences
                if exp.get("outcome") == "success"
            ]

            failures = [
                exp for exp in experiences
                if exp.get("outcome") != "success"
            ]

            support_count = len(successes)
            counter_count = len(failures)
            

            if support_count < min_support:
                continue

            confidence = support_count / (
                support_count + counter_count
            )

            room, mission, action, direction = key
            if direction:
                action_description = f"{action} towards {direction}"
            else:
                action_description = action

            fact = (
                f"In a {room}, for mission '{mission}', "
                f"{action_description} has historically succeeded."
            )

            belief = Belief(
                fact=fact,
                location=None,
                source="consolidated_prior_experiences",
                observed_at="historical",
                confidence=confidence,
                status="inferred",
                kind="inferred",
                persistence="persistent",
                supporting=[
                    exp["id"] for exp in successes
                ],
                counterexamples=[
                    exp["id"] for exp in failures
                ]
            )

            consolidated.append(belief)

        new_lessons = []
        for belief in consolidated:
            key = (belief.source, belief.fact)
            if key not in stored_lessons:
                new_lessons.append(belief)
                stored_lessons.add(key)

        self.beliefs.extend(new_lessons)
        return consolidated


    def save(self, path):
        Path(path).write_text(json.dumps({"events": self.events,
                                          "beliefs": [asdict(b) for b in self.beliefs]}, indent=2))


def load_events(path):
    return [json.loads(line) for line in Path(path).read_text().splitlines() if line.strip()]
