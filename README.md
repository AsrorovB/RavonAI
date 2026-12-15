# RavonAI

RavonAI is an early-stage, local-first AI assistant interface built with Flask and Ollama. It is intended to make locally hosted language models easier to use, including for Tajik, Russian, and English conversations.

## Features

- Local model inference through Ollama
- Tajik, Russian, and English prompt support
- Automatic detection of locally installed Ollama models
- Responsive web interface
- No hosted AI API key required

## Requirements

- Python 3.10+
- [Ollama](https://ollama.com/) installed and running
- At least one Ollama model downloaded

## Run on Windows (PowerShell)

```powershell
# 1. Create and activate a virtual environment
py -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2. Install dependencies
python -m pip install -r requirements.txt

# 3. Download a model if you do not already have one
ollama pull qwen2.5:3b

# 4. Start the app
python app.py
```

Open http://127.0.0.1:5000 in your browser.

If PowerShell blocks activation, run the app without activating the environment:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

## Configuration

Copy `.env.example` to `.env` and set `OLLAMA_URL` or `OLLAMA_MODEL` if needed. The app currently reads environment variables directly; load them in your shell before starting the server.

## Project status

This is an initial prototype, not a mature or widely adopted project. Features, tests, accessibility, and documentation will continue to improve. Please report bugs and propose improvements through GitHub Issues.

## License

MIT.
