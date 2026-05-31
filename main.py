import re
import httpx
import os
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Hardcoded bot token
BOT_TOKEN = "8909435876:AAEYHG1GXb0fDop0rPdpd7wH5fEsRzNLgVk"

# Function to extract URLs from text
def extract_urls(text):
    url_pattern = re.compile(r'https?://(?:[-\w.]|(?:%[0-9a-fA-F]{2}))+')
    return url_pattern.findall(text)

# Function to check if a URL is working asynchronously
async def check_url(url):
    try:
        async with httpx.AsyncClient(timeout=5, follow_redirects=True) as client:
            # Try HEAD request first as it's faster and uses less bandwidth
            try:
                response = await client.head(url)
                if 200 <= response.status_code < 300:
                    return True
            except Exception:
                pass
            
            # If HEAD fails or returns non-2xx, try GET request as some sites block HEAD
            response = await client.get(url)
            return 200 <= response.status_code < 300
    except Exception:
        return False

# Command handler for /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text("Hi! Send me a message with some links and I'll tell you which ones are working.")

# Message handler for all text messages
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    text = update.message.text
    if not text:
        return

    urls = extract_urls(text)
    if not urls:
        await update.message.reply_text("No links found in your message.")
        return

    working_links = []
    for url in urls:
        if await check_url(url):
            working_links.append(url)

    if working_links:
        # Sort links alphabetically for consistent numbering
        working_links.sort()
        response_text = "Here are the working links I found:\n"
        for i, link in enumerate(working_links, 1):
            response_text += f"{i}. {link}\n"
    else:
        response_text = "No working links found in your message."

    await update.message.reply_text(response_text)

def main() -> None:
    application = Application.builder().token(BOT_TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()
