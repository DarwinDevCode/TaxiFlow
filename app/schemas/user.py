from pydantic import BaseModel, EmailStr, validator
from typing import Optional
from datetime import datetime

# ============ LOGIN / AUTENTICACIÓN ============

class UserLogin(BaseModel):
    """Schema para login"""
    username: str
    password: str
    
    @validator('username')
    def username_not_empty(cls, v):
        if not v or len(v.strip()) == 0:
            raise ValueError('Username no puede estar vacío')
        return v
    
    @validator('password')
    def password_not_empty(cls, v):
        if not v or len(v.strip()) == 0:
            raise ValueError('Password no puede estar vacío')
        return v

class UserResponse(BaseModel):
    """Response del usuario actual"""
    user_id: int
    username: str
    email: str
    role_id: int
    user_status: str
    created_at: datetime
    
    class Config:
        from_attributes = True

class UserCreate(BaseModel):
    """Schema para crear usuario"""
    username: str
    email: EmailStr
    password: str
    role_id: int
    
    @validator('username')
    def username_valid(cls, v):
        if len(v) < 3:
            raise ValueError('Username debe tener al menos 3 caracteres')
        if len(v) > 50:
            raise ValueError('Username no puede exceder 50 caracteres')
        return v

