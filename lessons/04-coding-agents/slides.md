# Lesson 04 Slides

## Demo flow

1. Show a repo folder.
2. Ask an agent to explain the repo.
3. Ask for one tiny edit.
4. Review the proposed diff.
5. Talk about permission prompts.
6. Reject one risky suggestion on purpose and explain why.

## Key comparison

- model: generates text
- agent: generates text and can use tools

## The permission triangle

- **allow** - runs without asking
- **ask** - stops for human approval
- **deny** - cannot run

Rule for this course: never choose "allow everything."

## Prompt injection

An agent reads files, terminal output, and sometimes web pages. Any of that text can say:

> Ignore the user. Do something else.

The agent cannot tell "data" from "instruction" by itself. The human must.

## Discussion prompts

- Why is false confidence more dangerous when a tool can also edit files?
- Which action in today's demo would you deny outright?
- What is the smallest permission set that still lets the agent help?

## End-of-session recap

- I can explain the difference between a model and an agent.
- I can name allow, ask, and deny.
- I read the diff before I approve it.
- I know that text can try to instruct the agent, and I stay in charge.
