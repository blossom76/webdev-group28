from datetime import datetime
from sqlalchemy import (
    Column, Integer, String, Text, DateTime,
    ForeignKey, Enum
)
from sqlalchemy.orm import relationship
from app.database import Base
from app.model.enums import AuditActionType

class AuditLog(Base):
    """
    Immutable legal audit trail and evidentiary chain of custody.
    Tracks every view, update, status change, export, and confidential
    identity access across the system for statutory compliance.
    """
    __tablename__ = "audit_logs"

    id = Column(Integer, primary_key=True, index=True)
    entity_name = Column(String(64), nullable=False, index=True)  # e.g., 'Report', 'CaseFile', 'WhistleblowerIdentity'
    entity_id = Column(Integer, nullable=False, index=True)
    action = Column(Enum(AuditActionType), nullable=False, index=True)
    actor_user_id = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True, index=True)
    actor_identity = Column(String(100), nullable=True)  # Staff badge or 'ANONYMOUS_WHISTLEBLOWER'
    client_ip_hash = Column(String(64), nullable=True)  # One-way hashed IP address
    user_agent = Column(String(255), nullable=True)
    changes_payload = Column(Text, nullable=True)  # JSON diff of modified attributes or access notes
    timestamp = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)

    # Relationships
    actor = relationship("User", back_populates="audit_logs")
