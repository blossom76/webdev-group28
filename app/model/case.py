from datetime import datetime
from sqlalchemy import (
    Column, Integer, String, Text, Boolean, DateTime, Date,
    ForeignKey, Enum, UniqueConstraint
)
from sqlalchemy.orm import relationship
from app.database import Base
from app.model.enums import (
    CaseStage,
    CasePriority,
    CaseOutcome,
    TaskStatus,
)

class CaseFile(Base):
    """
    Represents an official investigation file opened by the national authority,
    originating from one or more whistleblower reports or initiated proprio motu.
    """
    __tablename__ = "cases"

    id = Column(Integer, primary_key=True, index=True)
    case_number = Column(String(64), unique=True, index=True, nullable=False)  # e.g. "CASE-2026-0012"
    title = Column(String(255), nullable=False)
    synopsis = Column(Text, nullable=False)  # Terms of reference and investigative scope
    stage = Column(Enum(CaseStage), default=CaseStage.INTAKE_EVALUATION, nullable=False, index=True)
    priority = Column(Enum(CasePriority), default=CasePriority.MEDIUM, nullable=False, index=True)
    outcome = Column(Enum(CaseOutcome), nullable=True)

    # Lead Personnel
    lead_investigator_id = Column(Integer, ForeignKey("users.id", ondelete="RESTRICT"), nullable=True, index=True)
    case_manager_id = Column(Integer, ForeignKey("users.id", ondelete="RESTRICT"), nullable=True, index=True)

    # Jurisdiction and Origin
    target_agency_id = Column(Integer, ForeignKey("agencies.id", ondelete="SET NULL"), nullable=True, index=True)
    primary_report_id = Column(Integer, ForeignKey("reports.id", ondelete="SET NULL"), nullable=True, index=True)

    # Timeline & Milestones
    opened_date = Column(Date, default=lambda: datetime.utcnow().date(), nullable=False)
    target_completion_date = Column(Date, nullable=True)
    closed_date = Column(Date, nullable=True)

    # Concluding Findings & Recommendations
    findings_summary = Column(Text, nullable=True)
    corrective_actions = Column(Text, nullable=True)
    is_confidential = Column(Boolean, default=True, nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    # Relationships
    lead_investigator = relationship("User", foreign_keys=[lead_investigator_id], back_populates="assigned_cases_lead")
    case_manager = relationship("User", foreign_keys=[case_manager_id], back_populates="assigned_cases_manager")
    target_agency = relationship("Agency", back_populates="cases")
    primary_report = relationship("Report", foreign_keys=[primary_report_id])
    linked_reports = relationship("CaseReportLink", back_populates="case", cascade="all, delete-orphan")
    notes = relationship("CaseNote", back_populates="case", cascade="all, delete-orphan")
    tasks = relationship("InvestigationTask", back_populates="case", cascade="all, delete-orphan")
    evidence = relationship("EvidenceAttachment", back_populates="case", cascade="all, delete-orphan")
    referrals = relationship("CaseReferral", back_populates="case", cascade="all, delete-orphan")
    protection_requests = relationship("ProtectionRequest", back_populates="case")


class CaseReportLink(Base):
    """
    Many-to-Many linkage table allowing complex investigations to consolidate
    multiple related whistleblower disclosures into a single case dossier.
    """
    __tablename__ = "case_report_links"

    id = Column(Integer, primary_key=True, index=True)
    case_id = Column(Integer, ForeignKey("cases.id", ondelete="CASCADE"), nullable=False, index=True)
    report_id = Column(Integer, ForeignKey("reports.id", ondelete="CASCADE"), nullable=False, index=True)
    linked_by_id = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    link_rationale = Column(String(255), nullable=True)
    linked_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    __table_args__ = (
        UniqueConstraint("case_id", "report_id", name="uq_case_report"),
    )

    # Relationships
    case = relationship("CaseFile", back_populates="linked_reports")
    report = relationship("Report", back_populates="case_links")
    linked_by = relationship("User")


class CaseNote(Base):
    """
    Internal confidential notes, investigator deliberations, witness interview logs,
    and evidence analysis records.
    """
    __tablename__ = "case_notes"

    id = Column(Integer, primary_key=True, index=True)
    case_id = Column(Integer, ForeignKey("cases.id", ondelete="CASCADE"), nullable=False, index=True)
    author_id = Column(Integer, ForeignKey("users.id", ondelete="RESTRICT"), nullable=False, index=True)
    note_type = Column(String(50), default="INVESTIGATION_NOTE", nullable=False)  # e.g., 'WITNESS_INTERVIEW', 'LEGAL_OPINION', 'SURVEILLANCE'
    subject = Column(String(255), nullable=False)
    body = Column(Text, nullable=False)
    interviewee_name = Column(String(150), nullable=True)
    interview_date = Column(DateTime, nullable=True)
    is_restricted = Column(Boolean, default=False, nullable=False)  # Only accessible to lead investigator and case manager

    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    # Relationships
    case = relationship("CaseFile", back_populates="notes")
    author = relationship("User", back_populates="case_notes")


class InvestigationTask(Base):
    """
    Investigation milestones, subpoena requests, field audits, and actionable assignments.
    """
    __tablename__ = "investigation_tasks"

    id = Column(Integer, primary_key=True, index=True)
    case_id = Column(Integer, ForeignKey("cases.id", ondelete="CASCADE"), nullable=False, index=True)
    assigned_to_id = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True, index=True)
    created_by_id = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    title = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)
    priority = Column(Enum(CasePriority), default=CasePriority.MEDIUM, nullable=False)
    status = Column(Enum(TaskStatus), default=TaskStatus.PENDING, nullable=False, index=True)
    due_date = Column(Date, nullable=True)
    completed_at = Column(DateTime, nullable=True)
    findings_summary = Column(Text, nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    # Relationships
    case = relationship("CaseFile", back_populates="tasks")
    assignee = relationship("User", foreign_keys=[assigned_to_id], back_populates="assigned_tasks")
    creator = relationship("User", foreign_keys=[created_by_id])


class CaseReferral(Base):
    """
    Formal transmission of cases to external statutory bodies (e.g. Special Prosecutor,
    National Anti-Corruption Bureau, Auditor General, or Police).
    """
    __tablename__ = "case_referrals"

    id = Column(Integer, primary_key=True, index=True)
    case_id = Column(Integer, ForeignKey("cases.id", ondelete="CASCADE"), nullable=False, index=True)
    referred_by_id = Column(Integer, ForeignKey("users.id", ondelete="RESTRICT"), nullable=False)
    recipient_agency = Column(String(200), nullable=False)  # e.g., 'Director of Public Prosecutions'
    external_reference_code = Column(String(100), nullable=True)
    referral_date = Column(Date, default=lambda: datetime.utcnow().date(), nullable=False)
    justification = Column(Text, nullable=False)
    current_status = Column(String(100), default="TRANSMITTED", nullable=False)  # e.g., 'TRANSMITTED', 'IN_TRIAL', 'CONCLUDED'
    status_update_notes = Column(Text, nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    # Relationships
    case = relationship("CaseFile", back_populates="referrals")
    referred_by = relationship("User")
