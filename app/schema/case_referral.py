from datetime import datetime, date
from typing import Optional
from pydantic import BaseModel, ConfigDict

class CaseReferralBase(BaseModel):
    case_id: int
    referred_by_id: int
    recipient_agency: str
    external_reference_code: Optional[str] = None
    referral_date: Optional[date] = None
    justification: str
    current_status: str = "TRANSMITTED"
    status_update_notes: Optional[str] = None

class CaseReferralCreate(CaseReferralBase):
    pass

class CaseReferralUpdate(BaseModel):
    recipient_agency: Optional[str] = None
    external_reference_code: Optional[str] = None
    referral_date: Optional[date] = None
    justification: Optional[str] = None
    current_status: Optional[str] = None
    status_update_notes: Optional[str] = None

class CaseReferralOut(CaseReferralBase):
    id: int
    referral_date: date
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
