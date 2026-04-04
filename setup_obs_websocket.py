#!/usr/bin/env python3
"""
Configure OBS WebSocket Server Settings
This script guides you through enabling the WebSocket server in OBS Studio
"""

import subprocess
import time
import sys

def guide_obs_websocket_setup():
    print("=== OBS WebSocket Setup Guide ===")
    print("\nTo enable the WebSocket server in OBS Studio:")
    print("1. Open OBS Studio (should already be running)")
    print("2. Go to: File -> Settings")
    print("3. Select 'WebSocket' from the left sidebar")
    print("4. Check 'Enable WebSocket server'")
    print("5. Set Server Port: 4455")
    print("6. Set Password: obs_password_2026")
    print("7. Click 'Apply' then 'OK'")
    print("\nPress Enter when you have configured the WebSocket server...")
    input()
    
    return True

def main():
    try:
        # Guide user through setup
        if guide_obs_websocket_setup():
            print("Configuration setup complete!")
            return True
        else:
            print("Setup failed")
            return False
            
    except Exception as e:
        print(f"Error during setup: {e}")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
