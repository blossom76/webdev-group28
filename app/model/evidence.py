from datetime import datetime
from sqlalchemy import (
    Column, Integer, String, Text, Boolean, DateTime,
    ForeignKey, Enum
)
from sqlalchemy.orm import relationship
from app.database import Base
from app.model.enums import EvidenceCategory

class EvidenceAttachment(Base):
    """
    Physical or digital evidence items (documents, banking slips, audio, video, emails)
    with strict tamper-proof cryptographic hashing (SHA-256) and chain-of-custody tracking.
    """
    __tablename__ = "evidence_attachments"

    id = Column(Integer, primary_key=True, index=True)
    report_id = Column(Integer, ForeignKey("reports.id", ondelete="CASCADE"), nullable=True, index=True)
    case_id = Column(Integer, ForeignKey("cases.id", ondelete="CASCADE"), nullable=True, index=True)
    title = Column(String(255), nullable=False)
    file_name = Column(String(255), nullable=False)
    file_path = Column(String(500), nullable=False)  # Encrypted object storage URI
    file_size_bytes = Column(Integer, nullable=False)
    mime_type = Column(String(100), nullable=False)
    sha256_hash = Column(String(64), nullable=False, index=True)  # Cryptographic hash for evidentiary integrity
    category = Column(Enum(EvidenceCategory), default=EvidenceCategory.DOCUMENT_CONTRACT, nullable=False)
    description = Column(Text, nullable=True)

    # Uploader & Access Controls
    uploaded_by_user_id = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True, index=True)
    is_uploaded_by_whistleblower = Column(Boolean, default=False, nullable=False)
    is_confidential = Column(Boolean, default=True, nullable=False)
    is_redacted = Column(Boolean, default=False, nullable=False)
    redacted_file_path = Column(String(500), nullable=True)  # Sanitized version for discovery/public disclosures
    chain_of_custody_log = Column(Text, nullable=True)  # Audit log of physical/digital handling

    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    # Relationships
    report = relationship("Report", back_populates="evidence")
    case = relationship("CaseFile", back_populates="evidence")
    uploaded_by = relationship("User")
