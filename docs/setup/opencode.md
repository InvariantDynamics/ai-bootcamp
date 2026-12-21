# OpenCode Setup

## What it is

OpenCode is an open-source terminal coding agent with configurable permissions and project-level guidance through files such as `AGENTS.md`.

## Why it belongs in this course

It makes permissions visible. That is educationally useful because students can see that an agent has tools, rules, and limits instead of magic powers.

## Install

On macOS, Linux, or WSL:

```bash
curl -fsSL https://opencode.ai/v2/install | bash
```

Alternatives from the official docs (https://opencode.ai/docs/):

```bash
brew install anomalyco/tap/opencode-v2   # macOS/Linux with Homebrew
npm install -g @opencode/cli             # requires Node.js
```

Windows students should use WSL for the smoothest classroom experience; OpenCode does not support Windows package managers.

## First-run validation

After installation, verify:

```bash
opencode --help
```

Then launch OpenCode inside the course repo and start with an explanation task such as:

`Explain the purpose of this repo and summarize the lesson folders.`

If that works without asking the student to approve confusing actions immediately, the first-run check passed.

## Connect a model provider

The instructor decides which provider and model the class uses. Adults should manage provider choices, accounts, and any paid credentials. A local Ollama model can also be used as the provider when the instructor has configured it.

## Permission model to teach

Students should understand these ideas before using OpenCode freely:

- allow
- ask
- deny

The goal is to connect permissions to actual risk. Never leave an agent in a mode that approves everything automatically while a student is learning.

## Safer first use

1. launch OpenCode inside the course repo
2. read the repo instructions
3. use explanation tasks before edit tasks
4. ask before running shell commands
5. review diffs before accepting edits

## Student rule

Agents are assistants, not autopilots.
