# AI Learning

Notes and working code from learning LangChain (and related AI/LLM tooling).

Organized as numbered topic folders, roughly in the order they were learned. Each folder is its own small `uv` project with its own dependencies.

## Topics

- [`01_basics`](01_basics) — first LangChain setup, calling a chat model via `langchain-google-genai`

## Running a topic folder

Each topic folder is self-contained:

```bash
cd 01_basics
cp .env.example .env   # fill in your own API key
uv sync
uv run main.py
```
