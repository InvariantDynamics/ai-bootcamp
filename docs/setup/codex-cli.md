# Codex CLI Setup

## What it is

Codex CLI is a terminal coding agent that can inspect a repository, edit files, and run commands inside the workspace.

## When to install it

Do not start the course with Codex CLI. Install it only after the student can already:

- navigate directories
- run a small program
- explain what a repository is
- explain why command approval matters

## Install

On macOS or Linux (including WSL):

```bash
curl -fsSL https://chatgpt.com/codex/install.sh | sh
```

The official page (https://developers.openai.com/codex/cli/) also lists npm and Homebrew options. Windows students should use WSL2.

## Sign in

Run:

```bash
codex
```

The first run offers **Sign in with ChatGPT** or another available sign-in method. Adults should manage any paid account or API-key decisions.

## First-day posture

Treat Codex CLI as an advanced Week 4 tool, not a Week 1 requirement.

The student is ready for Codex CLI only if they can already:

- open the repo locally
- explain what `git status` shows
- explain what a diff is
- say why approval prompts matter

## Install and verify

After installation:

```bash
codex --help
```

Then launch it inside the course repo and begin with a read-only question such as:

`Explain what files are in this repository and what the course is trying to teach.`

If that works, the first-run check passed.

## Safer classroom posture

Use a restrictive workflow first:

- read-only or limited-write mode when possible
- approval required for shell actions
- inspect diffs before accepting changes

Recommended day-1 posture:

- explanation before editing
- one tiny change at a time
- commit before and after major AI-assisted changes

## Ollama tie-in

Codex can be launched through Ollama integrations (`ollama launch codex`) for local-model workflows, but that is an advanced option, not day-one setup.

## Student rule

If Codex proposes a command and you cannot explain what it does, do not approve it yet.
