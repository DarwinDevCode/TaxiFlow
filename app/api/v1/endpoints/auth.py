from fastapi import APIRouter, Depends, HTTPException, status, Request, Response
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.schemas.user import UserLogin, UserResponse
from app.services.auth_service import auth_service
from app.core.dependencies import get_current_user
from app.models.user import User
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/auth", tags=["auth"])

# ============ LOGIN (CU16) ============

@router.post("/login")
async def login(
    credentials: UserLogin,
    request: Request,
    db: Session = Depends(get_db)
):
    """
    CU16: Iniciar sesión
    Autentica usuario y crea sesión.
    """
    result = auth_service.login(db, credentials.username, credentials.password)
    if not result:
        logger.warning(f"Failed login attempt for user: {credentials.username}")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Usuario o contraseña incorrectos",
        )
    
    # ============ GUARDAR EN SESIÓN ============
    
    request.session["user"] = result["session_data"]
    
    logger.info(f"User {credentials.username} logged in successfully")
    
    return {
        "success": True,
        "message": f"Bienvenido {result['username']}",
        "user_id": result["user_id"],
        "username": result["username"],
        "role_name": result["role_name"]
    }

# ============ OBTENER USUARIO ACTUAL ============

@router.get("/me", response_model=UserResponse)
async def get_me(current_user: User = Depends(get_current_user)):
    """
    Obtiene información del usuario actual autenticado.
    """
    return UserResponse(
        user_id=current_user.user_id,
        username=current_user.username,
        email=current_user.email,
        role_id=current_user.role_id,
        user_status=current_user.user_status,
        created_at=current_user.created_at
    )

# ============ LOGOUT ============

@router.post("/logout")
async def logout(
    request: Request,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    CU16: Cierra la sesión del usuario.
    """
    auth_service.logout(current_user.user_id, db)
    request.session.clear()
    
    logger.info(f"User {current_user.username} logged out")
    
    return {
        "success": True,
        "message": "Sesión cerrada correctamente"
    }

