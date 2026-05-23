"""
app/agent.py
Builds the LangChain agent and exposes one helper, `reply()`, which the webhook
calls for every message. The agent chooses the LLM provider (OpenAI or Gemini)
from config and later uses the FAQ + Sheets tools.
Built across Session 2 (agent + memory) and Sessions 3-4 (tools).
"""
import logging

from app.config import settings

logger = logging.getLogger(__name__)


def build_agent():
    """
    Create the agent once, at app startup.

    TODO (Session 2):
      - Pick the model from config:
          if settings.llm_provider == "gemini":  llm = ChatGoogleGenerativeAI(...)
          elif settings.llm_provider == "openai": llm = ChatOpenAI(...)
      - Load SYSTEM_PROMPT from app.prompts.
      - Build the agent with create_tool_calling_agent(...) and wrap it in an AgentExecutor.
    TODO (Session 3-4):
      - Attach tools: search_faq (app.tools.faq_search) and save_to_sheet (app.tools.sheets).
    """
    raise NotImplementedError("Built in Session 2.")


async def reply(user_id: str, message: str) -> str:
    """
    The single entry point the webhook uses.

    TODO (Session 2):
      - history = get_history(user_id)        # from app.memory
      - run the agent with `message` + `history`
      - append the user message and the bot reply to `history`
      - return the bot's reply text
    """
    raise NotImplementedError("Built in Session 2.")
