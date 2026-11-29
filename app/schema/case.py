from datetime import datetime, date
from typing import Optional
from pydantic import BaseModel, ConfigDict
from app.model.enums import CaseStage, CasePriority, CaseOutcome

class CaseBase(BaseModel):
    title: str
    synopsis: str
    stage: CaseStage = CaseStage.INTAKE_EVALUATION
    priority: CasePriority = CasePriority.MEDIUM
    outcome: Optional[CaseOutcome] = None
    lead_investigator_id: Optional[int] = None
    case_manager_id: Optional[int] = None
    target_agency_id: Optional[int] = None
    primary_report_id: Optional[int] = None
    target_completion_date: Optional[date] = None
    findings_summary: Optional[str] = None
    corrective_actions: Optional[str] = None
    is_confidential: bool = True

class CaseCreate(CaseBase):
    case_number: Optional[str] = None  # Auto-generated if omitted
    opened_date: Optional[date] = None

class CaseUpdate(BaseModel):
    title: Optional[str] = None
    synopsis: Optional[str] = None
    stage: Optional[CaseStage] = None
    priority: Optional[CasePriority] = None
    outcome: Optional[CaseOutcome] = None
    lead_investigator_id: Optional[int] = None
    case_manager_id: Optional[int] = None
    target_agency_id: Optional[int] = None
    primary_report_id: Optional[int] = None
    target_completion_date: Optional[date] = None
    closed_date: Optional[date] = None
    findings_summary: Optional[str] = None
    corrective_actions: Optional[str] = None
    is_confidential: Optional[bool] = None

class CaseOut(CaseBase):
    id: int
    case_number: str
    opened_date: date
    closed_date: Optional[date] = None
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
