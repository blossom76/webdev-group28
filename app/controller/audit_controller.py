from typing import List
from sqlalchemy.orm import Session
from app.model.audit import AuditLog
from app.schema.audit import AuditCreate, AuditUpdate, AuditOut
from app.service.audit_service import audit_service
from app.controller.base import BaseController

class AuditController(BaseController[AuditLog, AuditCreate, AuditUpdate, AuditOut]):
    def __init__(self):
        super().__init__(
            service=audit_service,
            out_schema=AuditOut,
            entity_name="AuditLog"
        )

    def get_by_entity(self, db: Session, entity_name: str, entity_id: int) -> List[AuditOut]:
        items = audit_service.get_by_entity(db, entity_name, entity_id)
        return [AuditOut.model_validate(i) for i in items]

audit_controller = AuditController()
