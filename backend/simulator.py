import asyncio
import websockets
import pandas as pd
import random

# Backend WebSocket server URL
WS_URL = "ws://localhost:8000/ws"

# Path to dataset
DATA_FILE = "../data/sample.csv"   # Adjust path if needed

async def simulate_stream():
    # Load dataset
    try:
        df = pd.read_csv(DATA_FILE)
    except FileNotFoundError:
        print(f"❌ Dataset not found at {DATA_FILE}")
        return

    if "text" not in df.columns:
        print("❌ CSV must have a 'text' column")
        return

    # Connect to backend WebSocket
    async with websockets.connect(WS_URL) as ws:
        print("✅ Connected to backend. Starting stream...")

        # Loop through dataset
        for _, row in df.iterrows():
            text = str(row["text"])

            # Send text to backend
            await ws.send(text)
            print(f"📤 Sent: {text[:50]}...")

            # Wait before sending next (simulate real-time)
            await asyncio.sleep(random.uniform(0.5, 2.0))  # 0.5–2 sec delay

        print("✅ Simulation finished.")

if __name__ == "__main__":
    asyncio.run(simulate_stream())
