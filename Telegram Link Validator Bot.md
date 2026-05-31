# Telegram Link Validator Bot

This Telegram bot extracts links from messages, checks if they are working, and replies with a numbered list of all working links.

## Features
- **Automatic Link Extraction**: Finds all `http` and `https` links in a message.
- **Link Validation**: Checks each link by attempting a connection (supports HEAD and GET fallbacks).
- **Numbered Sorting**: Replies with a clean, numbered list of active links.

## Setup Instructions

1.  **Get a Bot Token**:
    - Message [@BotFather](https://t.me/BotFather) on Telegram.
    - Create a new bot and copy the API Token.

2.  **Configure the Bot**:
    - Open `main.py`.
    - Replace `"YOUR_BOT_TOKEN_HERE"` with your actual token.

3.  **Install Dependencies**:
    ```bash
    pip install python-telegram-bot httpx
    ```

4.  **Run the Bot**:
    ```bash
    python main.py
    ```

## Usage
Simply send any message containing links to the bot. It will process them and return the working ones in a numbered list.
