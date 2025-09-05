from telegram import Update
from telegram.ext import ContextTypes
from bot.handlers.utils import send_message, send_error_message


async def groups_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle the /groups command"""
    if not context.args:
        help_text = """
👥 Group Management

Usage:
/groups list - List all your groups
/groups add [group_name] - Add a new group
/groups remove [group_id] - Remove a group
/groups members [group_id] - List group members
/groups addmember [group_id] [@username] - Add member to group
/groups removemember [group_id] [@username] - Remove member from group

Example:
/groups add "Marketing Team"
/groups addmember 123 @john
        """.strip()
        await send_message(update, context, help_text)
        return
    
    action = context.args[0].lower()
    
    if action == "list":
        await list_groups(update, context)
    elif action == "add":
        await add_group(update, context)
    elif action == "remove":
        await remove_group(update, context)
    else:
        await send_error_message(update, context, f"Unknown action: {action}")


async def list_groups(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """List all groups"""
    response = """
📋 Your Groups

You don't have any groups yet.

Use '/groups add [group_name]' to create a new group.
    """.strip()
    
    await send_message(update, context, response)


async def add_group(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Add a new group"""
    if len(context.args) < 2:
        await send_error_message(update, context, "Please specify a group name")
        return
    
    group_name = " ".join(context.args[1:])
    
    response = f"""
✅ Group created successfully!

Name: {group_name}
ID: 12345

You can now add members to this group using:
/groups addmember 12345 [@username]
    """.strip()
    
    await send_message(update, context, response)


async def remove_group(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Remove a group"""
    if len(context.args) < 2:
        await send_error_message(update, context, "Please specify a group ID")
        return
    
    group_id = context.args[1]
    
    response = f"""
✅ Group removed successfully!

Group ID: {group_id}
    """.strip()
    
    await send_message(update, context, response)


async def recordings_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle the /recordings command"""
    response = """
📹 Your Recordings

You don't have any recordings yet.

Recordings will appear here after you schedule and complete video calls.
    """.strip()
    
    await send_message(update, context, response)