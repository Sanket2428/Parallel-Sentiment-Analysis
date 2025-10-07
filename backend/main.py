# backend/main.py
import asyncio
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from concurrent.futures import ProcessPoolExecutor
from backend.sentiment_worker import init_worker, analyze_text

app = FastAPI()
executor = ProcessPoolExecutor(max_workers=3, initializer=init_worker)

@app.get("/")
async def root():
    return {"message": "Parallel Sentiment Analysis Dashboard Backend Running"}

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    loop = asyncio.get_running_loop()

    try:
        while True:
            text = await websocket.receive_text()
            future = loop.run_in_executor(executor, analyze_text, text)
            result = await future

            payload = {
                "text": text,
                "sentiment": result
            }

            await websocket.send_json(payload)

    except WebSocketDisconnect:
        print("Client disconnected")
    except Exception as e:
        print(f"Error: {e}")
        await websocket.send_json({"error": str(e)})
