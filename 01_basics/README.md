# 01 - Basics

First steps with LangChain: setting up `ChatGoogleGenerativeAI` and making a single `invoke` call to a Gemini model.

## Setup

```bash
cp .env.example .env   # then fill in GOOGLE_API_KEY with your own key
uv sync
uv run main.py
```

Get a `GOOGLE_API_KEY` from [Google AI Studio](https://aistudio.google.com).
