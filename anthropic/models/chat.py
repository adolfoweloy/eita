"""A minimal terminal chatbot using the Anthropic API.

Your prompt is typed normally; Claude's reply streams back in a different colour.
Type 'exit' or 'quit' (or press Ctrl+D / Ctrl+C) to leave.
"""

import os
import sys

import anthropic
from dotenv import load_dotenv

MODEL = "claude-opus-5-5"

# ANSI colours
CYAN = "\033[36m"
GREY = "\033[90m"
RED = "\033[31m"
RESET = "\033[0m"


def main() -> None:
    load_dotenv()  # picks up ANTHROPIC_API_KEY from a local .env file, if present
    if not (os.getenv("ANTHROPIC_API_KEY") or os.getenv("ANTHROPIC_AUTH_TOKEN")):
        sys.exit("ANTHROPIC_API_KEY is not set. Export it or put it in a .env file here.")
    client = anthropic.Anthropic()
    history: list = []

    print(f"{GREY}Chatting with {MODEL}. Type 'exit' to quit.{RESET}\n")

    while True:
        try:
            prompt = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        if not prompt:
            continue
        if prompt.lower() in {"exit", "quit"}:
            break

        history.append({"role": "user", "content": prompt})

        try:
            print(f"\n{CYAN}Claude: ", end="", flush=True)
            with client.beta.messages.stream(
                model=MODEL,
                max_tokens=64000,
                output_config={"effort": "low"},
                # If the model declines on safety grounds, the API retries
                # on a suitable fallback model within the same call.
                betas=["server-side-fallback-2026-07-01"],
                fallbacks="default",
                messages=history,
            ) as stream:
                for text in stream.text_stream:
                    print(text, end="", flush=True)
                response = stream.get_final_message()
            print(f"{RESET}\n")
        except anthropic.APIError as e:
            print(f"{RESET}\n{RED}API error: {e}{RESET}\n")
            history.pop()  # drop the unanswered prompt so history stays valid
            continue

        if response.stop_reason == "refusal":
            print(f"{RED}(Claude declined to answer this one.){RESET}\n")

        # Append the full content (not just text) so thinking blocks are preserved.
        history.append({"role": "assistant", "content": response.content})


if __name__ == "__main__":
    main()
