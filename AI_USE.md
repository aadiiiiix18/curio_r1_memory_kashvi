# AI use

TODO: check that every line is true for you, then delete this line.

| agent and model | what I used it for | which files / parts |
|---|---|---|
| ChatGPT (TODO: model) | Setup help, and the first version of the memory functions, which I pasted in and ran | `memory.py` |
| Claude Opus 5.6 | Explaining the brief, a practice course, reviewing and fixing the code, writing the tests and scripts, drafting the documents | `memory.py`, `tests/`, `README.md`, `writeup.md`, `DECISIONS.md`, this file |
| TODO: any agent used inside VS Code, or delete this row | | |

I mostly used chat assistants: they gave me code, and I put it in the project and ran it.

**How I split the work before handing it to the agent:**
One piece at a time: retrieval, then the diary functions, then changing doors and conflicts, then lessons. Tests, numbers and documents came after the code.

**One thing the agent got wrong, and how I caught it:**
ChatGPT's `get_context()` made demo 4 say `ok`, but its list of conflicts was empty. It looked for `events` inside the old notes, which don't have any. I found out when I asked Claude to review the project. I learned that `ok` only means the code didn't crash.

Claude also got one wrong. A command it gave me joined two lines of `.gitignore`, so cache files were uploaded. Claude found it on a later check of the repo, and I cleaned it up.

**One part I wrote or rewrote fully myself, and why:**
TODO: this must be true. If there isn't one yet, write one more test or question yourself, then describe it here.

**Missing logs:**
TODO: say here if any part of your ChatGPT chats couldn't be recovered. Otherwise delete this.
