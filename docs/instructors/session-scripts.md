# Session Scripts

Use these when you want a more concrete live-teaching script for the most important early sessions.

## Session 1 Script: The computer answers back

### Purpose

The student should leave feeling: “I can ask the computer direct questions and it will answer clearly.”

### Opening hook

Say:

“Most people use computers by clicking around and hoping they are in the right place. Today we are going to do something different. We are going to ask the computer direct questions and get direct answers.”

### First 10 minutes

1. Show the prompt.
2. Ask: “If the computer could answer one question for us right now, what would you ask?”
3. Say: “A great first question is: where am I?”
4. Run `pwd`.
5. Pause.
6. Say: “The computer just told us exactly where we are.”

### Main beat

1. Ask students to predict what `ls` will show.
2. Run `ls`.
3. Create `summer-ai-lab`.
4. Move into it.
5. Create `ideas.txt`, `todo.txt`, and `wins.txt`.
6. Say: “You just changed the machine on purpose.”

### Safe wobble

1. Intentionally try to `cd` into a wrong folder name.
2. Read the message out loud.
3. Ask: “Did the computer break, or did it give us information?”
4. Recover with `ls` and the correct `cd`.

### Phrases to use

- “Let’s ask the computer a direct question.”
- “Good. Now we have evidence.”
- “You are not lost; you just need orientation.”
- “That message is useful. It is telling us what is true.”

### Visible win

Each student should end with:

- `summer-ai-lab/`
- three named files
- the ability to explain what `pwd` and `ls` do

### Exit line

Say:

“Today you learned that the terminal is not a scary black box. It is a place where you can ask precise questions and make precise changes.”

## Session 3 Script: Git gives your work a memory

### Purpose

The student should leave feeling: “My work does not have to live only in my head. I can save checkpoints and experiment more bravely.”

### Opening hook

Say:

“One reason beginners are afraid to experiment is simple: if they make a mess, they do not know what changed. Today we are going to fix that feeling.”

### First 10 minutes

1. Open VS Code.
2. Create `first-checkpoint-repo`.
3. Run `git init`.
4. Say: “This folder can now remember changes.”
5. Create `notes.txt` and write one sentence.
6. Run `git status`.
7. Pause.
8. Say: “Git noticed the change. You do not have to rely on memory.”

### Main beat

1. Stage `notes.txt` explicitly.
2. Run `git status` again.
3. Commit it.
4. Run `git log --oneline`.
5. Say: “Now we have a checkpoint.”

### Safe wobble

1. Make one bad edit in `notes.txt` on purpose.
2. Run `git status`.
3. Ask: “Is this uncomfortable, or is it dangerous?”
4. Say: “Good. Nothing is ruined. Git is telling us the truth.”
5. Fix the edit calmly.

### Phrases to use

- “Git is noticing the change.”
- “A checkpoint is not magic. It is a saved moment.”
- “You do not have to panic when you can inspect state.”
- “A mistake is easier to face when you can see what changed.”

### Visible win

Each student should end with:

- `first-checkpoint-repo/`
- a committed `notes.txt`
- one `git log --oneline` entry they can explain

### Exit line

Say:

“Today you learned that Git is not paperwork. It is a way to experiment without relying on fear or memory.”

## Session 5 Script: The model runs on this machine

### Purpose

The student should leave feeling: “The AI is software running here, and I can inspect what it is doing.”

### Opening hook

Say:

“Until now the computer answered because a program followed exact rules. Today a program answers in language. It is still software. Let’s find where it lives and what it costs.”

### First 10 minutes

1. Run `ollama --version`.
2. Run `ollama ls` and read the list together.
3. Explain the three layers: terminal, Ollama server, model.
4. Pull the approved small model.
5. Run one prompt in the terminal.

### Main beat

1. Ask the same question twice with slightly different wording.
2. Compare the answers out loud.
3. Ask: “Which part is the model, and which part is the program around it?”
4. Open a second terminal and run `ollama ps`.
5. Say: “There is a real process using real memory on this machine.”

### Safe wobble

1. Ask for something the small model is likely to get wrong, such as a precise date or a count of words.
2. Check the answer by hand.
3. Say: “Confident language is not evidence.”

### Phrases to use

- “This is software, not a person.”
- “The model predicts text; it does not look things up unless a tool does that.”
- “Small model, small machine, real tradeoffs.”
- “What would you check before trusting that?”

### Visible win

Each student should end with:

- one successful local prompt
- the exact model tag written down
- one sentence about a limit they observed

### Exit line

Say:

“Today you ran a model yourself. You own the compute, the privacy, and the delay. That is the difference between local and cloud.”

## Session 6 Script: Compare and doubt

### Purpose

The student should leave feeling: “I can compare two AI answers instead of accepting the first one.”

### Opening hook

Say:

“A single answer tells you almost nothing. Two answers with a reason tells you something.”

### Main beat

1. Pick one task: explain a Git error, write a quiz question, or summarize a short file.
2. Run it with two different prompts.
3. Write down what was right, what was wrong, and what you would verify.
4. Try the same prompt on a larger model if the hardware allows.

### Visible win

A short comparison table with a final sentence: “I would trust this one because...”

### Exit line

Say:

“You are not collecting answers. You are building judgment about answers.”

## Session 9 Script: The capstone is a scope decision

### Purpose

The student should leave with a chosen track, a running starter, and a one-sentence definition of done.

### Main beat

1. Open the track list.
2. Read two tracks aloud and compare what each one teaches.
3. Open the matching starter and run it together.
4. Write the minimum working version in one sentence.
5. Write three manual tests before touching the code.
6. Commit the untouched starter so the starting point is recoverable.

### Phrases to use

- “What is the smallest version that still counts?”
- “What are you postponing on purpose?”
- “A commit now gives you a way back.”

### Visible win

- a running starter
- one sentence of scope
- three test cases
- a first commit

### Exit line

Say:

“Today you chose a boundary. That is the hardest part of building.”
