from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict

class WhistleblowerIdentityBase(BaseModel):
    report_id: int
    full_name: Optional[str] = None
    identification_number: Optional[str] = None
    email: Optional[str] = None
    phone_number: Optional[str] = None
    address: Optional[str] = None
    relationship_to_agency: Optional[str] = None
    employer_name: Optional[str] = None
    is_confidentiality_agreed: bool = True

class WhistleblowerIdentityCreate(WhistleblowerIdentityBase):
    pass

class WhistleblowerIdentityUpdate(BaseModel):
    full_name: Optional[str] = None
    identification_number: Optional[str] = None
    email: Optional[str] = None
    phone_number: Optional[str] = None
    address: Optional[str] = None
    relationship_to_agency: Optional[str] = None
    employer_name: Optional[str] = None
    is_confidentiality_agreed: Optional[bool] = None

class WhistleblowerIdentityOut(WhistleblowerIdentityBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
