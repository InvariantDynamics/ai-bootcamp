# Lesson 02 Solutions

Example flow:

```bash
mkdir first-checkpoint-repo
cd first-checkpoint-repo
git init
git config user.name
git config user.email
touch notes.txt
git add notes.txt
git commit -m "Create first checkpoint"
git log --oneline
```

After editing `notes.txt`, `git status` should report a modified file.

Instructor note:

- If `git commit` fails, check Git identity first.
- Do not fix student problems silently. Ask them to read the exact message out loud.
- Remind students that Git is giving information, not grading them.
- The deliberate bad edit is part of the lesson. The emotional point is: “I made a mistake and nothing collapsed.”

Common confusion and recovery:

- if `git init` was run in the wrong folder, use `pwd` and start over in the correct place
- if nothing is staged, run `git status` and read it carefully
- if the commit fails, check Git identity before trying random fixes
- if the student feels embarrassed by the bad edit, point back to the checkpoint and show that inspection is a power, not a punishment
