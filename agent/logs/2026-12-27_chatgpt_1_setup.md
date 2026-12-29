


Curio_Recruitment_Tasks.pdf
PDF

Curio_Reading_List (1).pdf
PDF

Curio_Recruitment_Kit.zip
File
i hv to do the memory task and submit before 28 eod help
Okay, let's get this done. You have until 28 December 2026, 11:59 PM, so we have roughly a day and a half.
I've gone through the Curio recruitment task PDF and reading list. You're doing Track 01 – Memory.
The good news is that this track doesn't require an LLM or a trained model. It's primarily Python, data structures, retrieval, and maintaining beliefs from observations.
1. What exactly are we building?
Think of a robot exploring a simulated house. It needs to find a cup next to a saucer, photograph it, and return to its starting point without entering the kitchen.
Our job is to give it two kinds of memory:
Layer 1
Prior experience – long-term memory
What happened in previous houses? Which routes worked? Which doors were locked? What lessons can we learn from repeated experiences?
Layer 2
Current-run memory – short-term memory
What has happened in this house? Which rooms have we visited? Which actions failed? Did a door change from open to locked?
The interesting part: When old experience conflicts with something happening now, the robot must recognise the conflict instead of blindly trusting its old memory.
2. What you need to implement
According to pages 3–4 of the task PDF, there are four main components:
Retrieve earlier experiences: Find the three most relevant previous experiences for a given situation and rank them.
Remember this run: Store events, visited rooms, last-seen objects, failed actions and the successful route.
Handle changing doors: Track door states, preserve their observation history and detect conflicts.
Consolidate lessons: Combine repeated observations into persistent beliefs, while accounting for counterexamples.
We also need to produce eight demo outputs and explain our design.
3. Our deadline plan
I don't want us spending hours reading research papers when the actual deliverable is working code.
27 December – Build the memory system
Understand the starter code, implement all eight required demos, run them and fix errors.
28 December – Testing and evaluation
Create additional test scenarios, calculate metrics, perform an ablation test and document at least three failure cases.
28 December – Submission packaging
Complete README, write-up, AI_USE, DEVLOG, DECISIONS, agent logs and screen recording. Push everything to GitHub.
One important thing: the task explicitly requires evidence of how you used an AI coding agent. We should preserve our prompts, failed attempts, corrections and decisions rather than creating documentation retrospectively.
4. The technical approach I recommend
Let's keep the implementation simple but defensible.
Component
Our approach
Retrieval
Weighted similarity score
Event storage
Python lists and dictionaries
Beliefs
Provided Belief dataclass
Door tracking
Room + direction + chronological history
Conflict detection
Compare prior suggestions with current failures
Consolidation
Group repeated evidence and calculate confidence
For retrieval, for example, we'll compare:
Room type: does the experience involve a dining room?
Objects: does it contain a cup, table or saucer?
Mission: is it trying to find a cup next to a saucer?
We'll rank the experiences using a weighted score and reject weak matches. This is easy to explain and test.
The reading list itself recommends starting with simple word overlap before trying BM25 (page 4). We don't need to complicate things prematurely. 
Curio_Reading_List (1).pdf
5. Submission checklist
Here's everything we eventually need:
Progress tracker
0/11 complete
Implementation

Working memory.py

Eight successful demo outputs
Testing

Additional test scenarios and evaluation script

Metrics and ablation experiment

Three documented failure cases
Documentation

README.md

Two-page write-up

DEVLOG.md and DECISIONS.md
AI evidence

AI_USE.md and agent/SETUP.md

Raw agent logs and screen recording
Submission

GitHub repository and final push
6. Let's start working
I've inspected your recruitment kit. The actual starter file is round1/track1_memory/starter/memory.py. It contains the function definitions but leaves the important logic unfinished.
I want to work through this with you rather than just give you a finished black-box project. You should be able to explain every function if they question you in the next round.
First, tell me one thing:
Have you already extracted the ZIP and opened the project in VS Code, or do we need to set up Python and the project from scratch?
We'll start with memory.py and get the first demo working before moving to anything else.
help me set up , i hv vs code with python
Perfect. We'll set everything up from scratch. I'll guide you one step at a time. Don't worry about the coding yet.
I'm assuming you're on Windows.
Step 1. Extract the recruitment kit
Find Curio_Recruitment_Kit.zip in your Downloads folder.
Right-click it.
Select Extract All.
Extract it somewhere easy to find, preferably Desktop or Documents.
You should now have a folder called Curio_Recruitment_Kit.
How to unzip files in Windows (with built-in tools) - Digital Citizen
Step 2. Open the project in VS Code
Open VS Code.
Click File → Open Folder.
Select the extracted Curio_Recruitment_Kit folder.
Click Select Folder.
Your VS Code Explorer should show something like:
Curio_Recruitment_Kit
agent/
curio_env/
docs/
example_agents/
layouts/
round1/
requirements.txt
smoke_test.py
README.md
Important: Open the main folder, not just track1_memory.
Step 3. Check Python
Open the VS Code terminal:
Press Ctrl +  (the key below Esc).
Make sure the terminal is PowerShell.
Type:
python --version

You need Python 3.10 or newer.
If that doesn't work, try:
py --version

Step 4. Create a virtual environment
In the VS Code terminal, make sure you're inside Curio_Recruitment_Kit.
Run these commands one at a time:
Create environment:
python -m venv .venv

Activate it:
.venv\Scripts\Activate.ps1

If PowerShell blocks activation, tell me the exact error. Don't change system security settings blindly.
You should see (.venv) at the beginning of your terminal line.
Step 5. Install dependencies
Run:
python -m pip install -r requirements.txt

The kit currently requires Pillow, a Python image-processing library.
Wait for installation to finish.
Step 6. Run the smoke test
This checks whether the basic environment is working.
python smoke_test.py

The recruitment instructions specifically ask you to run this before starting your track.
Step 7. Run the Memory demos
Now enter the Memory folder:
cd round1/track1_memory

Run:
python starter/run_demos.py

Some errors saying NotImplementedError are expected at this stage. The starter code deliberately contains unfinished functions.
Let's do this interactively
I don't want you to execute all seven steps and then discover something went wrong.
Start with Steps 1–3.
Tell me where you are right now:
Have you extracted and opened the folder?

Yes, folder is open in VS Code

Extracted, but haven't opened it

Haven't extracted the ZIP yet
What happened when you checked Python?

Python version appeared

Only py --version works

Command not recognised / error

Haven't checked yet
We'll get your environment working first, then start building the actual memory system.
which file do i open exactly
Open the main extracted folder Curio_Recruitment_Kit, not an individual Python file yet.
In VS Code:
Click File → Open Folder.
Navigate to wherever you extracted the ZIP.
Select Curio_Recruitment_Kit.
Click Select Folder.
Once it's open, we'll work with these files:
Curio_Recruitment_Kit
 round1
 track1_memory
 starter
 memory.py We'll edit this
 run_demos.py
 requirements.txt
 smoke_test.py
For now, just open the main folder. Don't open memory.py yet.
Tell me when you've got the folder visible in VS Code.
ye
Great! Now let's check Python.
1. Open the VS Code terminal
Press `Ctrl + `` (the key below Esc).
2. Type this command:
python --version

3. Tell me what appears.
You should see something like:
Python 3.12.4
If it says Python isn't recognised, send me that message instead. We'll fix it.

1 annotation
`Ctrl + `` (the key below Es
the key below esc?? "~"?
Yes! Exactly — the ~ key (tilde).
On most Windows keyboards, it's at the top-left, directly below Esc and to the left of 1.
Press **Ctrl + ** together (the key without Shift, not ~`).
This should open the terminal panel at the bottom of VS Code.
Then type:
python --version

And tell me what it prints!
it says python not found but i am sure i had it
That's okay — it doesn't necessarily mean Python isn't installed. Windows might just not be able to find it through the python command.
Let's check one thing at a time.
In the VS Code terminal, type:
py --version

Press Enter and tell me exactly what it displays.
If that works, Python is installed and we can use py instead of python.
3.14.7
Perfect! Python 3.14.7 is installed. The issue is just that Windows recognises py but not python.
We'll use py for all our commands.
Next, in your VS Code terminal, run:
py -m venv .venv

This creates a virtual environment for the project.
Tell me when it finishes (or send me the error if one appears). We'll take it step by step.
it finished
Great! Now let's activate the virtual environment.
In the same VS Code terminal, run:
.venv\Scripts\Activate.ps1

If it works, you should see (.venv) appear at the beginning of your terminal line.
If you get an error, send me the exact message.
.venv\Scripts\Activate.ps1
You pasted the command, but haven't mentioned what happened when you pressed Enter.
Run it in the VS Code terminal and tell me:
Did (.venv) appear at the beginning of the terminal line?
Or did you get an error?
If there's an error, copy-paste it here.
it threw an error saying runing scripts is disabled on this system
No worries! That's a Windows PowerShell security restriction, not a Python problem.
Let's avoid changing your system's security settings. We'll activate the environment using Command Prompt instead.
Step 1: In VS Code, open the terminal dropdown (small arrow next to the + button).
Step 2: Select Command Prompt (cmd).
Step 3: Run:
.venv\Scripts\activate.bat
You should see (.venv) at the beginning of the terminal line.
Tell me if that appears!
If you want, I can:
Activate virtual env using Command Prompt
Explain PowerShell script restriction error
Next steps after virtual environment activation
