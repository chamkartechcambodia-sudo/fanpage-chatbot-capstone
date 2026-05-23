"""
app/messenger.py
Sends replies back to the customer through the Facebook Graph API.
One job: take a recipient PSID + text and POST it to Facebook.
"""
import logging

import httpx

from app.config import settings

logger = logging.getLogger(__name__)

# v22.0 is the Graph API version this course targets.
GRAPH_API_URL = "https://graph.facebook.com/v22.0/me/messages"


async def send_message(recipient_id: str, text: str) -> None:
    """Send `text` to the customer identified by `recipient_id` (their PSID)."""
    payload = {
        "recipient": {"id": recipient_id},
        "message": {"text": text},
    }
    params = {"access_token": settings.fb_page_access_token}

    # NOTE on pitfall #1 (newline/quote escaping): the old n8n build broke
    # because it hand-built the JSON string. Here we pass `json=payload` and
    # httpx serializes it correctly, so special characters are handled for us —
    # do NOT manually escape, or you'll double-escape and send literal "\n".
    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(GRAPH_API_URL, params=params, json=payload)
            response.raise_for_status()
            logger.info("Sent reply to %s", recipient_id)
    except httpx.HTTPStatusError as error:
        # Facebook's real reason lives in the response body — surface it for debugging.
        logger.error(
            "Failed to send message to %s: %s | Graph API said: %s",
            recipient_id, error, error.response.text,
        )
    except httpx.HTTPError as error:
        # Network-level failure (timeout, DNS, etc.) — no response body to show.
        logger.error("Failed to send message to %s: %s", recipient_id, error)
