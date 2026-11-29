from datetime import datetime, date
from typing import Optional
from pydantic import BaseModel, ConfigDict
from app.model.enums import ProtectionThreatLevel, ProtectionStatus

class ProtectionBase(BaseModel):
    report_id: Optional[int] = None
    case_id: Optional[int] = None
    assigned_officer_id: Optional[int] = None
    threat_level: ProtectionThreatLevel = ProtectionThreatLevel.MODERATE
    threat_source: Optional[str] = None
    threat_nature: str
    protection_status: ProtectionStatus = ProtectionStatus.REQUESTED
    protective_measures: Optional[str] = None
    expiry_date: Optional[date] = None

class ProtectionCreate(ProtectionBase):
    pass

class ProtectionUpdate(BaseModel):
    assigned_officer_id: Optional[int] = None
    threat_level: Optional[ProtectionThreatLevel] = None
    threat_source: Optional[str] = None
    threat_nature: Optional[str] = None
    protection_status: Optional[ProtectionStatus] = None
    protective_measures: Optional[str] = None
    decision_date: Optional[datetime] = None
    decision_notes: Optional[str] = None
    expiry_date: Optional[date] = None

class ProtectionOut(ProtectionBase):
    id: int
    requested_at: datetime
    decision_date: Optional[datetime] = None
    decision_notes: Optional[str] = None
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
