"""Talk to a local Ollama model from Python using only the standard library.

Run:
    python3 ollama_chat.py "Explain what pwd does in one sentence."

Choose a model:
    OLLAMA_MODEL=gemma4:e2b python3 ollama_chat.py "Say hello."
"""

import json
import os
import sys
import urllib.error
import urllib.request

OLLAMA_URL = os.environ.get("OLLAMA_URL", "http://localhost:11434")
MODEL = os.environ.get("OLLAMA_MODEL", "qwen2.5-coder:0.5b")


def ask(prompt: str) -> str:
    """Send one prompt to the local Ollama server and return the text answer."""
    payload = {
        "model": MODEL,
        "messages": [{"role": "user", "content": prompt}],
        "stream": False,
    }
    request = urllib.request.Request(
        f"{OLLAMA_URL}/api/chat",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    try:
        with urllib.request.urlopen(request, timeout=120) as response:
            body = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as error:
        detail = error.read().decode("utf-8", errors="replace")
        print(f"Ollama returned HTTP {error.code}: {detail}")
        print(f"Is the model pulled? Try: ollama pull {MODEL}")
        sys.exit(1)
    except urllib.error.URLError as error:
        print(f"Could not reach Ollama at {OLLAMA_URL}: {error}")
        print("Is the Ollama app running? Try: ollama --version")
        sys.exit(1)

    return body["message"]["content"]


def main() -> None:
    prompt = " ".join(sys.argv[1:]) or "Explain what pwd does in one sentence."
    print(f"model:  {MODEL}")
    print(f"prompt: {prompt}")
    print()
    print(ask(prompt))


if __name__ == "__main__":
    main()
