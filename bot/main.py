import logging
import asyncio
from telegram.ext import Application, CommandHandler
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse
import uvicorn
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

# Create FastAPI app
app = FastAPI(title="Telegram Calls Scheduling Bot API", version="1.0")

# HTML endpoint to verify service is running
@app.get("/", response_class=HTMLResponse)
async def root():
    html_content = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Telegram Calls Scheduling Bot</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; }
            .container { max-width: 800px; margin: 0 auto; }
            .status { padding: 20px; background-color: #f0f8ff; border-radius: 5px; margin: 20px 0; }
            .button { background-color: #4CAF50; color: white; padding: 10px 20px; text-decoration: none; border-radius: 5px; cursor: pointer; }
            .button:hover { background-color: #45a049; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Telegram Calls Scheduling Bot</h1>
            <div class="status">
                <h2>Service Status: <span style="color: green;">Running</span></h2>
                <p>The Telegram Calls Scheduling Bot service is up and running.</p>
            </div>
            <div>
                <h2>Webhook Setup</h2>
                <p>To set up webhooks for your Telegram bot, use the button below:</p>
                <button class="button" onclick="initiateWebhook()">Initiate Webhook Connection</button>
                <div id="webhook-status"></div>
            </div>
            <script>
                async function initiateWebhook() {
                    const statusDiv = document.getElementById('webhook-status');
                    statusDiv.innerHTML = '<p>Setting up webhook...</p>';
                    
                    try {
                        const response = await fetch('/webhook/initiate', {
                            method: 'POST'
                        });
                        const result = await response.json();
                        if (response.ok) {
                            statusDiv.innerHTML = '<p style="color: green;">Webhook initiated successfully!</p>';
                            statusDiv.innerHTML += '<p>Webhook URL: ' + result.webhook_url + '</p>';
                        } else {
                            statusDiv.innerHTML = '<p style="color: red;">Error: ' + result.detail + '</p>';
                        }
                    } catch (error) {
                        statusDiv.innerHTML = '<p style="color: red;">Error: ' + error.message + '</p>';
                    }
                }
            </script>
        </div>
    </body>
    </html>
    """
    return HTMLResponse(content=html_content, status_code=200)

# Webhook initiation endpoint
@app.post("/webhook/initiate")
async def initiate_webhook():
    # This would be implemented to actually set up the webhook with Telegram
    # For now, we'll just return a mock response
    return {
        "message": "Webhook initiation request received",
        "webhook_url": f"https://your-domain.com/webhook/{settings.TELEGRAM_BOT_TOKEN}"
    }

async def run_bot(application):
    """Run the Telegram bot"""
    await application.initialize()
    await application.start()
    await application.updater.start_polling()

def main():
    """Start the bot and web server"""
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
    
    # Run both the bot and web server concurrently
    logger.info("Starting Telegram Calls Scheduling Bot and Web Server...")
    
    # Create and run both services concurrently
    async def run_both():
        # Start the web server in the background
        config = uvicorn.Config(app, host="0.0.0.0", port=8000, log_level="info")
        server = uvicorn.Server(config)
        
        # Run both the bot and web server
        await asyncio.gather(
            server.serve(),
            run_bot(application)
        )
    
    # Run the asyncio event loop
    asyncio.run(run_both())


if __name__ == "__main__":
    main()