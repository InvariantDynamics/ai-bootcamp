# Local AI and Terminal Coding Lab

[![checks](https://github.com/InvariantDynamics/ai-bootcamp/actions/workflows/ci.yml/badge.svg)](https://github.com/InvariantDynamics/ai-bootcamp/actions/workflows/ci.yml)

This repository is a turn-key summer course for teaching a teenager how to use the terminal, Git, local models with Ollama, and coding agents such as Codex CLI and OpenCode without treating AI like magic.

The goal is not to let AI think for the student. The goal is to help the student understand the machine, the model runtime, the coding harness, and the project itself.

In the first two weeks, the student should feel something important: the computer is no longer a sealed box. It is something they can talk to, shape, save work in, and recover from mistakes inside.

## Start here

For the fastest adult overview of how to begin the summer, read [LAUNCH-PACKET.md](LAUNCH-PACKET.md).

### Student path

1. Read [docs/setup/README.md](docs/setup/README.md)
2. Complete the Day 0 checklist in that setup guide
3. Read [SYLLABUS.md](SYLLABUS.md)
4. Start with [lessons/01-terminal-basics/README.md](lessons/01-terminal-basics/README.md)

### Working alone

If you are teaching yourself without an instructor:

1. Follow the student path above.
2. Use [SCHEDULE.md](SCHEDULE.md) as your pacing guide.
3. Do every exercise before reading its solutions file.
4. Keep a debugging journal - one line per problem is enough.
5. Use [docs/reference/glossary.md](docs/reference/glossary.md) when a word is unclear.
6. When a lesson asks an instructor to demonstrate something, do it yourself and narrate what you expect before running it.
7. Stop at the end of each session with a commit, even a tiny one.

### Parent path

Read [docs/parents/README.md](docs/parents/README.md)

### Instructor path

1. Read [docs/instructors/README.md](docs/instructors/README.md)
2. Use [docs/instructors/session-map.md](docs/instructors/session-map.md)
3. Follow [SCHEDULE.md](SCHEDULE.md)

## First wins

By the end of Week 1, students should be able to:

- ask the computer where they are
- make new folders and files appear on purpose
- recover if they get lost in the terminal
- stop a running program without panic

By the end of Week 2, students should be able to:

- open and edit a file in VS Code
- see exactly what changed in a Git repo
- make a first commit
- explain why commits make experimentation safer

## Why this feels different

- students do not start with AI prompts
- students build real control first
- every early session ends with a visible win
- mistakes are treated as part of the lesson, not proof that someone is bad at this

## Course shape

- 8 weeks, 2 core sessions per week
- 16 sessions total
- 6 numbered lesson modules
- capstone work begins in Week 5
- demo and reflection finish the course in Week 8

The lesson folders are **multi-session teaching units**. They are not one-folder-per-class-period.

## What students will learn

By the end of the course, a student should be able to:

1. Navigate the terminal with confidence.
2. Explain files, folders, paths, processes, and environment variables in plain English.
3. Open and edit a project in VS Code.
4. Use Git for local version control, including a first successful commit.
5. Run a local model with Ollama.
6. Compare local AI and cloud AI tradeoffs.
7. Use Codex CLI or OpenCode with appropriate caution.
8. Build, test, document, and present a small local project.
9. Explain what the AI helped with and what the AI got wrong.

## Before class starts

Every student machine should be able to:

- open this repo locally
- open the repo in VS Code
- open the integrated terminal in the repo
- run `git --version`
- run `ollama --version`
- complete one test commit in a practice repo

If that does not work, use the fallback guidance in [docs/setup/README.md](docs/setup/README.md) before the first lesson.

## What a true beginner should feel

The first two weeks are designed to replace a few common beginner feelings:

- from “I might break something” to “I can check where I am and recover”
- from “Git sounds scary” to “Git gives me save points”
- from “I’m guessing” to “I can inspect what changed”

## Repository map

- [SYLLABUS.md](SYLLABUS.md) - learning goals, norms, and grading
- [SCHEDULE.md](SCHEDULE.md) - week-by-week pacing and session goals
- [LAUNCH-PACKET.md](LAUNCH-PACKET.md) - shortest path to starting the summer
- [docs/setup/](docs/setup/) - install, validation, and first-run guidance
- [lessons/](lessons/) - session-ready teaching modules
- [exercises/](exercises/) - labs and practice work
- [projects/](projects/) - capstone tracks and milestones
- [starter-projects/](starter-projects/) - starter code and starter folders
- [docs/reference/](docs/reference/) - quick reference sheets and glossary
- [docs/instructors/](docs/instructors/) - runbook, session map, and troubleshooting
- [CONTRIBUTING.md](CONTRIBUTING.md) - how to improve or adapt the course

## Use or adapt this course

This material is designed to be reused, not just read. You can:

- teach it as written over 8 weeks
- compress it into a 1-week camp or a 4-week intensive
- run it as a weekly club or one-on-one tutoring
- fork it and translate the lessons

See [docs/instructors/adapting-the-course.md](docs/instructors/adapting-the-course.md) for format variants, hardware tiers, and what to keep when time is short.

## License

- Curriculum content (lessons, slides, exercises, instructor docs) is licensed under [CC BY 4.0](LICENSE-CONTENT).
- Starter project code and scripts are licensed under the [MIT License](LICENSE).

You may reuse and adapt this course with attribution. See [CONTRIBUTING.md](CONTRIBUTING.md) if you want to send improvements back.

## Tooling stance

- **Ollama** is the default local model runtime.
- **Codex CLI** is an optional OpenAI agent path.
- **OpenCode** is an optional open-source agent path.
- **Windows students should strongly prefer WSL2** for terminal agent work.
- Students should not approve agent edits or commands they do not understand.
- Adults should manage any paid accounts, billing, or API credentials.

## Capstone path

Students choose a capstone track in Week 5.

- See [projects/README.md](projects/README.md) for track choices and milestones.
- See [starter-projects/README.md](starter-projects/README.md) for matching starters.

## Teaching philosophy

The course is built around four layers:

1. The computer and shell
2. The local model runtime
3. The coding harness
4. The code project itself

If the student can distinguish those layers, they leave with real computing intuition instead of just prompt habits.
