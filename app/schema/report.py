from datetime import datetime, date
from decimal import Decimal
from typing import Optional
from pydantic import BaseModel, ConfigDict
from app.model.enums import (
    ReportStatus,
    ViolationCategory,
    SeverityLevel,
    UrgencyLevel,
    ReporterIdentityType,
    SubmissionChannel,
)

class ReportBase(BaseModel):
    title: str
    description: str
    category: ViolationCategory
    severity: SeverityLevel = SeverityLevel.MEDIUM
    urgency: UrgencyLevel = UrgencyLevel.ROUTINE
    status: ReportStatus = ReportStatus.SUBMITTED
    identity_type: ReporterIdentityType = ReporterIdentityType.ANONYMOUS
    submission_channel: SubmissionChannel = SubmissionChannel.SECURE_WEB_PORTAL
    incident_date_start: Optional[date] = None
    incident_date_end: Optional[date] = None
    incident_location: Optional[str] = None
    target_agency_id: Optional[int] = None
    target_department_name: Optional[str] = None
    implicated_persons: Optional[str] = None
    estimated_financial_loss: Optional[Decimal] = None
    public_interest_rationale: Optional[str] = None
    protection_requested: bool = False
    protection_details: Optional[str] = None

class ReportCreate(ReportBase):
    tracking_number: Optional[str] = None  # Auto-generated if omitted
    access_key: str  # Plain secret passphrase; service will hash this before storing
    ip_hash: Optional[str] = None

class ReportUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    category: Optional[ViolationCategory] = None
    severity: Optional[SeverityLevel] = None
    urgency: Optional[UrgencyLevel] = None
    status: Optional[ReportStatus] = None
    identity_type: Optional[ReporterIdentityType] = None
    submission_channel: Optional[SubmissionChannel] = None
    incident_date_start: Optional[date] = None
    incident_date_end: Optional[date] = None
    incident_location: Optional[str] = None
    target_agency_id: Optional[int] = None
    target_department_name: Optional[str] = None
    implicated_persons: Optional[str] = None
    estimated_financial_loss: Optional[Decimal] = None
    public_interest_rationale: Optional[str] = None
    protection_requested: Optional[bool] = None
    protection_details: Optional[str] = None
    triage_officer_id: Optional[int] = None
    triage_notes: Optional[str] = None
    triaged_at: Optional[datetime] = None

class ReportOut(ReportBase):
    id: int
    tracking_number: str
    triage_officer_id: Optional[int] = None
    triage_notes: Optional[str] = None
    triaged_at: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
