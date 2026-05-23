"""
scripts/test_locally.py
Test the agent straight from the terminal — no Facebook, no ngrok needed.

Usage:
  One-shot:      python scripts/test_locally.py "tiem mo cua may gio?"
  Interactive:   python scripts/test_locally.py
                 (keeps one conversation so you can verify memory across turns;
                  type 'quit' or 'exit' to stop)
"""
import asyncio
import os
import sys

# Make `import app` work no matter where the script is launched from:
# add the project root (parent of scripts/) to the import path.
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Windows consoles default to cp1252 and choke on Vietnamese — force UTF-8.
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

from app.agent import build_agent, reply

TEST_USER = "local-test-user"  # fixed id so history persists across turns


async def one_shot(message: str) -> None:
    print("You:", message)
    print("Bot:", await reply(TEST_USER, message))


async def interactive() -> None:
    print("Agent ready. Type a message (or 'quit' to exit).\n")
    while True:
        try:
            message = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if message.lower() in {"quit", "exit", "q"}:
            break
        if not message:
            continue
        print("Bot:", await reply(TEST_USER, message), "\n")


async def main() -> None:
    build_agent()  # build the agent once, just like the server does at startup
    args = sys.argv[1:]
    if args:
        await one_shot(" ".join(args))
    else:
        await interactive()


if __name__ == "__main__":
    asyncio.run(main())
