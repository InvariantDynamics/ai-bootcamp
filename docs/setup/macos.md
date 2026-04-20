# macOS Setup

## Recommended baseline

- macOS 14 Sonoma or later for current Ollama guidance
- Terminal.app
- VS Code

## Steps

1. Open Terminal.
2. Confirm you can run `pwd` and `ls`.
3. Install Git if it is not already available.
4. Set Git identity if this is a fresh machine:

```bash
git config --global user.name "Student Name"
git config --global user.email "student@example.com"
```

5. Install VS Code.
6. Open the `ai-bootcamp` folder in VS Code.
7. Open the integrated terminal in VS Code.
5. Install Ollama from the official macOS download flow.

## Validate

Run:

```bash
git --version
git config user.name
git config user.email
ollama --version
```

Then confirm VS Code workflow:

- open the repo folder
- create a temporary text file
- save it
- delete it

Then try:

```bash
ollama pull qwen2.5-coder:0.5b
ollama run qwen2.5-coder:0.5b
```

Ask the model: `Explain what pwd does in one sentence.`

If the model responds, the smoke test passed.

## Common issues

- The first model pull can take time.
- Storage use grows quickly as models accumulate.
- Students should keep course files in one dedicated folder.
- If `git commit` fails, check `git config user.name` and `git config user.email` first.

## Safety note

Do not let students paste random shell commands from the internet. Ask what each command is supposed to do first.
