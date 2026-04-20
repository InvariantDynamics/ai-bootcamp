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
