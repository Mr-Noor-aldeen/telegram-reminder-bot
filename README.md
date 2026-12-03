# Telegram Reminder Bot (demo)

Standard-library Python bot: /remind <minutes> <text>, /list, /cancel <id>. Uses Telegram Bot API long polling.

## Use
1. Create a bot with @BotFather, copy the token.
2. `BOT_TOKEN=<token> python bot.py`

## Test (no token needed, API is mocked)
    pip install pytest && pytest -q

## Honest scope
Reminders are kept in memory (lost on restart). Single process, no database. Logic is tested offline; a live run needs a real token, which has not been used here.
