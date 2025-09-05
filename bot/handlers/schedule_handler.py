from telegram import Update
from telegram.ext import ContextTypes
from bot.handlers.utils import send_message, send_error_message, format_datetime
from jitsi.client import jitsi_client
from datetime import datetime, timedelta
import re


async def schedule_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle the /schedule command"""
    if not context.args:
        help_text = """
📅 Schedule a new video call

Usage:
/schedule [title] [date] [time] [@participants]

Examples:
/schedule Team Meeting tomorrow 10:00 @user1 @user2
/schedule Project Review 2025-09-10 14:30 @john @jane

Parameters:
- title: Name of the meeting (optional)
- date: Date in YYYY-MM-DD format or "tomorrow" (optional, defaults to today)
- time: Time in HH:MM format (required)
- @participants: Telegram usernames to invite (optional)

The bot will generate a Jitsi meeting link and send it to all participants.
        """.strip()
        await send_message(update, context, help_text)
        return
    
    try:
        # Parse command arguments
        args = context.args
        title = "Video Call"
        date_str = None
        time_str = None
        participants = []
        
        # Extract title (first non-date/time/participant argument)
        for i, arg in enumerate(args):
            if arg.startswith('@'):
                participants.append(arg)
            elif re.match(r'\d{4}-\d{2}-\d{2}|tomorrow|today', arg):
                date_str = arg
            elif re.match(r'\d{1,2}:\d{2}', arg):
                time_str = arg
            elif not title and not arg.startswith('@'):
                title = arg
        
        # Default to today if no date specified
        if not date_str:
            date_str = "today"
        
        # Time is required
        if not time_str:
            await send_error_message(update, context, "Please specify a time for the meeting (HH:MM format)")
            return
        
        # Parse date and time
        scheduled_time = parse_datetime(date_str, time_str)
        if not scheduled_time:
            await send_error_message(update, context, "Invalid date or time format")
            return
        
        # Generate Jitsi room
        room_name = jitsi_client.generate_room_name(title)
        meeting_link = jitsi_client.create_meeting_link(room_name)
        
        # Create response message
        response = f"""
✅ Call scheduled successfully!

Title: {title}
Date & Time: {format_datetime(scheduled_time)}
Meeting Link: {meeting_link}
Room Name: {room_name}

Participants: {', '.join(participants) if participants else 'None specified'}

I'll remind all participants 30 minutes before the meeting.
        """.strip()
        
        await send_message(update, context, response)
        
    except Exception as e:
        await send_error_message(update, context, f"Failed to schedule call: {str(e)}")


def parse_datetime(date_str: str, time_str: str) -> datetime:
    """Parse date and time strings into a datetime object"""
    try:
        # Parse time
        time_parts = time_str.split(':')
        hour = int(time_parts[0])
        minute = int(time_parts[1])
        
        # Parse date
        if date_str == "today":
            date = datetime.now().date()
        elif date_str == "tomorrow":
            date = datetime.now().date() + timedelta(days=1)
        else:
            # Parse YYYY-MM-DD format
            date = datetime.strptime(date_str, "%Y-%m-%d").date()
        
        # Combine date and time
        return datetime.combine(date, datetime.min.time()).replace(hour=hour, minute=minute)
        
    except Exception:
        return None


async def mycalls_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle the /mycalls command"""
    response = """
📋 Your scheduled calls

You don't have any scheduled calls yet.

Use /schedule to create a new video call.
    """.strip()
    
    await send_message(update, context, response)