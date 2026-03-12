# davai-sdelaem

Telegram bot that **auto-deletes** any group message whose text starts with a
"let's do it" trigger phrase in **Russian**, **Spanish**, or **English**
(case-insensitive, apostrophe-optional).

| Language | Trigger phrase |
|----------|----------------|
| Russian  | `давай сделаем` |
| Spanish  | `vamos a hacer` |
| English  | `let's do` / `let's make` |

---

## Requirements

* Python 3.10+
* A Telegram bot token (create one via [@BotFather](https://t.me/BotFather))
* The bot must be added to the group as an **admin** with the
  *Delete messages* permission

---

## Setup

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Configure the bot token
cp .env.example .env
# Edit .env and set BOT_TOKEN=<your token>

# 3. Run the bot
python bot.py
```

---

## How it works

The bot uses a single `MessageHandler` that fires on every non-command text
message.  If the message matches any trigger phrase at its start (via a
compiled regular expression), the bot calls `message.delete()`.

Errors (e.g. missing permissions) are logged as warnings so the bot keeps
running.

---

## Tests

```bash
pip install pytest
pytest test_bot.py -v
```
