from sqlalchemy.orm import Session
from app.crud.user import authenticate_user, update_user_last_login
from app.models.user import User
from app.core.security import create_session_token
from typing import Optional
import logging

logger = logging.getLogger(__name__)

# ============ SERVICIO DE AUTENTICACIÓN ============

class AuthService:
    """Servicio para gestionar autenticación y sesiones"""
    
    @staticmethod
    def login(db: Session, username: str, password: str) -> Optional[dict]:
        """
        Autentica usuario y genera tokens de sesión.
        Retorna diccionario con datos de sesión si es válido, None si no.
        """
        user = authenticate_user(db, username, password)
        if not user:
            return None
        
        # Actualizar último login
        update_user_last_login(db, user.user_id)
        
        # Crear datos de sesión
        session_data = create_session_token(user.user_id, user.username)
        
        logger.info(f"Login successful for user: {username}")
        return {
            "user_id": user.user_id,
            "username": user.username,
            "email": user.email,
            "role_id": user.role_id,
            "role_name": user.role.role_name if user.role else "UNKNOWN",
            "session_data": session_data
        }
    
    @staticmethod
    def logout(user_id: int, db: Session):
        """Realiza logout del usuario"""
        from app.crud.user import update_user_session_status
        update_user_session_status(db, user_id, "OFFLINE")
        logger.info(f"Logout for user_id: {user_id}")

# ============ INSTANCIA SINGLETON ============

auth_service = AuthService()

