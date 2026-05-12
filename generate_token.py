"""
Generate a LiveKit access token for testing the voice agent.
Run: python generate_token.py
"""
from livekit.api import AccessToken, VideoGrants
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("LIVEKIT_API_KEY", "devkey")
API_SECRET = os.getenv("LIVEKIT_API_SECRET", "secret")

token = (
    AccessToken(API_KEY, API_SECRET)
    .with_identity("user-1")
    .with_name("Test User")
    .with_grants(VideoGrants(room_join=True, room="voice-room"))
    .to_jwt()
)

print("\n✅ Your LiveKit Token:\n")
print(token)
print("\nPaste this into the frontend to connect.\n")
