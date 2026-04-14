# === file: dashboard_server.py ===
"""
FastAPI Server for the Institutional AI Trading Dashboard.
Exposes REST endpoints that read from the `AppState` singleton,
allowing the front-end dashboard to monitor the trading engine in real time.
"""
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, FileResponse
import os

from src.app_state import app_state

app = FastAPI(title="AI Trading Dashboard API")

# Serve static files matching the old file structure
# But we'll point the root to dashboard.html implicitly
frontend_dir = os.path.dirname(os.path.abspath(__file__))

app.mount("/css", StaticFiles(directory=os.path.join(frontend_dir, "css")), name="css")
app.mount("/js", StaticFiles(directory=os.path.join(frontend_dir, "js")), name="js")

@app.get("/", response_class=HTMLResponse)
async def read_index():
    return FileResponse(os.path.join(frontend_dir, "dashboard.html"))

@app.get("/api/state")
async def get_full_state():
    """Returns the complete snapshot of the trading engine's current state."""
    return app_state.get_full_state()

@app.get("/api/ping")
async def ping():
    return {"status": "ok"}

from pydantic import BaseModel
class ToggleRequest(BaseModel):
    enabled: bool

@app.post("/api/toggle_auto_trade")
async def toggle_auto_trade(req: ToggleRequest):
    app_state.toggle_auto_trade(req.enabled)
    return {"status": "success", "auto_trade_enabled": req.enabled}

class GeminiKeyRequest(BaseModel):
    api_key: str

@app.post("/api/set_gemini_key")
async def set_gemini_key(req: GeminiKeyRequest):
    env_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env")
    
    # Append or update the GEMINI_API_KEY in .env
    env_lines = []
    if os.path.exists(env_path):
        with open(env_path, "r") as f:
            env_lines = f.readlines()
            
    filtered_lines = [line for line in env_lines if not line.startswith("GEMINI_API_KEY=")]
    filtered_lines.append(f"GEMINI_API_KEY={req.api_key}\n")
    
    with open(env_path, "w") as f:
        f.writelines(filtered_lines)
        
    os.environ["GEMINI_API_KEY"] = req.api_key
    # The user should restart to initialize the AI engine
    return {"status": "success", "message": "API Key saved successfully. Please restart the terminal to activate Gemini."}
