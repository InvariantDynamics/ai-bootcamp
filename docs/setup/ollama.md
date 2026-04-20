# Ollama Setup

## What Ollama is

Ollama is the course default for running local models. It helps students see that a model runtime is separate from the editor, shell, and project.

## Install and verify

1. Install Ollama from the official quickstart for your operating system.
2. Confirm the CLI is available:

```bash
ollama --version
```

3. Choose a starter model based on hardware:

| Machine tier | Suggested starter | Why |
|---|---|---|
| 8 GB RAM | `qwen2.5-coder:0.5b` | very small and practical for weaker laptops |
| 16 GB RAM or better | `gemma3:1b` or another instructor-approved small model | still lightweight, but room for better responses |

4. Pull the starter model:

```bash
ollama pull qwen2.5-coder:0.5b
```

5. Run it:

```bash
ollama run qwen2.5-coder:0.5b
```

6. Smoke test it with a simple prompt such as:

`Explain the difference between a file and a folder in one sentence.`

## Commands students will use

- `ollama pull <model>`
- `ollama run <model>`
- `ollama ls`
- `ollama ps`

## Caveats worth teaching

- model downloads can consume a lot of disk space
- smaller models are weaker but more practical for student hardware
- local use is different from cloud-hosted APIs
- context length and model size affect memory use
- the exact model tag matters; avoid vague names when working with mixed hardware

## Before class reminder

Check these before a session:

- enough free disk space for the model
- the model finished downloading
- `ollama ps` shows expected behavior after a run
- the student knows which model tag their machine should use

## Teaching stance

Use Ollama first because it makes the layers visible:

- the shell runs the command
- Ollama runs the model
- the model produces the output

That separation is part of the lesson.
