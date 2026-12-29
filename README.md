# Curio Round 1: Memory

**Track:** 01, Memory
**Name:** Kashvi Pareek
**Python:** 3.10 or newer
**Screen recording:** https://youtu.be/an2OkvB4XhY

A memory for a robot exploring a house. It keeps notes from earlier houses apart from what happened in this run, and shows both when they disagree.

## Install

Run from the main folder:

```bash
python3 -m pip install -r requirements.txt
```

On Windows, use `python` in place of `python3`.

## Run the demos

```bash
cd round1/track1_memory
python3 starter/run_demos.py
cd ../..
```

This writes eight files to `round1/track1_memory/outputs/`.

## Run the tests and the numbers

Run from the main folder:

```bash
python3 -m pytest tests
python3 tests/evaluate.py
python3 tests/failures.py
```

| Questions | With cutoff | Without cutoff |
|---|---|---|
| Kit (5) | 5/5 | 4/5 |
| My own (11) | 9/11 | 8/11 |

A question is correct when the first note returned is the expected one, or when nothing is returned and nothing was expected.

## Where things are

| Path | What it is |
|---|---|
| `round1/track1_memory/starter/memory.py` | The memory |
| `round1/track1_memory/outputs/` | Demo results |
| `tests/` | My scenarios, accuracy script and failure examples |
| `writeup.md` | Design, results and failures |
| `DEVLOG.md`, `DECISIONS.md`, `AI_USE.md` | Records of the work |
| `agent/` | AI setup and raw logs |
| `KIT_README.md` | The kit's original README |

## Interface changes

- `Belief.kind` also uses `door` and `observation`, besides the kit's `inferred`.
- Current-run sources are written `current_run_step_4`, not `step:4`.
- `get_context()["prior"]` lists each note's `id` and `score`, not the whole note.
- `retrieve()` has an extra optional argument, `cutoff`.

## What is incomplete

- Rooms are matched by exact name, so "corridor" and "hallway" don't match.
- Each side of a door is remembered separately.
- `get_context()` doesn't pass on things seen through doorways. `retrieve()` can use them.
- A match can be too weak: an unknown room that shares one object and the mission still returns a note.
