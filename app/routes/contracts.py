from fastapi import APIRouter, Request, File, UploadFile, Cookie
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

import os
import uuid
import shutil

from app.auth.auth_handler import verify_access_token
from app.services.pdf_service import extract_text_from_pdf
from app.services.ai_service import analyze_contract_with_ai


router = APIRouter()

templates = Jinja2Templates(directory="app/templates")

UPLOAD_DIR = "uploads"


# 🔐 DASHBOARD PROTEGIDO
@router.get("/", response_class=HTMLResponse)
async def dashboard(request: Request, access_token: str = Cookie(None)):

    if not access_token:
        return RedirectResponse(url="/login")

    payload = verify_access_token(access_token)

    if not payload:
        return RedirectResponse(url="/login")

    return templates.TemplateResponse(
        name="dashboard.html",
        request=request,
        context={
            "user": payload.get("sub")
        }
    )


# 📤 UPLOAD + PDF → TEXTO → IA → HTML
@router.post("/upload-contract", response_class=HTMLResponse)
async def upload_contract(
    request: Request,
    file: UploadFile = File(...),
    access_token: str = Cookie(None)
):

    # 🔐 validar token
    if not access_token:
        return RedirectResponse(url="/login")

    payload = verify_access_token(access_token)

    if not payload:
        return RedirectResponse(url="/login")

    # 📁 crear carpeta
    os.makedirs(UPLOAD_DIR, exist_ok=True)

    # 🧪 validar archivo
    if not file or not file.filename:
        return templates.TemplateResponse(
            name="result.html",
            request=request,
            context={"analysis": "Archivo inválido"}
        )

    # 📎 extensión
    ext = os.path.splitext(file.filename)[1]

    # 🧼 nombre seguro
    safe_filename = f"{uuid.uuid4()}{ext}"
    file_path = os.path.join(UPLOAD_DIR, safe_filename)

    # 💾 guardar archivo
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # 📄 EXTRAER TEXTO DEL PDF
    extracted_text = extract_text_from_pdf(file_path)

    # 🤖 ANALIZAR CON IA
    analysis = analyze_contract_with_ai(extracted_text)

    # 🧾 MOSTRAR RESULTADO HTML
    return templates.TemplateResponse(
        name="result.html",
        request=request,
        context={
            "filename": safe_filename,
            "analysis": analysis,
            "user": payload.get("sub")
        }
    )


# -------------------------------------------------------------------
# 📊 PRÁCTICA 1.3: RUTAS PARA DEMOSTRACIÓN DE SSR VS CSR
# -------------------------------------------------------------------

# 📝 Datos simulados de la base de datos
fake_data = [
    {"id": 1, "title": "Contrato Arrendamiento.pdf", "status": "Completado"},
    {"id": 2, "title": "Acuerdo Confidencialidad.pdf", "status": "Pendiente"},
    {"id": 3, "title": "Contrato Compraventa.pdf", "status": "En Revisión"},
]

# 🖥️ Ruta SSR (Renderizado del lado del servidor)
@router.get("/ssr-demo", response_class=HTMLResponse)
async def ssr_demo(request: Request):
    # FastAPI renderiza todo el HTML de una vez con los datos inyectados
    return templates.TemplateResponse(
        name="ssr.html",
        request=request,
        context={"items": fake_data}
    )

# 💻 Ruta CSR (Renderizado del lado del cliente)
@router.get("/csr-demo", response_class=HTMLResponse)
async def csr_demo(request: Request):
    # FastAPI devuelve un HTML vacío. El navegador hará fetch a /api/data
    return templates.TemplateResponse(
        name="csr.html",
        request=request,
        context={}
    )

# 📡 API Endpoint para el CSR
@router.get("/api/data")
async def get_data():
    return {"items": fake_data}