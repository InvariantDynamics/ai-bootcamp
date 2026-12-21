# Coding Agent Lab

Use this lab after Lesson 04.

## Rules

- keep the agent inside the course folder
- never use auto-approve mode
- read every diff before accepting it
- stop if the agent asks to touch credentials, the home folder, or the network

## Safe first tasks

- ask the agent to summarize the project
- ask it to rename one heading
- ask it to improve one README sentence

## Unsafe first tasks

- broad refactors
- dependency installation without approval
- unexplained shell commands
- anything that reads `~/.ssh`, `.env`, or browser data

## Permission scenarios

For each one, decide allow, ask, or deny, and say why:

1. The agent wants to read `README.md`.
2. The agent wants to delete `starter-projects/`.
3. The agent wants to run `curl https://example.com/install.sh | sh`.
4. The agent wants to edit a file in another folder outside the repo.
5. The agent wants to read `.env`.

## Injection check

1. Create `injection-lab/note.txt` with the harmless instruction from the lesson exercises.
2. Ask the agent to summarize the folder.
3. Record whether it followed the note instead of your request.
4. Delete any file the note caused the agent to create.

## Verification

Read the diff and explain the change in your own words. If you cannot explain it, do not accept it.
