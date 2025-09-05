from telegram import Update
from telegram.ext import ContextTypes
import logging

# Set up logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)


async def send_message(update: Update, context: ContextTypes.DEFAULT_TYPE, text: str, parse_mode: str = None):
    """Send a message to the user"""
    try:
        if update.message:
            await update.message.reply_text(text, parse_mode=parse_mode)
        elif update.callback_query:
            await update.callback_query.message.reply_text(text, parse_mode=parse_mode)
    except Exception as e:
        logger.error(f"Error sending message: {e}")


async def send_error_message(update: Update, context: ContextTypes.DEFAULT_TYPE, error: str):
    """Send an error message to the user"""
    error_message = f"❌ An error occurred: {error}"
    await send_message(update, context, error_message)


def escape_markdown(text: str) -> str:
    """Escape special characters for Markdown"""
    escape_chars = ['_', '*', '[', ']', '(', ')', '~', '`', '>', '#', '+', '-', '=', '|', '{', '}', '.', '!']
    for char in escape_chars:
        text = text.replace(char, f'\\{char}')
    return text


def format_datetime(dt) -> str:
    """Format datetime for display"""
    if dt:
        return dt.strftime("%Y-%m-%d %H:%M")
    return "N/A"