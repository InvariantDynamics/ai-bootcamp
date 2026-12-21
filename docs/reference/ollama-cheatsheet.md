# Ollama Cheat Sheet

- `ollama pull qwen2.5-coder:0.5b` - download a small starter model
- `ollama run qwen2.5-coder:0.5b` - chat with a model
- `ollama ls` - list installed models
- `ollama ps` - see running models
- `/bye` - leave a running chat

Remember: the model runtime is not the same thing as your editor or your project.

Use the exact model tag your instructor assigned for your hardware tier. Tags change; if one is missing, check https://ollama.com/library.

The local API listens on `http://localhost:11434` by default. A Python program can call it directly - see [calling-ollama-from-python.md](calling-ollama-from-python.md).
