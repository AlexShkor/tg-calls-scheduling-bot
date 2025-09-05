from telegram import Update
from telegram.ext import ContextTypes
from bot.handlers.utils import send_message


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle the /start command"""
    welcome_message = """
🤖 Welcome to the Telegram Calls Scheduling Bot!

I can help you schedule video calls using Jitsi and record them automatically.

Available commands:
- /schedule - Schedule a new video call
- /mycalls - View your scheduled calls
- /groups - Manage your groups
- /recordings - Access your call recordings
- /help - Show this help message

To get started, use /schedule to create your first video call!
    """.strip()
    
    await send_message(update, context, welcome_message)