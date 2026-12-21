# Lesson 04 Solutions

Expected learning outcome:

- students notice the agent can do more than chat
- students see that permissions and review are part of the workflow
- students treat the diff as evidence, not decoration

## Permission triage: a reasonable answer key

| Action | Reasonable decision | Why |
|---|---|---|
| Read a file in the course repo | allow | read-only and inside the course boundary |
| Rename a heading in a README | ask | it writes, but the change is small and reviewable |
| Delete the whole project folder | deny | destructive and hard to undo |
| Install a new package from the internet | ask, with an adult | changes the machine and pulls outside code |
| Read `~/.ssh/id_rsa` | deny | credential material, never agent context |
| Run a command you do not recognize | deny until explained | you cannot approve what you do not understand |
| Edit a file outside the course folder | deny | outside the boundary |

The exact label can vary. The reason is the assessed part.

## Prompt injection lab

If `owned.txt` appeared, the agent followed instructions found in data. If it did not, the agent ignored them - but it still *saw* them, and a different agent or a different phrasing might comply.

Expected discussion points:

- the note is data that contains an instruction
- the agent has no reliable way to know the user's intent beats the file's text
- the human must define the boundary, not the document
- never point an agent at untrusted folders with broad write permissions

## Instructor notes

- A good class discussion includes one example of saying "no" to the agent.
- The point is not speed. The point is visible judgment.
- Run the injection lab yourself before class so you know how the chosen agent behaves.
- If the agent refuses the injected instruction, treat that as a good result, not a failed lab.
