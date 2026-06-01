from fastapi import APIRouter, Request, Form, Depends
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

from sqlalchemy.orm import Session

from app.database.db import get_db
from app.services.user_service import get_user_by_email
from app.auth.security import verify_password
from app.auth.auth_handler import create_access_token

router = APIRouter()

templates = Jinja2Templates(directory="app/templates")


# 🔐 LOGIN PAGE
@router.get("/login", response_class=HTMLResponse)
async def login_page(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="login.html",
        context={}
    )


# 🔐 LOGIN POST
@router.post("/login")
async def login(
    request: Request,
    email: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db)
):

    user = get_user_by_email(db, email)

    if not user:
        return templates.TemplateResponse(
            request=request,
            name="login.html",
            context={"error": "Usuario no encontrado"}
        )

    if not verify_password(password, user.password):
        return templates.TemplateResponse(
            request=request,
            name="login.html",
            context={"error": "Contraseña incorrecta"}
        )

    token = create_access_token({"sub": user.email})

    response = RedirectResponse(url="/", status_code=302)

    response.set_cookie(
        key="access_token",
        value=token,
        httponly=True,
        max_age=60 * 60  # 1 hora
    )

    return response