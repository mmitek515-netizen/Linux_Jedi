from fastapi import FastAPI
import httpx

app = FastAPI()

@app.get("/api/fleet")
async def get_fleet():
    # Mocking MCP interaction
    return {"status": "online", "ships": 9}
