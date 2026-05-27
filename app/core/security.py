from passlib.context import CryptContext
from app.settings import settings
import logging

# Contexto de encriptación
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

logger = logging.getLogger(__name__)

# ============ FUNCIONES DE HASH ============

def get_password_hash(password: str) -> str:
    """Hashear contraseña con bcrypt"""
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verificar contraseña contra hash"""
    return pwd_context.verify(plain_password, hashed_password)

# ============ SESSION MANAGEMENT ============

def create_session_token(user_id: int, username: str) -> dict:
    """Crear información de sesión para guardar en session de FastAPI"""
    return {
        "user_id": user_id,
        "username": username,
        "authenticated": True
    }

def is_session_valid(session_data: dict) -> bool:
    """Verificar si la sesión es válida"""
    return session_data and session_data.get("authenticated", False) and "user_id" in session_data

logger.info("Security module initialized with bcrypt + Session-based auth")

