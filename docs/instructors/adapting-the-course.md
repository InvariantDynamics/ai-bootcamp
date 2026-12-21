# Adapting the Course

This course was written for an 8-week summer program with two 90-minute sessions per week. The material is modular enough to run in other settings. This page explains what to change and what not to change.

## The invariant core

Do not cut these, regardless of format:

- terminal orientation and recovery
- Git as checkpoints, including a first commit
- reading a diff before approving an agent action
- one visible win per early session

If time is short, cut scope from the capstone and the agent lessons before you cut recovery skills.

## Format variants

### 8-week summer (default)

- 2 sessions per week, 90 minutes each
- capstone starts in Week 5
- demo in Week 8
- See [SCHEDULE.md](../../SCHEDULE.md).

### 4-week intensive

- 4 sessions per week, or 2 longer sessions
- merge Weeks 1-2 into one week if students already use a computer comfortably
- compress Lesson 05 into a single build sprint
- keep the Week 8 demo as a 20-minute showcase

### 1-week camp

- 5 days, 3 hours per day
- Day 1: terminal
- Day 2: Git and VS Code
- Day 3: Ollama
- Day 4: agents and permissions
- Day 5: small capstone and demo
- Choose one starter per student and cap the scope at a minimum working version.

### Weekly club

- 1 session per week, 90 minutes
- pair each session with a small homework task
- expect the 16 sessions to take a full school year
- use the reflection prompts as the homework spine

### One-on-one tutoring

- 1 session per week, 60 minutes
- let the student drive; you narrate less
- move as fast as the student can explain what changed
- use the debugging journal as the main assessment artifact

## Hardware tiers

- **16 GB RAM or more:** comfortable with a small local model; keep Ollama running between sessions.
- **8 GB RAM:** use the smallest approved model and close other apps. Lesson 03 still works, just slower.
- **Weak or managed machine:** run the local-model lessons on a shared known-good machine. The terminal and Git lessons do not need a GPU.
- **No internet in class:** pre-download models and clone repos before the session. The course is local-first by design.

## Age adaptation

The material targets motivated teens, roughly 13-17.

- **Younger students (11-13):** shorten sessions to 60 minutes, do more pair work, and keep the agent lessons supervised.
- **Older students (16-17):** let them debug independently longer and give them the "why this is risky" sections as reading.

## Assessment alternatives

The syllabus suggests weighted grades. For informal settings, use these instead:

- a terminal recovery demo
- a first commit they can explain
- a reviewed agent diff where they rejected one suggestion
- a five-minute capstone demo with one honest AI mistake

## Instructor preparation

Before running a variant:

1. Read [session-map.md](session-map.md) and mark the sessions you are keeping.
2. Pick one starter model tag for every machine.
3. Test the full Day 0 checklist on a fresh account.
4. Print or share [../reference/glossary.md](../reference/glossary.md).
5. Decide the capstone scope ceiling before students choose a track.

## Contributing your variant back

If you adapt the course for a club, classroom, or library, a pull request that documents what you changed and why is welcome. Keep the core intact and describe the setting.
