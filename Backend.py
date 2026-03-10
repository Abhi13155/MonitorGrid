# main.py
import sys
sys.path.insert(0, "<path to libs>/libs")

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from auth.middleware import AuthMiddleware

from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from routers import status, control, logs, server, apps ,auth
from utils.process_manager import ensure_logs_dir, stop_application
from config import PROCESSES, validate_config
import atexit

validate_config()
ensure_logs_dir()

app = FastAPI(title="MonitorGrid")

app.add_middleware(AuthMiddleware)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True,
)

app.mount("/static", StaticFiles(directory=".", html=True), name="static")
# 🔐 GLOBAL AUTH MIDDLEWARE

@app.get("/")
async def login_page():
    return FileResponse("login.html")

@app.get("/login.html")
async def login_page():
    return FileResponse("login.html")

@app.get("/Frontend.html")
async def frontend():
    return FileResponse("Frontend.html")

# Routers
app.include_router(status.router)
app.include_router(control.router)
app.include_router(logs.router)
app.include_router(server.router)
app.include_router(apps.router)
app.include_router(auth.router)

# ✅ Serve Frontend UI as homepage

def root():
    return {"message": "Monitoring Tool Backend is UP"}

def cleanup():
    for app_name in PROCESSES:
        stop_application(app_name)

atexit.register(cleanup)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=5000)
