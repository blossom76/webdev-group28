from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict

class AgencyBase(BaseModel):
    code: str
    name: str
    sector: str = "Public Sector"
    description: Optional[str] = None
    contact_email: Optional[str] = None
    contact_phone: Optional[str] = None
    jurisdiction_region: Optional[str] = None
    is_active: bool = True

class AgencyCreate(AgencyBase):
    pass

class AgencyUpdate(BaseModel):
    code: Optional[str] = None
    name: Optional[str] = None
    sector: Optional[str] = None
    description: Optional[str] = None
    contact_email: Optional[str] = None
    contact_phone: Optional[str] = None
    jurisdiction_region: Optional[str] = None
    is_active: Optional[bool] = None

class AgencyOut(AgencyBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
