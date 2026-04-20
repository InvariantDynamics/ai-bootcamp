# Teaching Notes

## Session rhythm

- recap what happened last time
- demo one thing slowly
- let students repeat it themselves
- stop often for reflection
- end with one sentence that names what power they unlocked today

## Common confusion points

- mixing up files and folders
- forgetting where the current directory is
- assuming the model is the same thing as the coding agent
- trusting the first AI answer too quickly
- not realizing that VS Code, the terminal, and Ollama are different tools
- not realizing that debugging starts with describing the problem clearly

## Productive prompts for discussion

- What layer of the stack are we touching right now?
- What changed on disk?
- What command actually ran?
- How would we verify this without trusting the model?
- What can you do now that you could not do 20 minutes ago?

## Good interventions

- ask the student to narrate the next step before typing it
- ask them to predict the result before running a command
- have them compare manual work to AI-assisted work

## Phrases that create calm wonder

- Let’s ask the computer a direct question.
- Good. Now we have evidence.
- You just changed the machine on purpose.
- You are not lost; you just need orientation.
- That error message is useful information.

## Confidence cues to watch for in Weeks 1-2

- the student predicts before typing
- the student uses `pwd` without prompting
- the student checks `git status` on their own
- the student can explain why a commit feels safer than memory

## Week 2 recovery beat

In Lesson 02, include one deliberate small mistake after the first commit.

The script is:

1. make the bad edit on purpose
2. run `git status`
3. say “Good, now we know what changed”
4. fix it calmly

This helps Git feel like a safety system instead of paperwork.

## Debugging script for instructors

When a student is stuck, ask these in order:

1. What did you expect to happen?
2. What actually happened?
3. What command or action caused that?
4. What evidence do we have right now?
5. What is the smallest next check we can run?

## Capstone coaching prompts

- What is the smallest version of this project that would still count as complete?
- What starter folder should you use?
- What feature are you postponing on purpose?
- What will you demo even if everything else goes wrong?
