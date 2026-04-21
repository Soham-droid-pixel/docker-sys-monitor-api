from fastapi import FastAPI
import psutil
import platform

app = FastAPI()

@app.get("/")
def get_stats():
    return {
        "status": "Container is Healthy",
        "os": platform.system(),
        "cpu_usage": f"{psutil.cpu_percent(interval=1)}%",
        "ram_usage": f"{psutil.virtual_memory().percent}%",
        "message": "System Monitor is running inside Docker!"
    }