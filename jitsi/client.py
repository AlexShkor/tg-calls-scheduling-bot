import requests
import uuid
from config.settings import settings
from datetime import datetime
from typing import Optional, Dict, Any


class JitsiClient:
    def __init__(self):
        self.base_url = settings.JITSI_BASE_URL
        self.room_prefix = settings.JITSI_ROOM_PREFIX
    
    def generate_room_name(self, title: str = None) -> str:
        """Generate a unique room name for the call"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        if title:
            # Create a slug from the title
            slug = "".join(c if c.isalnum() else "_" for c in title.lower())[:20]
            return f"{self.room_prefix}{slug}_{timestamp}"
        else:
            # Generate a random room name
            random_id = str(uuid.uuid4())[:8]
            return f"{self.room_prefix}{random_id}_{timestamp}"
    
    def create_meeting_link(self, room_name: str) -> str:
        """Create a full meeting link for participants"""
        return f"{self.base_url}/{room_name}"
    
    def get_meeting_info(self, room_name: str) -> Dict[str, Any]:
        """Get information about a meeting room"""
        # Note: Jitsi doesn't have a direct API for this, 
        # but we can check if the room exists by trying to access it
        meeting_link = self.create_meeting_link(room_name)
        try:
            response = requests.head(meeting_link)
            return {
                "room_name": room_name,
                "meeting_link": meeting_link,
                "is_accessible": response.status_code < 400,
                "status_code": response.status_code
            }
        except Exception as e:
            return {
                "room_name": room_name,
                "meeting_link": meeting_link,
                "is_accessible": False,
                "error": str(e)
            }
    
    def enable_recording(self, room_name: str) -> bool:
        """Enable recording for a meeting (this would be done in the UI)"""
        # In Jitsi, recording is typically enabled by the moderator in the UI
        # We can provide instructions for this
        return True
    
    def get_recording_status(self, room_name: str) -> Dict[str, Any]:
        """Get the recording status for a meeting"""
        # Jitsi doesn't provide a direct API for this
        # In practice, you would need to implement a webhook or check manually
        return {
            "room_name": room_name,
            "recording_enabled": True,
            "note": "Recording status check not implemented - would require webhooks"
        }


# Singleton instance
jitsi_client = JitsiClient()