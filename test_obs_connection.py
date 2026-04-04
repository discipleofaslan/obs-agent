#!/usr/bin/env python3
import asyncio
import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from obs_agent import OBSAgent

async def test_obs_connection():
    """Test basic OBS WebSocket connection"""
    try:
        print("Testing OBS WebSocket connection...")
        
        # Create agent with password from .env
        agent = OBSAgent(password="obs_password_2026")
        
        # Connect to OBS
        await agent.connect()
        print("SUCCESS: Successfully connected to OBS!")
        
        # Get basic info
        version = await agent.get_version()
        print(f"OBS Version: {version}")
        
        # Get scenes
        scenes = await agent.get_scenes()
        print(f"Available scenes: {scenes}")
        
        # Get streaming status
        streaming_status = await agent.get_streaming_status()
        print(f"Streaming status: {streaming_status}")
        
        # Disconnect
        agent.disconnect()
        print("SUCCESS: Successfully disconnected from OBS")
        
        return True
        
    except Exception as e:
        print(f"ERROR: Error connecting to OBS: {e}")
        return False

if __name__ == "__main__":
    success = asyncio.run(test_obs_connection())
    sys.exit(0 if success else 1)
