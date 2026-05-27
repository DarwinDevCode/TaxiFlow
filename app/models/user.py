from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, func, Index
from sqlalchemy.orm import relationship
from datetime import datetime
from app.models.base import Base

class User(Base):
    __tablename__ = "users"
    
    user_id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, nullable=False, index=True)
    email = Column(String(120), unique=True, nullable=False, index=True)
    password_hash = Column(String, nullable=False)
    role_id = Column(Integer, ForeignKey("roles.role_id"), nullable=False)
    user_status = Column(String(20), default="ACTIVE")
    last_login = Column(DateTime)
    failed_attempts = Column(Integer, default=0)
    session_status = Column(String(20), default="OFFLINE")
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    
    # Relaciones
    role = relationship("Role", back_populates="users")
    
    def __repr__(self):
        return f"<User {self.username}>"

