from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.database import Base

class Role(Base):
    """
    Role-Based Access Control (RBAC) definitions such as:
    SUPER_ADMIN, INTAKE_TRIAGE_OFFICER, SENIOR_INVESTIGATOR,
    CASE_MANAGER, LEGAL_COUNSEL, PROTECTION_OFFICER, AUDITOR.
    """
    __tablename__ = "roles"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), unique=True, index=True, nullable=False)  # Role name
    description = Column(String(255), nullable=True)  # Scope of authority and permissions

    users = relationship("User", secondary="user_role", back_populates="roles")
