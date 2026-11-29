from datetime import datetime
from sqlalchemy import (
    Column, Integer, String, Text, Boolean, DateTime, Date, Numeric,
    ForeignKey, Enum
)
from sqlalchemy.orm import relationship
from app.database import Base
from app.model.enums import (
    ReportStatus,
    ViolationCategory,
    SeverityLevel,
    UrgencyLevel,
    ReporterIdentityType,
    SubmissionChannel,
    SenderType,
)

class Report(Base):
    """
    Core intake model representing a whistleblower disclosure submitted
    to the national whistleblower authority.
    """
    __tablename__ = "reports"

    id = Column(Integer, primary_key=True, index=True)
    tracking_number = Column(String(64), unique=True, index=True, nullable=False)  # Public-facing secure tracking identifier, e.g. "REP-2026-X7K9"
    access_key_hash = Column(String(255), nullable=False)  # Hashed passphrase/token for anonymous whistleblower authentication
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=False)  # Detailed narrative allegation
    category = Column(Enum(ViolationCategory), nullable=False, index=True)
    severity = Column(Enum(SeverityLevel), default=SeverityLevel.MEDIUM, nullable=False, index=True)
    urgency = Column(Enum(UrgencyLevel), default=UrgencyLevel.ROUTINE, nullable=False)
    status = Column(Enum(ReportStatus), default=ReportStatus.SUBMITTED, nullable=False, index=True)
    identity_type = Column(Enum(ReporterIdentityType), default=ReporterIdentityType.ANONYMOUS, nullable=False, index=True)
    submission_channel = Column(Enum(SubmissionChannel), default=SubmissionChannel.SECURE_WEB_PORTAL, nullable=False)

    # Incident Specifics
    incident_date_start = Column(Date, nullable=True)
    incident_date_end = Column(Date, nullable=True)
    incident_location = Column(String(255), nullable=True)
    target_agency_id = Column(Integer, ForeignKey("agencies.id", ondelete="SET NULL"), nullable=True, index=True)
    target_department_name = Column(String(150), nullable=True)
    implicated_persons = Column(Text, nullable=True)  # Suspected officials, positions, roles
    estimated_financial_loss = Column(Numeric(15, 2), nullable=True)  # Potential/actual monetary fraud amount
    public_interest_rationale = Column(Text, nullable=True)  # Public danger, human rights or safety implications

    # Whistleblower Protection Flags
    protection_requested = Column(Boolean, default=False, nullable=False)
    protection_details = Column(Text, nullable=True)

    # Triage and Initial Assessment
    triage_officer_id = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True, index=True)
    triage_notes = Column(Text, nullable=True)
    triaged_at = Column(DateTime, nullable=True)

    # Privacy & Integrity Metadata
    ip_hash = Column(String(128), nullable=True)  # One-way salted hash of submitter IP for anti-spam/rate-limiting without exposing identity

    created_at = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    # Relationships
    target_agency = relationship("Agency", back_populates="reports")
    triage_officer = relationship("User", foreign_keys=[triage_officer_id], back_populates="triaged_reports")
    identity_profile = relationship("WhistleblowerIdentity", back_populates="report", uselist=False, cascade="all, delete-orphan")
    messages = relationship("ReportMessage", back_populates="report", cascade="all, delete-orphan")
    evidence = relationship("EvidenceAttachment", back_populates="report", cascade="all, delete-orphan")
    protection_requests = relationship("ProtectionRequest", back_populates="report", cascade="all, delete-orphan")
    case_links = relationship("CaseReportLink", back_populates="report", cascade="all, delete-orphan")


class WhistleblowerIdentity(Base):
    """
    Segregated, highly protected identity details for whistleblowers who chose
    Confidential or Disclosed status. Stored in a separate table with strict
    role-based access control and audit requirements.
    """
    __tablename__ = "whistleblower_identities"

    id = Column(Integer, primary_key=True, index=True)
    report_id = Column(Integer, ForeignKey("reports.id", ondelete="CASCADE"), unique=True, nullable=False, index=True)
    full_name = Column(String(150), nullable=True)
    identification_number = Column(String(100), nullable=True)  # National ID, passport, or staff PIN
    email = Column(String(150), nullable=True)
    phone_number = Column(String(50), nullable=True)
    address = Column(Text, nullable=True)
    relationship_to_agency = Column(String(100), nullable=True)  # e.g., 'Current Employee', 'Contractor', 'Citizen'
    employer_name = Column(String(150), nullable=True)
    is_confidentiality_agreed = Column(Boolean, default=True, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    # Relationships
    report = relationship("Report", back_populates="identity_profile")


class ReportMessage(Base):
    """
    Encrypted two-way communication channel between the whistleblower
    (using their secret tracking token) and the investigation officers.
    """
    __tablename__ = "report_messages"

    id = Column(Integer, primary_key=True, index=True)
    report_id = Column(Integer, ForeignKey("reports.id", ondelete="CASCADE"), nullable=False, index=True)
    sender_type = Column(Enum(SenderType), nullable=False)
    sender_user_id = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True, index=True)
    message_text = Column(Text, nullable=False)
    is_read = Column(Boolean, default=False, nullable=False)
    read_at = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)

    # Relationships
    report = relationship("Report", back_populates="messages")
    sender_user = relationship("User")
