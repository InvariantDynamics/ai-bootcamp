# Schedule

## Weekly pacing

### Week 1
- Session 1: what the terminal is
- Session 2: files, programs, processes, and environment variables

### Week 2
- Session 3: VS Code, file editing, and Git basics
- Session 4: intro debugging and recovery habits

### Week 3
- Session 5: what it means to run a model locally
- Session 6: comparing local models

### Week 4
- Session 7: Codex CLI basics
- Session 8: OpenCode basics and permissions

### Week 5
- Session 9: choose capstone and launch starter
- Session 10: testing, iteration, and feedback

### Week 6
- Session 11: connect code to a local model
- Session 12: limits of local AI

### Week 7
- Session 13: capstone sprint
- Session 14: debugging clinic

### Week 8
- Session 15: documentation and polish
- Session 16: demo day

## Week 1-2 unlock arc

- Session 1: I can talk to the computer and it answers clearly.
- Session 2: I can make things happen safely and recover orientation.
- Session 3: I can save my work in a real checkpoint.
- Session 4: Mistakes are survivable when I inspect and retry calmly.

## Session-to-material map

| Session | Focus | Unlock | Visible win | Artifact | Main teaching file | Practice / project file |
|---|---|---|---|---|---|---|
| 1 | terminal basics | the prompt is not scary; it answers exact questions | student creates a folder and sees the computer respond | `summer-ai-lab/` | [lessons/01-terminal-basics/README.md](lessons/01-terminal-basics/README.md) | [exercises/terminal-practice/README.md](exercises/terminal-practice/README.md) |
| 2 | processes and environment variables | recovery is part of power | student stops a running program and explains `HOME` | folder tree plus short explanation | [lessons/01-terminal-basics/slides.md](lessons/01-terminal-basics/slides.md) | [lessons/01-terminal-basics/exercises.md](lessons/01-terminal-basics/exercises.md) |
| 3 | VS Code and first edit | Git notices change and gives work a memory | student creates a repo and makes a first edit | first repo and saved file | [lessons/02-git-basics/README.md](lessons/02-git-basics/README.md) | [lessons/02-git-basics/exercises.md](lessons/02-git-basics/exercises.md) |
| 4 | debugging and Git recovery | commits make experimentation safer | student makes a first commit and inspects history | first commit and `git log` output | [lessons/02-git-basics/slides.md](lessons/02-git-basics/slides.md) | [exercises/git-practice-repo/README.md](exercises/git-practice-repo/README.md) |
| 5 | local AI basics | a model is software I can run myself | student pulls and runs a small model | first local prompt plus model tag | [lessons/03-local-ai-with-ollama/README.md](lessons/03-local-ai-with-ollama/README.md) | [lessons/03-local-ai-with-ollama/exercises.md](lessons/03-local-ai-with-ollama/exercises.md) |
| 6 | compare local model behavior | local models trade power for privacy and cost | student compares two prompts and names one limit | prompt comparison notes | [lessons/03-local-ai-with-ollama/slides.md](lessons/03-local-ai-with-ollama/slides.md) | [exercises/ollama-prompts/README.md](exercises/ollama-prompts/README.md) |
| 7 | agent mental model | an agent is a model with tools | student asks the agent to explain the repo before editing | agent explanation plus one reviewed diff | [lessons/04-coding-agents/README.md](lessons/04-coding-agents/README.md) | [lessons/04-coding-agents/exercises.md](lessons/04-coding-agents/exercises.md) |
| 8 | permissions and review | permissions are the safety layer | student approves or rejects one action with a reason | permission decision log | [lessons/04-coding-agents/slides.md](lessons/04-coding-agents/slides.md) | [exercises/agent-lab/README.md](exercises/agent-lab/README.md) |
| 9 | choose capstone and launch starter | scope is a choice I make on purpose | the starter runs on the student machine | chosen track plus running starter | [lessons/05-capstone-build/README.md](lessons/05-capstone-build/README.md) | [projects/README.md](projects/README.md) |
| 10 | testing and iteration | tests make small changes safe | three manual test cases written and run | test notes plus one fix | [lessons/05-capstone-build/slides.md](lessons/05-capstone-build/slides.md) | [lessons/05-capstone-build/exercises.md](lessons/05-capstone-build/exercises.md) |
| 11 | local model integration | my code can call a local model | project gains one model-backed feature | working feature plus commit | [lessons/05-capstone-build/README.md](lessons/05-capstone-build/README.md) | [projects/track-local-study-helper/README.md](projects/track-local-study-helper/README.md) |
| 12 | limits of local AI | knowing the limits is part of engineering | student documents one failure mode | limits section in the README | [lessons/05-capstone-build/slides.md](lessons/05-capstone-build/slides.md) | [exercises/ollama-prompts/README.md](exercises/ollama-prompts/README.md) |
| 13 | project sprint | small steps compound | one meaningful improvement is finished | commit plus updated README | [lessons/06-demo-and-reflection/README.md](lessons/06-demo-and-reflection/README.md) | chosen project folder |
| 14 | debugging clinic | debugging is a repeatable process | one bug reproduced, fixed, and explained | bug note in the debugging journal | [lessons/06-demo-and-reflection/slides.md](lessons/06-demo-and-reflection/slides.md) | [docs/instructors/troubleshooting.md](docs/instructors/troubleshooting.md) |
| 15 | documentation and polish | docs are part of the product | README works from a clean start | final README plus reflection draft | [lessons/06-demo-and-reflection/exercises.md](lessons/06-demo-and-reflection/exercises.md) | chosen project README |
| 16 | demo day | explaining is proof of understanding | student demos and answers questions | final demo plus reflection | [lessons/06-demo-and-reflection/solutions.md](lessons/06-demo-and-reflection/solutions.md) | final project demo |

## Project milestones

- **End of Week 5:** choose a track and launch the starter
- **End of Week 6:** minimum working version exists
- **End of Week 7:** one meaningful improvement and one bug fix are complete
- **End of Week 8:** README, reflection, and demo are complete

## Standard 90-minute lesson flow

- 10 minutes: recap and concept framing
- 15 minutes: instructor demo
- 40 minutes: guided lab
- 15 minutes: pair debugging
- 10 minutes: reflection and commit

## Homework expectations

- light practice between sessions
- repeat commands from class until they feel normal
- keep a short debugging journal
- commit at the end of each meaningful work period
- keep project scope small enough to finish locally
