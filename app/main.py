from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.routes.auth import router as auth_router
from app.routes.contracts import router as contract_router
from app.database.db import create_tables

# 🚀 App
app = FastAPI(title="Contract AI")


# 📦 Static files (CSS, JS, imágenes)
app.mount(
    "/static",
    StaticFiles(directory="app/static"),
    name="static"
)


# 🧱 Crear tablas (solo en desarrollo)
@app.on_event("startup")
def startup():
    create_tables()


# 🔗 Routes
app.include_router(auth_router)
app.include_router(contract_router)

# 🌐 PWA Endpoints (Servir desde raíz)
from fastapi.responses import FileResponse
import os

@app.get("/manifest.json", include_in_schema=False)
async def manifest():
    return FileResponse(os.path.join("app", "static", "manifest.json"))

@app.get("/sw.js", include_in_schema=False)
async def service_worker():
    return FileResponse(os.path.join("app", "static", "sw.js"))