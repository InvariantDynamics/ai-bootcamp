# Troubleshooting Guide

Use this format in class:

1. symptom
2. likely cause
3. first check
4. next action

## If Ollama does not run

- verify installation first
- confirm the CLI is on the path
- try a smaller model
- check available disk space

## If Windows students get stuck

- confirm whether they are working in Windows or WSL
- keep the repo and the shell in the same environment
- avoid switching back and forth mid-lesson

## If an agent behaves badly

- reduce permissions
- switch to explanation-only mode
- inspect the diff before accepting changes
- return to manual commands if needed

## If Git commit fails

- likely cause: missing Git identity
- first check: `git config user.name` and `git config user.email`
- next action: configure them and retry the commit

## If a student says “it doesn’t work”

- ask what command they ran
- ask what they expected
- ask what the exact output was
- do not start guessing until you have that evidence

## If a student is lost in directories

- likely cause: they changed location without noticing
- first calm question: “What does `pwd` say right now?”
- first check: run `pwd`, then `ls`
- next action: move one step at a time with `cd ..` or `cd <folder>`

## If `cd` fails

- likely cause: wrong folder name or wrong location
- first calm question: “What folders can you actually see here?”
- first check: run `ls`
- next action: correct the name or move to the right location first

## If class loses momentum

Stop solving installs publicly for too long. Move the blocked student to a fallback machine and keep the rest of the group learning.
