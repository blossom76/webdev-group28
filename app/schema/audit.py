from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict
from app.model.enums import AuditActionType

class AuditBase(BaseModel):
    entity_name: str
    entity_id: int
    action: AuditActionType
    actor_user_id: Optional[int] = None
    actor_identity: Optional[str] = None
    client_ip_hash: Optional[str] = None
    user_agent: Optional[str] = None
    changes_payload: Optional[str] = None

class AuditCreate(AuditBase):
    pass

class AuditUpdate(BaseModel):
    # Audits are generally immutable, but schema exists for uniform interface
    changes_payload: Optional[str] = None

class AuditOut(AuditBase):
    id: int
    timestamp: datetime

    model_config = ConfigDict(from_attributes=True)
