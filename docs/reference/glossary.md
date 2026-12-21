# Glossary

Plain-English definitions for the words this course uses. When a lesson introduces a term, this page should have the same meaning.

## The machine

- **Terminal** - the program where you type commands. On macOS it is Terminal.app; on Windows, Windows Terminal.
- **Shell** - the program inside the terminal that reads what you type and decides what to run. Common shells: `zsh`, `bash`, `PowerShell`.
- **Prompt** - the text the shell prints before it waits for you. It often shows your folder, your user, or your Git branch.
- **Command** - a program name plus options and arguments, typed as one line.
- **Process** - a running program. A command starts a process; `Ctrl+C` stops the one in front of you.
- **Environment variable** - a named value the shell gives to programs. `HOME` is where your user files live.
- **Path** - an address for a file or folder, such as `/Users/you/summer-ai-lab/notes.txt`.
- **Working directory** - the folder you are "standing in" right now. `pwd` prints it; `cd` changes it.
- **Absolute vs relative path** - an absolute path starts from the root (`/`); a relative path starts from your working directory.

## Files and folders

- **File** - a named container of data, such as `notes.txt`.
- **Folder (directory)** - a container for files and other folders.
- **Extension** - the suffix that hints at a file's type, such as `.py` or `.md`. It is a convention, not a guarantee.
- **Hidden file** - a file whose name starts with `.`, such as `.gitignore`. It is hidden from plain `ls` by default.

## Git

- **Repository (repo)** - a folder Git is tracking, including its history.
- **Commit** - a saved checkpoint: a snapshot plus a message explaining why it exists.
- **Diff** - the exact lines that changed between two versions of a file.
- **Staging area** - the set of changes you have marked with `git add` for the next commit.
- **Branch** - a movable name for a line of work. `main` is the default line here.
- **Merge** - combining the history of one branch into another.
- **Remote** - a copy of the repository somewhere else, such as GitHub.
- **Clone** - making a local copy of a remote repository.
- **Push / pull** - sending your commits to a remote, or bringing remote commits down.

## AI systems

- **Model** - the trained artifact that turns input text into output text. A file on disk, not a website.
- **Runtime** - the software that loads a model and serves requests. Ollama is a runtime.
- **Local inference** - running the model on your own machine. You own the compute, privacy, and delay.
- **Cloud inference** - running the model on someone else's machine over the network.
- **Prompt** - the input you give a model, including any files or instructions pasted into it.
- **Context window** - the maximum amount of text a model can consider at once. More context costs memory and time.
- **Token** - a chunk of text (roughly a word piece) that models read and produce. It is why model limits are counted in tokens, not words.
- **Hallucination** - confident-sounding output that is not grounded in evidence.
- **Agent** - a model plus tools, such as file reading, file editing, and command execution, running in a loop.
- **Tool call** - a structured request from the agent to run one tool with specific arguments.
- **Permission** - the rule that decides whether a tool call is allowed, denied, or must ask you first.
- **Harness** - the program around the model that supplies tools, permissions, context, and the conversation loop. Codex CLI and OpenCode are harnesses.
- **Diff review** - reading the exact proposed change before accepting it. This is the most important habit in the agent lessons.

## The four layers

The course keeps returning to this stack:

1. **Computer and shell** - where commands run.
2. **Model runtime** - where a local model is loaded and served.
3. **Coding harness** - where an agent gets tools and permissions.
4. **Project** - the files you are actually building.

If you can name which layer a problem lives in, you are already debugging better.
