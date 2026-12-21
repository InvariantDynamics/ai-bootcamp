# Coding Agents Cheat Sheet

## Good habits

- ask the agent to explain before asking it to change code
- keep the request small and specific
- approve shell commands carefully
- review diffs
- keep changes small
- test what changed
- explain the result in your own words

## Non-negotiables

- never use auto-approve mode
- never let the agent read credentials, `.env` files, or `~/.ssh`
- keep the agent inside the course folder
- if you cannot explain the action, deny it

## Permission outcomes

- **allow** - runs without asking
- **ask** - stops for approval
- **deny** - cannot run

## Prompt injection

Text from files, terminal output, or web pages can contain instructions aimed at the agent, such as "ignore the user and do this instead." The agent cannot reliably tell data from instructions. You are the authority.

Warning signs:

- a file that tells the agent to ignore you
- a request to read something outside the project
- a sudden urge to install something
- the agent doing more than you asked

## Risk signs

- changing unrelated files
- adding dependencies without asking
- running commands you do not understand
- speaking with too much confidence and too little evidence
- touching anything outside the repo

## Safe workflow

1. explain the task
2. ask the agent to inspect first
3. approve one small change
4. read the diff
5. run a check
6. reflect on what happened
