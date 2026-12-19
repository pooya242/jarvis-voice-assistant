# Jarvis

Small Flask web voice assistant using Groq LLMs.

## Features
- Browser speech-in / speech-out UI
- Groq chat completion backend
- Procfile for one-click deploys

## Tech stack
Python, Flask, Groq

## Setup
```bash
pip install -r requirements.txt   # if present
cp .env.example .env              # then fill in your own values
```

> All credentials, user data and session files are intentionally excluded. Configure everything through environment variables.
