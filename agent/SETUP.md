# Agent setup

## Tools
- Agent and model: ChatGPT (TODO: model) and Claude Opus 5.6, both used as chat assistants. TODO: add any agent used inside VS Code.
- Editor and extensions: VS Code. TODO: list your extensions.
- Python version: TODO: run `python3 --version`
- Computers: Windows for the first version, then a Mac from 28 December.

## Recreate the environment
From a fresh clone:

```bash
git clone https://github.com/aadiiiiix18/curio_r1_memory_kashvi.git
cd curio_r1_memory_kashvi
python3 -m pip install -r requirements.txt
python3 smoke_test.py
python3 -m pytest tests
```

## Agent instructions and config
I used no rules or config files. My instructions were the messages in the logs. TODO: check this is true, including any custom instructions in ChatGPT or Claude.

## Logs
Raw chats are in `agent/logs/`. Personal details are replaced with `[REDACTED]`.

## Screen recording
TODO: paste the video link
