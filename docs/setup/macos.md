# macOS Setup

## Recommended baseline

- a currently supported macOS release
- Terminal.app (iTerm2 is fine if the instructor prefers it)
- VS Code

## Steps

1. Open Terminal.
2. Confirm the shell works:

   ```bash
   pwd
   ls
   ```

3. Install the command line tools. On a fresh Mac this provides Git and usually Python 3:

   ```bash
   xcode-select --install
   ```

4. Verify what you have:

   ```bash
   git --version
   python3 --version
   ```

5. If Git or Python is missing or too old, install current versions with Homebrew:

   ```bash
   brew install git python
   ```

6. Set your Git identity if this is a fresh machine:

   ```bash
   git config --global user.name "Student Name"
   git config --global user.email "student@example.com"
   ```

7. Install VS Code from https://code.visualstudio.com/.
8. Open the `ai-bootcamp` folder in VS Code.
9. Open the integrated terminal in VS Code.
10. Install Ollama from https://ollama.com/download and open the app once.

## Validate

Run:

```bash
git --version
git config user.name
git config user.email
python3 --version
ollama --version
```

Then confirm the VS Code workflow:

- open the repo folder
- create a temporary text file
- save it
- delete it

Then pull and run a small model:

```bash
ollama pull qwen2.5-coder:0.5b
ollama run qwen2.5-coder:0.5b
```

Ask the model: `Explain what pwd does in one sentence.`

If the model responds, the smoke test passed. Type `/bye` to exit.

## Common issues

- The first model pull can take time and several gigabytes of disk.
- If `python3` opens an install prompt, finish the command line tools install first.
- Storage use grows quickly as models accumulate.
- Students should keep course files in one dedicated folder.
- If `git commit` fails, check `git config user.name` and `git config user.email` first.

## Safety note

Do not let students paste random shell commands from the internet. Ask what each command is supposed to do first.
