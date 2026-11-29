from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict
from app.model.enums import EvidenceCategory

class EvidenceBase(BaseModel):
    report_id: Optional[int] = None
    case_id: Optional[int] = None
    title: str
    file_name: str
    file_path: str
    file_size_bytes: int
    mime_type: str
    sha256_hash: str
    category: EvidenceCategory = EvidenceCategory.DOCUMENT_CONTRACT
    description: Optional[str] = None
    uploaded_by_user_id: Optional[int] = None
    is_uploaded_by_whistleblower: bool = False
    is_confidential: bool = True
    is_redacted: bool = False
    redacted_file_path: Optional[str] = None
    chain_of_custody_log: Optional[str] = None

class EvidenceCreate(EvidenceBase):
    pass

class EvidenceUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    category: Optional[EvidenceCategory] = None
    is_confidential: Optional[bool] = None
    is_redacted: Optional[bool] = None
    redacted_file_path: Optional[str] = None
    chain_of_custody_log: Optional[str] = None

class EvidenceOut(EvidenceBase):
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
