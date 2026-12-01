# Simple Claude chatbot

A minimal terminal chatbot built on the Anthropic API. You type a prompt and Claude's reply streams back in cyan. It remembers the conversation, so you can ask follow-up questions.

## Requirements

- Python 3.10+
- [uv](https://docs.astral.sh/uv/)
- An Anthropic API key from [console.anthropic.com](https://console.anthropic.com/)

## Setup

1. Install the dependencies:

   ```bash
   uv sync
   ```

2. Create a `.env` file in this directory with your API key:

   ```bash
   echo 'ANTHROPIC_API_KEY=sk-ant-...' > .env
   ```

   `.env` is listed in `.gitignore`, so the key won't be committed. If you'd rather not use a `.env` file, you can export `ANTHROPIC_API_KEY` in your shell instead.

## Running

```bash
uv run python chat.py
```

Type your prompt and press Enter. To quit, type `exit` or `quit`, or press Ctrl+D or Ctrl+C.

## Configuration

These settings are in `chat.py`:

- **Model:** `MODEL` (default `claude-opus-5-5`).
- **Effort:** `output_config={"effort": "low"}` keeps chat replies fast. Raise it to `medium` or `high` for harder questions.
- **Refusal fallback:** if Claude declines a request on safety grounds, the API retries it on a fallback model. To turn this off, remove the `betas` and `fallbacks` lines.
