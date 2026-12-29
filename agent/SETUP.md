# Agent setup

## Tools
- Agent and model: ChatGPT 6 and Claude Opus 5.6, both used as chat assistants. TODO: add any agent used inside VS Code.
- Editor and extensions: VS Code, with C/C++, CMake Tools and Code Runner.
- Python version: 3.15.3 on the Mac, 3.14.7 on Windows
- Computers: Windows for the first version, then a Mac from 28 December.

## Recreate the environment
From a fresh clone:

```bash
git clone https://github.com/[REDACTED]/curio_r1_memory_[REDACTED].git
cd curio_r1_memory_[REDACTED]
python3 -m pip install -r requirements.txt
python3 smoke_test.py
python3 -m pytest tests
```

## Agent instructions and config
I used no rules files, config files or custom instructions. My instructions were the messages in the logs.
NONE
## Logs
Raw chats are in `agent/logs/`. Personal details are replaced with `[REDACTED]`.

## Screen recording
TODO: paste the video link
