from datetime import datetime
from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.orm import relationship
from app.database import Base

class User(Base):
    """
    Authorized personnel within the national whistleblower authority
    (e.g., Triage Officers, Senior Investigators, Case Managers, Legal Officers, Auditors).
    """
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    password = Column(String(255), nullable=False)  # Hashed credential

    # Professional Profile
    full_name = Column(String(100), nullable=True)
    badge_number = Column(String(50), unique=True, index=True, nullable=True)  # Official security badge/employee ID
    department = Column(String(100), nullable=True)
    phone_number = Column(String(50), nullable=True)
    is_active = Column(Boolean, default=True, nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    # RBAC Relationship
    roles = relationship("Role", secondary="user_role", back_populates="users")

    # Operational Relationships
    triaged_reports = relationship("Report", foreign_keys="Report.triage_officer_id", back_populates="triage_officer")
    assigned_cases_lead = relationship("CaseFile", foreign_keys="CaseFile.lead_investigator_id", back_populates="lead_investigator")
    assigned_cases_manager = relationship("CaseFile", foreign_keys="CaseFile.case_manager_id", back_populates="case_manager")
    case_notes = relationship("CaseNote", back_populates="author")
    assigned_tasks = relationship("InvestigationTask", foreign_keys="InvestigationTask.assigned_to_id", back_populates="assignee")
    audit_logs = relationship("AuditLog", back_populates="actor")
