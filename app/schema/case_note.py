from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict

class CaseNoteBase(BaseModel):
    case_id: int
    author_id: int
    note_type: str = "INVESTIGATION_NOTE"
    subject: str
    body: str
    interviewee_name: Optional[str] = None
    interview_date: Optional[datetime] = None
    is_restricted: bool = False

class CaseNoteCreate(CaseNoteBase):
    pass

class CaseNoteUpdate(BaseModel):
    note_type: Optional[str] = None
    subject: Optional[str] = None
    body: Optional[str] = None
    interviewee_name: Optional[str] = None
    interview_date: Optional[datetime] = None
    is_restricted: Optional[bool] = None

class CaseNoteOut(CaseNoteBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
