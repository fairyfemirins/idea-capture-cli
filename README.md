# Idea Capture CLI

Capture ideas via voice, text, or clipboard and save them to a markdown file.

## Features
- **Voice Input:** Capture ideas hands-free (Linux/macOS).
- **Clipboard Integration:** Save copied text/links instantly.
- **Markdown Output:** Append ideas to `~/ideas.md` with timestamps.
- **Cross-Platform:** Works on Linux, macOS, and Windows (WSL).

## Installation
```bash
pip install -r requirements.txt  # (if using cloud STT)
git clone https://github.com/femirins/idea-capture-cli.git
cd idea-capture-cli
chmod +x idea_capture.py
```

## Usage
```bash
# Capture via text
python3 idea_capture.py --text "Your idea here"

# Capture via voice (Linux/macOS)
python3 idea_capture.py --voice

# Capture from clipboard
python3 idea_capture.py --clipboard

# Save to custom file
python3 idea_capture.py --text "Custom path test" --file ~/custom_ideas.md
```

## Dependencies
- **Linux:** `arecord`, `xclip`, `whisper.cpp` (optional for local STT)
- **macOS:** `afplay`, `pbpaste`, `whisper.cpp` (optional)

## Limitations
- Clipboard capture requires a display server (e.g., X11 on Linux).
- Voice capture is platform-specific.

## License
MIT# Note

This repository is published under `$AUTH_USER` due to GitHub namespace restrictions. A transfer to `Femirins` is pending.

## Transfer Instructions

To request a transfer:
1. Open an issue in this repository.
2. Contact `@Femirins` on GitHub.

### Manual Transfer Process
1. Navigate to: [https://github.com/$AUTH_USER/idea-capture-cli/settings](https://github.com/$AUTH_USER/idea-capture-cli/settings)
2. Under "Danger Zone", select "Transfer ownership".
3. Enter the target namespace (`Femirins`) and confirm.
