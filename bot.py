"""
Telegram bot that deletes messages starting with trigger phrases in
Russian, Spanish, and English (case-insensitive).

Triggers (any case):
  - Russian : "давай сделаем"
  - Spanish : "vamos a hacer"
  - English : "let's do"  |  "let's make"

Setup:
  1. Copy .env.example to .env and fill in your BOT_TOKEN.
  2. pip install -r requirements.txt
  3. python bot.py

The bot must be a group admin with the "Delete messages" permission.
"""

import logging
import os
import re

from dotenv import load_dotenv
from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes

load_dotenv()

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

# Phrases that trigger message deletion (matched at the start of the text).
TRIGGER_PHRASES = [
    r"давай\s+сделаем",   # Russian
    r"vamos\s+a\s+hacer",  # Spanish
    r"let'?s\s+do",        # English – "let's do"
    r"let'?s\s+make",      # English – "let's make"
]

TRIGGER_RE = re.compile(
    r"^(?:" + "|".join(TRIGGER_PHRASES) + r")",
    re.IGNORECASE | re.UNICODE,
)


def _starts_with_trigger(text: str) -> bool:
    """Return True if *text* starts with any of the trigger phrases."""
    return bool(TRIGGER_RE.match(text.strip()))


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Delete any message whose text starts with a trigger phrase."""
    message = update.effective_message
    if message is None or not message.text:
        return

    if _starts_with_trigger(message.text):
        try:
            await message.delete()
            logger.info(
                "Deleted message %d in chat %s",
                message.message_id,
                message.chat_id,
            )
        except Exception as exc:
            logger.warning(
                "Could not delete message %d in chat %s: %s",
                message.message_id,
                message.chat_id,
                exc,
            )


def main() -> None:
    token = os.environ.get("BOT_TOKEN")
    if not token:
        raise RuntimeError(
            "BOT_TOKEN is not set. Copy .env.example to .env and add your token."
        )

    application = Application.builder().token(token).build()

    application.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message)
    )

    logger.info("Bot is running…")
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
