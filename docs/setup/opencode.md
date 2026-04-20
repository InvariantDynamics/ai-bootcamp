# OpenCode Setup

## What it is

OpenCode is an open-source terminal coding agent with configurable permissions and project-level guidance through files such as `AGENTS.md`.

## Why it belongs in this course

It makes permissions visible. That is educationally useful because students can see that an agent has tools, rules, and limits instead of magic powers.

## Install notes

- use the official install flow approved by the instructor
- Windows students should prefer WSL for the best classroom experience
- provider connection and authentication details depend on how the instructor chooses to run it
- adults should manage provider choices and any paid credentials

## First-run validation

After installation, verify:

```bash
opencode --help
```

Then launch OpenCode inside the course repo and start with an explanation task such as:

`Explain the purpose of this repo and summarize the lesson folders.`

If that works without asking the student to approve confusing actions immediately, the first-run check passed.

## Permission model to teach

Students should understand these ideas before using OpenCode freely:

- allow
- ask
- deny

The goal is to connect permissions to actual risk.

## Safer first use

1. launch OpenCode inside the course repo
2. read the repo instructions
3. use explanation tasks before edit tasks
4. ask before running shell commands
5. review diffs before accepting edits

## Student rule

Agents are assistants, not autopilots.
