from datetime import datetime
from sqlalchemy import (
    Column, Integer, String, Text, DateTime, Date,
    ForeignKey, Enum
)
from sqlalchemy.orm import relationship
from app.database import Base
from app.model.enums import ProtectionThreatLevel, ProtectionStatus

class ProtectionRequest(Base):
    """
    Formal tracking and management of whistleblower protection, physical security,
    identity shielding, and anti-retaliation legal relief (whistleblower protection statutes).
    """
    __tablename__ = "protection_requests"

    id = Column(Integer, primary_key=True, index=True)
    report_id = Column(Integer, ForeignKey("reports.id", ondelete="CASCADE"), nullable=True, index=True)
    case_id = Column(Integer, ForeignKey("cases.id", ondelete="SET NULL"), nullable=True, index=True)
    assigned_officer_id = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True, index=True)

    threat_level = Column(Enum(ProtectionThreatLevel), default=ProtectionThreatLevel.MODERATE, nullable=False)
    threat_source = Column(String(255), nullable=True)  # Alleged source of retaliation (e.g. employer, implicated official)
    threat_nature = Column(Text, nullable=False)  # Harassment, termination, threats of physical injury, blacklisting
    protection_status = Column(Enum(ProtectionStatus), default=ProtectionStatus.REQUESTED, nullable=False, index=True)
    protective_measures = Column(Text, nullable=True)  # Injunctions, identity masking, safe relocation, legal assistance

    requested_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    decision_date = Column(DateTime, nullable=True)
    decision_notes = Column(Text, nullable=True)
    expiry_date = Column(Date, nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    # Relationships
    report = relationship("Report", back_populates="protection_requests")
    case = relationship("CaseFile", back_populates="protection_requests")
    assigned_officer = relationship("User")
