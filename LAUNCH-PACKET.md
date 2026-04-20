# Summer Launch Packet

Use this document if you want the shortest possible path to starting the course well.

It is written for a parent, instructor, or family helper who wants to know:

- how to start the summer
- what the first two weeks should feel like
- how to tell whether the course is working
- what to do if things feel off

## The big idea

This course works best when the student feels real power early.

In the first two weeks, the student should discover three things:

1. the computer can answer exact questions
2. they can make changes on purpose
3. mistakes are recoverable when they can inspect what changed

The course is not trying to impress them with AI first. It is trying to help them feel control, safety, and curiosity.

## How to start the summer

### Step 1: Get the machine ready

Before Session 1, make sure the student can:

- open this repo locally
- open the repo in VS Code
- open the integrated terminal
- run `git --version`
- make one test commit in a practice repo
- run `ollama --version`

Use [docs/setup/README.md](docs/setup/README.md) for the full checklist.

### Step 2: Read the right overview docs

- overall course: [README.md](README.md)
- learning goals: [SYLLABUS.md](SYLLABUS.md)
- pacing: [SCHEDULE.md](SCHEDULE.md)
- parent context: [docs/parents/README.md](docs/parents/README.md)
- instructor runbook: [docs/instructors/README.md](docs/instructors/README.md)

### Step 3: Do not over-explain on day one

For true beginners, the first win matters more than the first definition.

Do not try to explain everything about shells, filesystems, Git internals, or AI systems before the student has felt one concrete success.

## What the first two weeks should feel like

### Week 1

The student should feel:

- “I can ask the computer where I am.”
- “I can make folders and files appear.”
- “If I get lost, I can recover.”

Visible artifacts:

- `summer-ai-lab/`
- named files like `ideas.txt`, `todo.txt`, and `wins.txt`
- a short explanation of `pwd` or `HOME`

### Week 2

The student should feel:

- “Git notices change.”
- “A commit is a checkpoint.”
- “I can make a mistake without everything collapsing.”

Visible artifacts:

- `first-checkpoint-repo/`
- `notes.txt`
- first commit
- one `git log --oneline` entry they can explain

## How to know the course is working

These are the strongest early signals:

- the student starts predicting what a command will do before running it
- the student uses `pwd` or `git status` without being told
- the student sounds less afraid of mistakes
- the student wants to show someone what they made
- the student can explain what changed in plain English

## Signs the course is drifting off track

Watch for these:

- the adult is talking much more than the student is doing
- the student is memorizing commands without understanding what changed
- errors create shame instead of investigation
- AI tools are appearing before the student has basic terminal and Git confidence
- sessions feel like setup battles instead of discovery

## What to do if it is not working yet

1. slow down
2. reduce the number of commands in one session
3. return to one visible win
4. name the recovery move clearly
5. end with something the student can show another person

Good reset questions:

- Where are we right now?
- What changed?
- What do we know for sure?
- What is the smallest next check?

## Best way to teach the first two weeks

Use this rhythm:

1. ask a concrete question
2. get a prediction
3. run one command
4. inspect the result
5. name the new power

That pattern matters more than sounding impressive.

## If you want the most useful instructor files

Start here:

- [docs/instructors/session-map.md](docs/instructors/session-map.md)
- [docs/instructors/session-scripts.md](docs/instructors/session-scripts.md)
- [docs/instructors/teaching-notes.md](docs/instructors/teaching-notes.md)
- [docs/instructors/troubleshooting.md](docs/instructors/troubleshooting.md)

## Bottom line

If the student leaves the first two weeks feeling more curious, less intimidated, and more willing to try things because they know how to recover, the course is working.
