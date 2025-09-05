# Telegram Calls Scheduling Bot

A Telegram bot that schedules video calls using Jitsi, records them, and forwards recordings to specific user groups.

## Features

- 📅 Schedule video calls with Jitsi integration
- 🎥 Automatic recording of calls
- 👥 Group management for forwarding recordings
- 🔔 Notifications for scheduled calls
- 📁 Local storage of recordings
- 🌐 Web interface to verify service status
- 🔗 Webhook initiation functionality

## Prerequisites

- Python 3.8+
- Telegram Bot Token (from [@BotFather](https://t.me/BotFather))
- Redis server (for task scheduling)

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd tg-calls-scheduling
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Create a `.env` file with your configuration:
   ```env
   TELEGRAM_BOT_TOKEN=your_telegram_bot_token
   DATABASE_URL=sqlite+aiosqlite:///./storage/database.db
   REDIS_URL=redis://localhost:6379/0
   ```

4. Initialize the database:
   ```bash
   # This will be implemented in the database migration section
   ```

## Usage

1. Start the bot:
   ```bash
   python -m bot.main
   ```

2. In Telegram, start a chat with your bot and use these commands:
   - `/start` - Initialize the bot
   - `/schedule` - Schedule a new video call
   - `/mycalls` - View your scheduled calls
   - `/groups` - Manage your groups
   - `/recordings` - Access your call recordings

3. Access the web interface at `http://localhost:8000` to:
   - Verify the service is running
   - Initiate webhook connections (for production deployment)

## Project Structure

```
tg-calls-scheduling/
├── bot/
│   ├── main.py          # Bot entry point
│   ├── handlers/        # Command handlers
│   └── models/          # Database models
├── jitsi/               # Jitsi integration
├── storage/             # Local storage for recordings
├── config/              # Configuration files
├── requirements.txt     # Python dependencies
└── README.md            # This file

## Web Interface

The service includes a web interface accessible at `http://localhost:8000` when running locally.
The web interface provides:

- Service status verification
- Webhook initiation functionality

When deployed with Docker, the web interface is accessible on port 800.
```

## How It Works

1. **Scheduling**: Users schedule calls using the `/schedule` command
2. **Jitsi Integration**: The bot generates a unique Jitsi room for each call
3. **Recording**: Jitsi automatically records the call when it starts
4. **Storage**: Recordings are saved to local storage
5. **Forwarding**: Recordings are forwarded to specified Telegram groups

## Configuration

All configuration is handled through environment variables:

| Variable | Description | Default |
|----------|-------------|---------|
| `TELEGRAM_BOT_TOKEN` | Your Telegram bot token | Required |
| `JITSI_BASE_URL` | Jitsi server URL | https://meet.jit.si |
| `DATABASE_URL` | Database connection string | sqlite+aiosqlite:///./storage/database.db |
| `REDIS_URL` | Redis connection string | redis://localhost:6379/0 |

## Development

To set up for development:

1. Install development dependencies:
   ```bash
   pip install -r requirements-dev.txt
   ```

2. Run tests:
   ```bash
   pytest
   ```

## Deployment

For production deployment, consider using:

- Docker containers
- Process managers like PM2 or systemd
- Cloud platforms like Heroku, AWS, or Google Cloud

### Docker Deployment

1. Copy the environment file:
   ```bash
   cp .env.example .env
   ```
   
2. Edit `.env` and add your Telegram bot token:
   ```bash
   TELEGRAM_BOT_TOKEN=your_actual_bot_token_here
   ```

3. Start the services:
   ```bash
   docker-compose up -d
   ```

## Webhook Setup

For production deployments, you can set up webhooks for your Telegram bot:

1. Access the web interface at `http://your-domain.com:8000`
2. Click the "Initiate Webhook Connection" button
3. Configure your domain in the Telegram Bot API settings

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.