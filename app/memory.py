"""
app/memory.py
Dead-simple conversation memory: a plain dict in RAM, keyed by the customer's
Facebook PSID. Memory is wiped when the server restarts — that is intentional.
Persistent storage (Postgres etc.) is out of scope for this capstone.
"""
from langchain_core.chat_history import InMemoryChatMessageHistory

# user_id (Facebook PSID) -> that one conversation's message history.
_histories: dict[str, InMemoryChatMessageHistory] = {}


def get_history(user_id: str) -> InMemoryChatMessageHistory:
    """Return this user's history, creating an empty one on first contact."""
    if user_id not in _histories:
        _histories[user_id] = InMemoryChatMessageHistory()
    return _histories[user_id]


def clear_history(user_id: str) -> None:
    """Forget one user's conversation (handy in tests)."""
    _histories.pop(user_id, None)
