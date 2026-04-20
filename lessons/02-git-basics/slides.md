# Lesson 02 Slides

## Demo flow

1. Open the repo in VS Code.
2. Create a new folder called `first-checkpoint-repo`.
3. Run `git init`.
4. Check `git config user.name` and `git config user.email`.
5. Add a text file and edit it in VS Code.
6. Run `git status` and say: “Git is noticing the change.”
7. Stage one file explicitly with `git add notes.txt`.
8. Commit with a message.
9. Run `git log --oneline` and say: “Now we have a checkpoint.”
10. Make one intentional bad edit in `notes.txt`.
11. Run `git status` again and say: “Good. Nothing is ruined. Git is telling us the truth.”
12. Fix the bad edit and inspect the clean result.

## Discussion prompt

Why is a commit useful before asking an agent to make changes?

## End-of-session recap

- I can edit a file and inspect the result.
- I can save a checkpoint.
- I do not have to rely on memory when I experiment.
- A mistake is easier to face when I can see what changed.

## Debugging loop

1. describe the problem
2. read the exact message or output
3. make one small check
4. retry
