import logging
from telegram.ext import Application, CommandHandler
from config.settings import settings
from bot.handlers.start_handler import start_command
from bot.handlers.schedule_handler import schedule_command, mycalls_command
from bot.handlers.group_handler import groups_command, recordings_command

# Set up logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)


def main():
    """Start the bot"""
    # Check if bot token is configured
    if not settings.TELEGRAM_BOT_TOKEN:
        logger.error("TELEGRAM_BOT_TOKEN is not set in environment variables")
        return
    
    # Create the Application
    application = Application.builder().token(settings.TELEGRAM_BOT_TOKEN).build()
    
    # Register command handlers
    application.add_handler(CommandHandler("start", start_command))
    application.add_handler(CommandHandler("schedule", schedule_command))
    application.add_handler(CommandHandler("mycalls", mycalls_command))
    application.add_handler(CommandHandler("groups", groups_command))
    application.add_handler(CommandHandler("recordings", recordings_command))
    
    # Add help command
    async def help_command(update, context):
        help_text = """
🤖 Telegram Calls Scheduling Bot Help

Available commands:
/start - Initialize the bot
/schedule - Schedule a new video call
/mycalls - View your scheduled calls
/groups - Manage your groups
/recordings - Access your call recordings
/help - Show this help message

For detailed usage of each command, type the command without arguments.
        """.strip()
        await update.message.reply_text(help_text)
    
    application.add_handler(CommandHandler("help", help_command))
    
    # Run the bot
    logger.info("Starting Telegram Calls Scheduling Bot...")
    application.run_polling()


if __name__ == "__main__":
    main()