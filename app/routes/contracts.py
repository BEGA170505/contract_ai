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