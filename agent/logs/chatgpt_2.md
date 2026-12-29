No worries! That's a Windows PowerShell security restriction, not a Python problem.

Let's avoid changing your system's security settings. We'll activate the environment using Command Prompt instead.

Step 1: In VS Code, open the terminal dropdown (small arrow next to the + button).

Step 2: Select Command Prompt (cmd).

Step 3: Run:
.venv\Scripts\activate.bat
You should see (.venv) at the beginning of the terminal line.

Tell me if that appears!
i cant find cmd prompt
No problem! We can open it directly from VS Code.
1. Go to the VS Code terminal.
2. Click the small arrow (⌄) next to the + icon in the terminal panel.
3. A dropdown should appear. Look for Command Prompt or cmd.
If you still can't find it, there's an even easier way:

In your existing PowerShell terminal, run:
cmd
Press Enter.

Your terminal should switch to Command Prompt. Then run:
.venv\Scripts\activate.bat
Tell me what happens!
nothing\
Okay, let's not get stuck on activation. We can actually continue without activating the virtual environment.

In your existing VS Code terminal, type:
.venv\Scripts\python.exe --version
Press Enter.

You should see Python 3.14.7 (or the version installed in the environment).

Tell me what it displays. We'll use this Python directly, so we can avoid the PowerShell restriction entirely.
ye
Did it show Python 3.14.7? If yes, we're good!

You don't need to activate the environment. We can run everything using .venv\Scripts\python.exe directly.

Next, run:
.venv\Scripts\python.exe -m pip install -r requirements.txt
Let me know whether it installs successfully or gives an error.
can we activate it
Yes! Let's activate it properly. We can fix the PowerShell restriction just for your Windows user account.

In your existing VS Code PowerShell terminal, run:
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
If it asks for confirmation, type:
Y
Then try activating again:
.venv\Scripts\Activate.ps1
You should see (.venv) at the beginning of your terminal prompt.

This changes the script policy for your user account, not the entire computer. If your computer is managed by an administrator and blocks the change, tell me the exact error.
it didnt ask
That's fine! It may have applied the setting without asking for confirmation.

Now run this again:
.venv\Scripts\Activate.ps1
Check whether (.venv) appears at the beginning of your terminal prompt.

Tell me what happens.
ye , nothing happend
That's okay! When you say nothing happened, do you mean:
1. The command ran and returned to the normal prompt, but there's no (.venv).
2. The command ran and you can now see (.venv) at the beginning.
3. It is stuck and you can't type anything.
Which one?
2. but i could see venv before too
Ahh, okay! If you can see (.venv) at the beginning, your virtual environment is activated. That's exactly what we want.

Let's verify it properly.

Run:
python --version
Then:
python -c "import sys; print(sys.executable)"
The second command should show a path ending in:
Curio_Recruitment_Kit\.venv\Scripts\python.exe
If it does, we're officially set up!
yes
Perfect! Your virtual environment is activated and Python is working correctly. 🎉

Now we're ready to set up the Curio project dependencies.

Run:
python -m pip install -r requirements.txt
Wait for it to finish and send me the output (or any error). We'll continue from there, one step at a time.
i accidentally closed terminal
No worries! Nothing is lost. Your virtual environment still exists.

Just reopen the terminal:
1. In VS Code, press Ctrl + ` (the key below Esc).
2. A new terminal will open.
3. It will probably open in PowerShell.
Since closing the terminal deactivates the environment, activate it again:
.venv\Scripts\Activate.ps1
You should see (.venv) again.

Then we'll continue with installing the requirements.
yes
Great! Now run:
python -m pip install -r requirements.txt
This installs the libraries required for the Curio project.

Wait until it finishes, then send me what the terminal displays.
[notice] A new release of pip is available: 26.2.1 -> 26.3.1
[notice] To update, run: python.exe -m pip install --upgrade pip
(.venv) PS C:\[REDACTED]\[REDACTED]\Desktop\Curio_Recruitment_Kit> python -m pip install -r requirements.txt^C
Good news: your environment is working!

But I notice the ^C at the end. That means the installation was interrupted, probably because you pressed Ctrl + C.

Let's run it again:
python -m pip install -r requirements.txt
This time, let it finish. It might take a little while. Don't close the terminal or press Ctrl + C.

When it's done, send me the last few lines of the output.
[notice] A new release of pip is available: 26.2.1 -> 26.3.1
[notice] To update, run: python.exe -m pip install --upgrade pip
(.venv) PS C:\[REDACTED]\[REDACTED]\Desktop\Curio_Recruitment_Kit>
Great! You're back at the terminal prompt, and there are no visible errors. The pip update notice is harmless; you can ignore it.

Now let's run the project's smoke test.
python smoke_test.py
This checks whether the project is set up correctly.

Send me the complete output, even if it shows errors. We'll fix them one by one.
is it installed??
It looks like the command finished, but I can't confirm whether the dependencies were installed just from the pip notice.

Let's verify.

Run:
python -m pip list
This will show the installed packages in your virtual environment.

Also, the fact that you're seeing (.venv) means your virtual environment is active. That's good!

You can send me the output and I'll check it.
Package Version
------- -------
pillow  13.0.0
pip     26.2.1
Okay, this tells us something important!

Currently, your virtual environment has:
- pillow 13.0.0
- pip 26.2.1
So only Pillow is installed as a project dependency (apart from pip itself).

Let's check your requirements.txt.

Run:
Get-Content requirements.txt
Send me what it displays. I want to check whether the file is empty or whether the installation didn't complete.
pillow>=10.0
Perfect! That means your requirements.txt contains only:
pillow>=10.0
And you have Pillow 13.0.0 installed, so your project dependency is successfully installed!

We're ready for the next step.

Run:
python smoke_test.py
Send me the output.
(.venv) PS C:\[REDACTED]\[REDACTED]\Desktop\Curio_Recruitment_Kit> python smoke_test.py
ok    python version
ok    pillow installed
ok    simulator reset and one step
ok    track 1 starter imports
ok    track 2 starter imports
ok    track 3 starter imports

all good, pick a track
LET'S GO! Your setup is completely successful. 🎉

The smoke test passed all six checks, including the Track 1 starter imports.

For the recruitment task, I'd recommend Track 01 – Memory.

It involves building a memory system for a simulated robot, including:
- Short-term memory: What happened during the current run.
- Long-term memory: What the robot has learned from previous experiences.
- Retrieval: Finding relevant past experiences.
- Consolidation: Turning repeated observations into useful beliefs.
We can build it step by step, understand the code rather than blindly copy it, and test each feature.

Next step: Let's enter Track 1.

Run:
cd round1/track1_memory
Then:
dir
Send me the output so I can see the files you're starting with.
(.venv) PS C:\[REDACTED]\[REDACTED]\Desktop\Curio_Recruitment_Kit\round1\track1_memory> dir


    Directory: C:\[REDACTED]\[REDACTED]\Desktop\Curio_Recruitment_Kit\round1\t
    rack1_memory


Mode                 LastWriteTime         Length Name               
----                 -------------         ------ ----               
d-----        12/27/2026   1:23 PM                starter            
-a----        12/27/2026   1:03 PM           2613 current_run_door_ch
                                                  anges.jsonl        
-a----        12/27/2026   1:03 PM           3378 current_run_example
                                                  .jsonl             
-a----        12/27/2026   1:03 PM          11357 prior_experiences.j
                                                  son                
-a----        12/27/2026   1:03 PM           1588 test_situations.jso
                                                  n
Perfect! You're in the correct folder. We have the starter code and four data files.

Here's what each file likely contains:
File	Purpose
starter/	Code you'll work on
current_run_door_changes.jsonl	Door changes during a run
current_run_examples.jsonl	Example events from a run
prior_experiences.json	Previously stored experiences
test_situations.json	Situations to test your memory system
Next, let's inspect the starter folder.

Run:
dir starter
Send me the output.

We'll first understand the existing code and project structure before changing anything. I don't want you coding blindly.
Directory: C:\[REDACTED]\[REDACTED]\Desktop\Curio_Recruitment_Kit\round1\t
    rack1_memory\starter


Mode                 LastWriteTime         Length Name               
----                 -------------         ------ ----               
d-----        12/27/2026   1:23 PM                __pycache__        
-a----        12/27/2026   1:03 PM           3410 memory.py          
-a----        12/27/2026   1:03 PM           1873 run_demos.py
Excellent. We have two important files:
- memory.py — this is where we'll implement the memory system.
- run_demos.py — this runs demonstrations of the system.
We'll work primarily in memory.py.

Before changing anything, let's understand what the starter code already gives us.

Open memory.py in VS Code:
1. In the Explorer panel on the left, expand starter.
2. Click memory.py.
3. Press Ctrl + A, then Ctrl + C.
4. Paste the contents here.
We'll go through the code together and identify:
- What's already implemented.
- What's incomplete.
- What we need to build.
- How the different memory components connect.
Don't modify anything yet. First, let's understand the foundation.
"""Track 1 starter. Loading, storage and the interface are done. The thinking is yours.

Replace every raise NotImplementedError. You may change anything, as long as the three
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
    def retrieve(self, situation, k=3):
        """Return up to k relevant prior experiences as [(experience, score), ...].
        Return [] when nothing is relevant (test q5_unknown)."""
        raise NotImplementedError("retrieve: score prior experiences against the situation")

    # ------------------------------------------------------- current-run layer
    def add_event(self, event):
        self.events.append(event)
        self._update_beliefs(event)

    def _update_beliefs(self, event):
        """TODO: turn an event into Beliefs with provenance. Mark older beliefs it contradicts.
        Left empty so the starter runs. Fill it in."""
        pass

    def visited(self):
        raise NotImplementedError

    def last_seen_at(self, location_id):
        raise NotImplementedError

    def failed_actions(self):
        raise NotImplementedError

    def get_start_information(self):
        """-> {"start": "L0", "route": ["L0", "L1", ...]}"""
        raise NotImplementedError

    # ------------------------------------------------------------- both layers
    def get_context(self, current_observation):
        """-> {"prior": [...], "current_run": [...], "conflicts": [...], "unknowns": [...]}
        unknowns: what memory has no evidence about (a curiosity signal)."""
        raise NotImplementedError

    def consolidate(self, min_support=3):
        """Turn repeated observations into a cautious lesson (a persistent Belief).
        Keep the supporting sources. A counterexample lowers confidence, it doesn't delete."""
        raise NotImplementedError

    def save(self, path):
        Path(path).write_text(json.dumps({"events": self.events,
                                          "beliefs": [asdict(b) for b in self.beliefs]}, indent=2))


def load_events(path):
    return [json.loads(line) for line in Path(path).read_text().splitlines() if line.strip()]
Now we're getting to the interesting part. This is actually a good starter: the loading, storage and interface are already provided. Your main job is to build the intelligence behind the memory system.

Let's understand the architecture before coding.
1. What we're building
Your Memory class has two memory layers:
Layer 1
Prior experiences (long-term memory)

The robot remembers previous experiences and retrieves relevant ones when it encounters a new situation.
Layer 2
Current-run memory (short-term memory)

The robot remembers what happened during its current run: locations visited, objects seen, failed actions and door states.
Layer 3
Consolidation

The robot identifies repeated observations and turns them into longer-term lessons, while keeping track of contradictory evidence.
2. What each function needs to do
Function	Responsibility
retrieve()	Find relevant past experiences
_update_beliefs()	Convert events into remembered facts
visited()	Return visited locations
last_seen_at()	Find where an object was last seen
failed_actions()	Track unsuccessful actions
get_start_information()	Recover starting location and route
get_context()	Combine relevant memories
consolidate()	Learn from repeated observations
One important concept: provenance.

A memory shouldn't just say:

"Door at L1 is locked."

It should also remember:
- Where did this information come from?
- At which step was it observed?
- How confident are we?
- Has anything contradicted it?
That's what the Belief dataclass is designed to capture.
3. Our next step
Before writing code, I want to understand the actual data formats. Otherwise, we might write functions that work in theory but fail your recruitment tests.

Please open run_demos.py and paste its contents here.

Then we'll inspect the JSON files and build the functions in a sensible order, testing each one as we go.

Our goal is to understand and implement the system ourselves, not just make the smoke test pass.
"""Runs every required Track 1 demo and writes outputs/demo_*.json.

    cd round1/track1_memory && python starter/run_demos.py
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent.parent / "common"))
from memory import Memory, load_events  # noqa: E402
from demo_output import run_demo  # noqa: E402

DATA = HERE.parent
situations = {q["id"]: q for q in json.loads((DATA / "test_situations.json").read_text())}

mem = Memory(DATA / "prior_experiences.json")
for ev in load_events(DATA / "current_run_example.jsonl"):
    mem.add_event(ev)

run_demo("1_retrieve", lambda: mem.retrieve(situations["q1_retrieve"]["situation"]), situations["q1_retrieve"])
new_event = {"step": 12, "location_id": "L1", "observed": [{"label": "plant", "attributes": {}}],
             "action": {"action": "EXPLORE"}, "outcome": {"status": "success"}, "arrived_at": "L1"}
run_demo("2_add_observation", lambda: (mem.add_event(new_event), mem.last_seen_at("L1"))[1], new_event)
run_demo("3_failed_actions", mem.failed_actions, "current_run_example.jsonl")
run_demo("4_conflict", lambda: mem.get_context({"location_id": "L1", **situations["q3_conflict"]["situation"]}),
         situations["q3_conflict"])
run_demo("5_start_and_route", mem.get_start_information, None)
run_demo("6_nothing_relevant", lambda: mem.retrieve(situations["q5_unknown"]["situation"]), situations["q5_unknown"])

mem2 = Memory(DATA / "prior_experiences.json")
for ev in load_events(DATA / "current_run_door_changes.jsonl"):
    mem2.add_event(ev)
run_demo("7_door_now", lambda: mem2.get_context({"location_id": "L1"}), situations["q6_door_now"])
run_demo("8_consolidation", lambda: [vars(b) for b in (mem.consolidate() or mem.beliefs) if b.persistence == "persistent"],
         "all prior experiences + current run")
Worked for 4s
Great. Now we know exactly how the project will be evaluated: run_demos.py runs eight demonstrations covering retrieval, observations, failed actions, conflicts, routes, unknown situations, changing door states and consolidation.

This is useful because we can build and test against the actual expected behaviour instead of guessing.

I also noticed something important:
mem.add_event(new_event)
mem.last_seen_at("L1")
The demo expects adding an observation to immediately update the memory. So add_event() and _update_beliefs() need to work together.

Before implementing, we need to inspect the actual event and experience structures. The task specifically requires preserving evidence sources and handling changing door states. Curio_Recruitment_Tasks.pdf


Let's do this in a simple way.

In your VS Code terminal, run:
Get-Content test_situations.json
Paste the output here.

We'll start with retrieve() because it's our first required demo. I'll explain the scoring logic, you'll understand why we're choosing it, and then we'll implement it together.
t_situations.json
[
  {
    "id": "q1_retrieve",
    "situation": {
      "location_type": "dining_room",
      "visible": [
        "dining_table",
        "cup"
      ],
      "mission": "find cup next to saucer"
    }
  },
  {
    "id": "q2_kitchen_glimpse",
    "situation": {
      "location_type": "hallway",
      "visible": [
        "doorway"
      ],
      "glimpses": {
        "W": [
          "fridge",
          "stove"
        ]
      },
      "mission": "avoid kitchen"
    }
  },
  {
    "id": "q3_conflict",
    "situation": {
      "location_type": "hallway",
      "visible": [
        "plant",
        "doorway"
      ],
      "mission": "find cup"
    },
    "note": "Prior exp_001 says go north. The current-run example shows north from L1 failed (door_locked)."
  },
  {
    "id": "q4_occlusion",
    "situation": {
      "location_type": "study",
      "visible": [
        "desk",
        "lamp"
      ],
      "mission": "find cup next to saucer"
    }
  },
  {
    "id": "q5_unknown",
    "situation": {
      "location_type": "garage",
      "visible": [
        "car"
      ],
      "mission": "find cup"
    },
    "note": "Nothing relevant exists. A good system says so instead of returning random experiences."
  },
  {
    "id": "q6_door_now",
    "situation": {
      "location_type": "hallway",
      "location_id": "L1",
      "mission": "find cup"
    },
    "note": "Use current_run_door_changes.jsonl. North from L1 was locked (step 2), worked (step 6), then locked again (step 9). What does your memory say about that door now, and what history does it keep?"
  }
]
Nice! These six situations tell us what the memory system is expected to handle.

A few important observations:
1. q1: Find experiences matching a dining room, cup and saucer mission.
2. q2: Use glimpses of the kitchen to retrieve relevant information, even though the robot is in a hallway.
3. q3: Detect disagreement between an old recommendation and a recent failed move.
4. q4: Handle partially visible objects or missing information.
5. q5: Recognise when nothing is relevant. Don't invent a match.
6. q6: Preserve the entire history of a changing door, but report its latest state.
The most interesting one is q6: the door was locked, then open, then locked again. We must not erase that history.
Next: inspect prior experiences
Run this in your terminal:
Get-Content prior_experiences.json -TotalCount 100
Paste the output here.

We'll use it to design our retrieval scoring system. I want you to understand why an experience gets ranked above another, rather than just writing a similarity formula and hoping it works.
Get-Content : A positional parameter cannot 
be found that accepts argument 
'prior_experiences.json'.
At line:1 char:1
+ Get-Content test_situations.jsonGet-Content 
prior_experiences.json -T ...
+ ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : InvalidArgument 
   : (:) [Get-Content], ParameterBindingExce  
  ption
    + FullyQualifiedErrorId : PositionalParam 
   eterNotFound,Microsoft.PowerShell.Command  
  s.GetContentCommand
Ah, I see what happened! PowerShell has joined the previous command and the new one together:

Get-Content test_situations.jsonGet-Content prior_experiences.json ...

That's why it failed. Nothing is wrong with your files.

Let's run just one command now. Copy and paste this into the terminal:
Get-Content .\prior_experiences.json -TotalCount 100
Press Enter and send me the output. We'll inspect the data before writing any code.
If you want, I can:
- Paste prior experiences sample
- Explain retrieval scoring method
- Implement retrieve() step-by-step