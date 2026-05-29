#!/usr/bin/env python3
"""
idea-capture-cli: Capture ideas via voice, text, or clipboard and save to markdown.

Usage:
  idea-capture.py --voice      # Capture via voice input
  idea-capture.py --text TEXT  # Capture via text input
  idea-capture.py --clipboard  # Capture from clipboard
  idea-capture.py --file PATH  # Save to custom file (default: ~/ideas.md)
"""

import argparse
import os
import subprocess
import sys
from datetime import datetime

DEFAULT_FILE = os.path.expanduser("~/ideas.md")


def capture_voice():
    """Capture voice input and convert to text using local STT."""
    try:
        # Use arecord (Linux) or afplay (macOS) for audio capture
        if sys.platform == "linux":
            subprocess.run(["arecord", "-d", "5", "-f", "cd", "-r", "16000", "/tmp/idea.wav"], check=True)
        elif sys.platform == "darwin":
            subprocess.run(["afplay", "-d", "5", "/tmp/idea.aiff"], check=True)
        else:
            return "Voice capture not supported on this platform."
        
        # Use whisper.cpp or similar for local STT (fallback to cloud if unavailable)
        try:
            result = subprocess.run(
                ["whisper", "/tmp/idea.wav", "--output-txt", "--model", "tiny"],
                capture_output=True, text=True, check=True
            )
            return result.stdout.strip()
        except FileNotFoundError:
            return "Install whisper.cpp for local STT: https://github.com/ggerganov/whisper.cpp"
    except Exception as e:
        return f"Voice capture failed: {e}"


def capture_clipboard():
    """Capture text from clipboard."""
    try:
        if sys.platform == "linux":
            result = subprocess.run(["xclip", "-o"], capture_output=True, text=True, check=True)
        elif sys.platform == "darwin":
            result = subprocess.run(["pbpaste"], capture_output=True, text=True, check=True)
        else:
            return "Clipboard capture not supported on this platform."
        return result.stdout.strip()
    except Exception as e:
        return f"Clipboard capture failed: {e}"


def save_idea(idea: str, file_path: str):
    """Save idea to markdown file with timestamp."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    entry = f"## {timestamp}\n{idea}\n\n---\n\n"
    
    try:
        with open(file_path, "a") as f:
            f.write(entry)
        return f"Idea saved to {file_path}"
    except Exception as e:
        return f"Failed to save idea: {e}"


def main():
    parser = argparse.ArgumentParser(description="Capture ideas via voice, text, or clipboard.")
    parser.add_argument("--voice", action="store_true", help="Capture via voice input")
    parser.add_argument("--text", type=str, help="Capture via text input")
    parser.add_argument("--clipboard", action="store_true", help="Capture from clipboard")
    parser.add_argument("--file", type=str, default=DEFAULT_FILE, help="Custom output file")
    args = parser.parse_args()
    
    if args.voice:
        idea = capture_voice()
    elif args.clipboard:
        idea = capture_clipboard()
    elif args.text:
        idea = args.text
    else:
        parser.print_help()
        return
    
    if idea:
        print(save_idea(idea, args.file))


if __name__ == "__main__":
    main()