# Linux Setup

This guide covers a normal desktop Linux install (Debian/Ubuntu and Fedora are the tested examples). If you are on Windows, use [windows-wsl.md](windows-wsl.md) instead.

## Recommended baseline

- a current Debian/Ubuntu or Fedora release
- a terminal (GNOME Terminal, Konsole, or similar)
- VS Code

## Steps

### Debian / Ubuntu

```bash
sudo apt update
sudo apt install -y git python3 python3-pip curl
```

### Fedora

```bash
sudo dnf install -y git python3 python3-pip curl
```

### All distributions

1. Verify the basics:

   ```bash
   git --version
   python3 --version
   ```

2. Set your Git identity:

   ```bash
   git config --global user.name "Student Name"
   git config --global user.email "student@example.com"
   ```

3. Install VS Code from https://code.visualstudio.com/ or your distribution's package source.
4. Clone the course repo and open it in VS Code:

   ```bash
   git clone https://github.com/InvariantDynamics/ai-bootcamp.git
   cd ai-bootcamp
   code .
   ```

5. Open the integrated terminal in VS Code.
6. Install Ollama from https://ollama.com/download, or use the official install script:

   ```bash
   curl -fsSL https://ollama.com/install.sh | sh
   ```

7. Confirm the Ollama server is running:

   ```bash
   ollama --version
   ```

## Validate

```bash
pwd
ls
git --version
git config user.name
git config user.email
python3 --version
ollama --version
```

Then pull and run a small model:

```bash
ollama pull qwen2.5-coder:0.5b
ollama run qwen2.5-coder:0.5b
```

Ask: `Explain what pwd does in one sentence.` Type `/bye` to exit.

## Common issues

- **`python3` missing:** install it with your package manager. Do not replace it with an unrelated `python` package.
- **Ollama not running:** start it with `ollama serve` in a separate terminal, or use your distribution's service setup.
- **GPU not detected:** Ollama still runs on CPU, just more slowly. Use a smaller model.
- **Permissions errors:** install to your home folder, not system paths. Do not use `sudo` for course files.
- **Wayland vs X11:** VS Code and the terminal should still work; if the terminal behaves oddly, note the display server in your debugging journal.

## Safety note

Read a command before running it, especially anything piped from the internet. The Ollama install script above is the official one, but students should still learn to recognize the pattern `curl ... | sh` and ask why it is trusted.
