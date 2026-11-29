from datetime import datetime, date
from typing import Optional
from pydantic import BaseModel, ConfigDict
from app.model.enums import CasePriority, TaskStatus

class InvestigationTaskBase(BaseModel):
    case_id: int
    assigned_to_id: Optional[int] = None
    created_by_id: Optional[int] = None
    title: str
    description: Optional[str] = None
    priority: CasePriority = CasePriority.MEDIUM
    status: TaskStatus = TaskStatus.PENDING
    due_date: Optional[date] = None
    findings_summary: Optional[str] = None

class InvestigationTaskCreate(InvestigationTaskBase):
    pass

class InvestigationTaskUpdate(BaseModel):
    assigned_to_id: Optional[int] = None
    title: Optional[str] = None
    description: Optional[str] = None
    priority: Optional[CasePriority] = None
    status: Optional[TaskStatus] = None
    due_date: Optional[date] = None
    completed_at: Optional[datetime] = None
    findings_summary: Optional[str] = None

class InvestigationTaskOut(InvestigationTaskBase):
    id: int
    completed_at: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
