# Setup Guide

Follow this order.

1. Read the hardware notes below.
2. Get the repo onto the machine.
3. Use the correct operating system guide.
4. Install Git, VS Code, and Python 3.
5. Install Ollama and verify it works.
6. Add Codex CLI or OpenCode only after the terminal basics are working.

## Day 0 readiness checklist

Before the first class, the student should be able to:

- find the `ai-bootcamp` folder on disk
- open the repo in VS Code
- open the integrated terminal in that repo
- run `pwd`
- run `git --version`
- run `git config user.name`
- run `git config user.email`
- run `python3 --version`
- run `ollama --version`
- run one successful Ollama prompt

Optional later:

- `codex --help`
- `opencode --help`

## Hardware notes

- **Best experience:** modern Mac or Windows laptop with 16 GB RAM or more
- **Usable with limits:** 8 GB RAM laptops with small models only
- **Hard mode:** managed or underpowered machines may need shared-machine support

## Get the repo onto the machine

Use one of these paths:

1. **Clone with Git** (preferred once the student has Git installed):

   ```bash
   git clone https://github.com/InvariantDynamics/ai-bootcamp.git
   ```

2. **Download and unzip** the repo from GitHub if Git is not ready yet.

After that:

1. open VS Code
2. choose **Open Folder**
3. open the `ai-bootcamp` folder
4. open the integrated terminal inside that folder

If the student cannot get this far, stop and fix this before trying Ollama or agent tools.

## Choose your setup path

- macOS: [macos.md](macos.md)
- Windows with WSL2: [windows-wsl.md](windows-wsl.md)
- Linux: [linux.md](linux.md)
- Ollama: [ollama.md](ollama.md)
- Codex CLI: [codex-cli.md](codex-cli.md)
- OpenCode: [opencode.md](opencode.md)

## Validation checklist

Before the first AI lesson, the student should be able to run:

- `pwd`
- `ls`
- `git --version`
- `git config user.name`
- `git config user.email`
- `python3 --version`
- `ollama --version`

The student should also be able to:

- open the repo in VS Code
- create and save a file
- make one test commit in a practice folder

## Instructor note

If setup is taking too long, stop and switch to a known-good shared machine. This course is about computing fluency, not heroic install debugging.

## When to stop debugging and use a fallback machine

Switch to a fallback plan if:

- the student cannot open the repo in VS Code after reasonable help
- Git still cannot make a first commit
- Ollama cannot run even a small approved model
- the machine is too slow to support class pacing
