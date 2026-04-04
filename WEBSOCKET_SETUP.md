# OBS WebSocket Setup Instructions

## Manual Configuration Required

Please follow these steps to enable the WebSocket server in OBS Studio:

1. **Open OBS Studio** (should be running in the background)

2. **Navigate to Settings:**
   - Click on "File" in the top menu
   - Select "Settings"

3. **Configure WebSocket Server:**
   - In the Settings window, look for "WebSocket" in the left sidebar
   - Click on "WebSocket"
   - Check the box labeled "Enable WebSocket server"
   - Set Server Port to: **4455**
   - Set Password to: **obs_password_2026**
   - Click "Apply" then "OK"

4. **Verify Connection:**
   - The WebSocket server is now running
   - You can test the connection using our test script

## Once Configured

Run this command to test the connection:
```
.\venv\Scripts\python.exe test_obs_connection.py
```

## Production Notes

- The WebSocket server will start automatically when OBS launches
- Password: obs_password_2026
- Port: 4455
- Host: localhost
