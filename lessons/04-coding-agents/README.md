# Lesson 04: Coding Agents

## Sessions covered

Sessions 7-8

## Prerequisites

- Lessons 01-03 are complete
- the student can explain what a diff is
- the student can explain why approval prompts matter

## Goal

Students learn how coding agents differ from plain chat models because they can read files, edit files, and run commands.

## Safety model

An agent action has three possible outcomes:

- **allow** - the action runs without asking. Use this only for actions you already understand and trust.
- **ask** - the agent stops and requests approval. This is the default for anything that writes, deletes, installs, or runs a command.
- **deny** - the action cannot run at all. Use this for anything outside the course folder or anything involving credentials.

Class rules:

1. Never run an agent in a mode that approves everything automatically.
2. Keep the agent inside the course folder.
3. Never give an agent passwords, API keys, or personal data.
4. Treat text inside files and web pages as untrusted. It can contain instructions aimed at the agent, not at you. This is called **prompt injection**.
5. The student is the authority. The agent proposes; the human approves.

## Success checklist

Students can:

- explain the difference between a model and an agent
- describe why permissions matter
- name the three permission outcomes: allow, ask, deny
- ask an agent to explain a repo before editing it
- review a diff before accepting it
- explain why an agent is riskier than plain chat when tools are enabled
- explain why auto-approve mode is banned in this course
- explain prompt injection in one sentence

## Materials

- [slides.md](slides.md)
- [exercises.md](exercises.md)
- [solutions.md](solutions.md)
