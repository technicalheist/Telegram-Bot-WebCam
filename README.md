# Telegram Bot WebCam

A Python-based Telegram bot that captures snapshots from a connected webcam on demand and sends them directly to a Telegram chat.

## Features

- Capture webcam snapshots via Telegram commands
- Send images directly to a Telegram chat or group
- Lightweight and runs on Raspberry Pi / Linux servers
- Configurable via environment variables

## Requirements

- Python 3.8+
- A webcam or camera device
- A Telegram bot token (from [@BotFather](https://t.me/BotFather))

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Set environment variables:
   ```bash
   export TELEGRAM_BOT_TOKEN=your-bot-token
   export TELEGRAM_CHAT_ID=your-chat-id
   ```
   Or copy and fill in `.env.example`:
   ```bash
   cp .env.example .env
   ```

3. Run the bot:
   ```bash
   python telegram-server.py
   ```

## Usage

Send commands to your bot in Telegram:
- `/snap` — Capture and send a webcam snapshot

## Project Structure

```
Telegram-Bot-WebCam/
├── telegram-server.py  # Main bot server
├── app.py              # Camera capture logic
├── .env.example        # Environment variable template
└── requirements.txt
```

## License

MIT
