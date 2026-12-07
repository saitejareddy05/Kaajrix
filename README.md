# Kaajrix

Open-source AI assistant that finds jobs worldwide, tailors your resume and cover
letter to each job description, and fills applications like a human would,
asking you whenever it is unsure. Local-first, free, no cloud required.

**Status:** Day 1, master profile + resume parser.
            Day 2, SQLite and master profile

## Setup (Windows PowerShell)

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt

ollama pull qwen2.5:7b-instruct
ollama pull qwen2.5:3b-instruct
```

## Try it

```powershell
python -m kaajrix.cli parse path\to\your_resume.pdf
```

This writes `data/master_profile.json`. Open it, fix any mistakes, and add every
project and skill you want the bot to be able to choose from later.

## Run tests

```powershell
pytest
```

## Principles

- The bot never invents facts. Every tailored resume is built only from your master profile.
- Human approval is on by default.
- No auto-submit on sites whose terms forbid automation.

License: MIT
