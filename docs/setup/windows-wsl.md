# Windows and WSL2 Setup

## Why WSL2 is recommended

For agent-heavy terminal workflows, Windows students will usually have a smoother experience using WSL2 than mixing tools directly across Windows paths and shells.

## Steps

1. Install Windows Terminal.
2. Enable and install WSL2.
3. Choose a Linux distribution such as Ubuntu.
4. Open the Linux shell inside Windows Terminal.
5. Keep course work inside the Linux home directory unless there is a specific reason not to.
6. Install Git and Python inside WSL:

```bash
sudo apt update
sudo apt install -y git python3 python3-pip curl
```

7. Set Git identity inside WSL:

```bash
git config --global user.name "Student Name"
git config --global user.email "student@example.com"
```

8. Open the repo from WSL in VS Code (`code .` inside the repo folder).

## Install sequence inside WSL

1. Git
2. Python 3
3. VS Code with WSL support
4. Ollama for Windows from https://ollama.com/download (the WSL shell can usually reach it on localhost), or install Ollama inside WSL with the official script if the instructor prefers that
5. Optional agent tools after terminal basics are stable

## Validate

Inside the environment you plan to teach from, confirm:

```bash
pwd
git --version
git config user.name
git config user.email
python3 --version
ollama --version
```

Then confirm:

- the repo lives under the Linux home directory
- VS Code says it is connected to WSL
- the integrated terminal opens in the same environment
- the student can create and save a file in the repo

## Common issues

- confusing Windows paths with Linux paths
- storing repos in one environment but running tools from another
- permissions and file ownership surprises when switching between shells
- forgetting that Git identity must be configured inside WSL, not just in Windows

## Teaching rule

Pick one main shell environment and stay there during class.
