# realtime/websocket_server.py

import asyncio
import websockets
import redis
import json

r = redis.Redis(host='localhost', port=6379, decode_responses=True)

async def send_data(websocket):
    while True:
        data = r.get("latest_metrics")
        if data:
            await websocket.send(data)
        await asyncio.sleep(1)


async def main():
    async with websockets.serve(send_data, "0.0.0.0", 6789):
        print("🚀 WebSocket server running on ws://localhost:6789")
        await asyncio.Future()  # run forever


if __name__ == "__main__":
    asyncio.run(main())