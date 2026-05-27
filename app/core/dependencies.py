from fastapi import Depends, HTTPException, status, Request
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.user import User
from app.crud.user import get_user_by_id
from typing import Optional
import logging

logger = logging.getLogger(__name__)

# ============ DEPENDENCIA: USUARIO ACTUAL ============

async def get_current_user(
    request: Request,
    db: Session = Depends(get_db)
) -> User:
    """
    Obtiene el usuario actual desde la sesión.
    Lanza excepción si no está autenticado.
    """
    # Obtener datos de sesión
    session_data = request.session.get("user", None)
    
    if not session_data or not session_data.get("authenticated"):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="No estás autenticado. Debes iniciar sesión.",
            headers={"WWW-Authenticate": "redirect to login"},
        )
    
    user_id = session_data.get("user_id")
    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Sesión inválida"
        )
    
    user = get_user_by_id(db, user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Usuario no encontrado"
        )
    
    if user.user_status != "ACTIVE":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Usuario inactivo"
        )
    
    return user

# ============ DEPENDENCIA: USUARIO ADMIN ============

async def get_current_admin_user(
    current_user: User = Depends(get_current_user)
) -> User:
    """Verifica que el usuario actual sea ADMIN"""
    if current_user.role.role_name != "ADMIN":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Solo administradores pueden acceder"
        )
    return current_user

# ============ DEPENDENCIA: VERIFICAR PERMISO ============

async def check_permission(
    current_user: User = Depends(get_current_user),
    required_permission: Optional[str] = None
) -> User:
    """Verifica que el usuario tenga un permiso específico"""
    if required_permission:
        permissions = {p.permission_name for p in current_user.role.permissions}
        if required_permission not in permissions:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"No tienes permiso: {required_permission}"
            )
    return current_user

