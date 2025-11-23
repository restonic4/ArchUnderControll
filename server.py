import asyncio
import websockets
import json

# Store connected browsers
browsers = set()

async def handler(websocket):
    # We need to determine if the connection is a BROWSER or a TRIGGER
    # We'll ask the client to identify itself immediately upon connection.
    
    try:
        message = await websocket.recv()
        data = json.loads(message)
        client_type = data.get("type")

        if client_type == "BROWSER":
            browsers.add(websocket)
            print("Browser Connected")
            await websocket.wait_closed()
        
        elif client_type == "TRIGGER":
            command = data.get("command")
            print(f"Trigger received: {command}")
            # Broadcast command to all connected browsers
            if browsers:
                # Create a list of tasks to send messages to all browsers
                await asyncio.gather(
                    *[browser.send(command) for browser in browsers],
                    return_exceptions=True
                )
            else:
                print("No browser connected to receive command.")

    except Exception as e:
        print(f"Connection error: {e}")
    finally:
        if websocket in browsers:
            browsers.remove(websocket)
            print("Browser Disconnected")

async def main():
    async with websockets.serve(handler, "localhost", 8765):
        print("Hub Server running on ws://localhost:8765")
        await asyncio.get_running_loop().create_future()  # Run forever

if __name__ == "__main__":
    asyncio.run(main())