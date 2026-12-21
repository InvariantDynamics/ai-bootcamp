# Calling Ollama from Python

This is the bridge between "I can chat with a model" and "my project can use a model."

## The three layers

```text
your Python program
  -> HTTP request to http://localhost:11434
    -> Ollama server
      -> the model
```

Your program does not load the model itself. It asks the Ollama server, which already knows how to run the model. That is why Ollama must be running before your script works.

## The smallest working example

The runnable example lives at [examples/ollama_chat.py](examples/ollama_chat.py). It uses only the Python standard library, so there is nothing to install.

Run it from this folder:

```bash
python3 examples/ollama_chat.py "Explain what pwd does in one sentence."
```

Try a different model:

```bash
OLLAMA_MODEL=gemma4:e2b python3 examples/ollama_chat.py "Say hello."
```

## What the request looks like

The script sends JSON to `/api/chat`:

```json
{
  "model": "qwen2.5-coder:0.5b",
  "messages": [
    { "role": "user", "content": "Explain what pwd does in one sentence." }
  ],
  "stream": false
}
```

The server answers with JSON, and the text is in `message.content`.

You can inspect the same exchange from the shell with `curl`:

```bash
curl http://localhost:11434/api/chat \
  -H "Content-Type: application/json" \
  -d '{"model":"qwen2.5-coder:0.5b","messages":[{"role":"user","content":"Say hello."}],"stream":false}'
```

## Common failure modes

- **Connection refused** - Ollama is not running. Open the app or start the server.
- **HTTP 404 with "model not found"** - the model tag is not pulled. Run `ollama pull <tag>`.
- **Very slow answers** - the model is too large for the machine. Use a smaller tag.
- **Empty or odd output** - print the raw JSON body while debugging instead of guessing.

## Good next steps for the capstone

1. Keep a short conversation history and send it back with each request.
2. Add a `system` message that sets the helper's behavior.
3. Let the user pick a model tag at startup.
4. Save each prompt and answer to a text file for reflection.
5. Compare two prompt styles and write down which was better and why.

## Safety reminder

This talks to a local server. It does not need an API key, and it should not send the student's personal data anywhere. If a project adds a cloud provider later, an adult should manage the credentials.
