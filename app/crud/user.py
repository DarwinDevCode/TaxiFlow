from sqlalchemy.orm import Session
from app.models.user import User
from app.core.security import get_password_hash, verify_password
from typing import Optional
import logging

logger = logging.getLogger(__name__)

# ============ OBTENER USUARIO ============

def get_user_by_username(db: Session, username: str) -> Optional[User]:
    """Obtiene usuario por username"""
    return db.query(User).filter(User.username == username).first()

def get_user_by_id(db: Session, user_id: int) -> Optional[User]:
    """Obtiene usuario por ID"""
    return db.query(User).filter(User.user_id == user_id).first()

def get_user_by_email(db: Session, email: str) -> Optional[User]:
    """Obtiene usuario por email"""
    return db.query(User).filter(User.email == email).first()

# ============ AUTENTICACIÓN ============

def authenticate_user(
    db: Session, username: str, password: str
) -> Optional[User]:
    """
    Autentica usuario verificando username y password.
    Retorna User si es válido, None si no.
    """
    user = get_user_by_username(db, username)
    if not user:
        logger.warning(f"Login attempt with non-existent user: {username}")
        return None
    
    if not verify_password(password, user.password_hash):
        logger.warning(f"Failed login attempt for user: {username}")
        return None
    
    logger.info(f"Successful login for user: {username}")
    return user

# ============ CREAR USUARIO ============

def create_user(
    db: Session, 
    username: str, 
    email: str, 
    password: str, 
    role_id: int
) -> User:
    """Crea un nuevo usuario"""
    hashed_password = get_password_hash(password)
    db_user = User(
        username=username,
        email=email,
        password_hash=hashed_password,
        role_id=role_id,
        user_status="ACTIVE"
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    logger.info(f"User created: {username}")
    return db_user

# ============ ACTUALIZAR USUARIO ============

def update_user_last_login(db: Session, user_id: int):
    """Actualiza el último login del usuario"""
    from datetime import datetime
    user = get_user_by_id(db, user_id)
    if user:
        user.last_login = datetime.utcnow()
        user.failed_attempts = 0
        db.commit()
        logger.info(f"Updated last login for user: {user_id}")

def update_user_session_status(db: Session, user_id: int, status: str):
    """Actualiza el estado de sesión del usuario"""
    user = get_user_by_id(db, user_id)
    if user:
        user.session_status = status
        db.commit()
        logger.info(f"Updated session status for user {user_id}: {status}")

def increment_failed_attempts(db: Session, user_id: int):
    """Incrementa contador de intentos fallidos"""
    user = get_user_by_id(db, user_id)
    if user:
        user.failed_attempts += 1
        if user.failed_attempts >= 5:
            user.user_status = "LOCKED"
            logger.warning(f"User locked due to failed attempts: {user_id}")
        db.commit()

