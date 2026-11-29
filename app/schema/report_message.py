from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict
from app.model.enums import SenderType

class ReportMessageBase(BaseModel):
    report_id: int
    sender_type: SenderType
    sender_user_id: Optional[int] = None
    message_text: str

class ReportMessageCreate(ReportMessageBase):
    pass

class ReportMessageUpdate(BaseModel):
    message_text: Optional[str] = None
    is_read: Optional[bool] = None
    read_at: Optional[datetime] = None

class ReportMessageOut(ReportMessageBase):
    id: int
    is_read: bool
    read_at: Optional[datetime] = None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
