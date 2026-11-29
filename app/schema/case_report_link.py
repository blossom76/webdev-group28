from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict

class CaseReportLinkBase(BaseModel):
    case_id: int
    report_id: int
    linked_by_id: Optional[int] = None
    link_rationale: Optional[str] = None

class CaseReportLinkCreate(CaseReportLinkBase):
    pass

class CaseReportLinkUpdate(BaseModel):
    link_rationale: Optional[str] = None

class CaseReportLinkOut(CaseReportLinkBase):
    id: int
    linked_at: datetime

    model_config = ConfigDict(from_attributes=True)
