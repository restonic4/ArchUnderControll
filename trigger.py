import asyncio
import websockets
import json
import sys

async def send_command():
    uri = "ws://localhost:8765"
    
    # Get command from arguments (e.g., python trigger.py play)
    # Default to 'play' if no arg provided
    cmd = sys.argv[1] if len(sys.argv) > 1 else "play"

    try:
        async with websockets.connect(uri) as websocket:
            # Identify as a TRIGGER and send the command
            message = {
                "type": "TRIGGER",
                "command": cmd
            }
            await websocket.send(json.dumps(message))
            # We don't wait for a reply, just fire and forget
    except Exception as e:
        print(f"Could not connect to server. Is it running? Error: {e}")

if __name__ == "__main__":
    asyncio.run(send_command())