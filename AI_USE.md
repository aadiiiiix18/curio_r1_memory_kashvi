# AI use

TODO: check that every line is true for you, then delete this line.

| agent and model | what I used it for | which files / parts |
|---|---|---|
| ChatGPT 6 | Setup help, and the first version of the memory functions, which I pasted in and ran | `memory.py` |
| Claude Opus 5.6 | Explaining the brief, a practice course, reviewing and fixing the code, writing the tests and scripts, drafting the documents | `memory.py`, `tests/`, `README.md`, `writeup.md`, `DECISIONS.md`, `DEVLOG.md`, `agent/SETUP.md`, this file |
| GitHub Copilot, agent mode, Copilot Fusion Standard | Stopping `consolidate()` storing the same lesson twice, and adding a test for it | `memory.py`, `tests/test_memory.py` |

I mostly used chat assistants: they gave me code, and I put it in the project and ran it. For the duplicate lessons fix, I used Copilot's agent mode, which edited the files and ran the tests itself.

**How I split the work before handing it to the agent:**
One piece at a time: retrieval, then the diary functions, then changing doors and conflicts, then lessons. Tests, numbers and documents came after the code.

**One thing the agent got wrong, and how I caught it:**
ChatGPT's `get_context()` made demo 4 say `ok`, but its list of conflicts was empty. It looked for `events` inside the old notes, which don't have any. I found out when I asked Claude to review the project. I learned that `ok` only means the code didn't crash.

Claude also got one wrong. A command it gave me joined two lines of `.gitignore`, so cache files were uploaded. Claude found it on a later check of the repo, and I cleaned it up.

**One part I wrote or rewrote fully myself, and why:**
I chose the "green cup on shelf" question in `tests/evaluate.py`: the situation, and the note I expected (`exp_013`). Claude put it into the code format. My reason:

Note 13 is about a time the robot got it wrong. It was looking for the cup next to the saucer, saw a green cup on a shelf in the dining room and took a picture of that one. But the right cup was on the table, next to a saucer.

I think it should remember this because otherwise it could do the same thing again. Note 3 says the cup is usually on the dining table, and note 13 reminds it that not every cup is the right one, so it should check for the saucer first. It only happened once though, so it's more of a warning than a rule.
