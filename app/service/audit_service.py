from typing import List, Optional
from sqlalchemy.orm import Session
from app.model.audit import AuditLog
from app.schema.audit import AuditCreate, AuditUpdate
from app.service.base import BaseService

class AuditService(BaseService[AuditLog, AuditCreate, AuditUpdate]):
    def __init__(self):
        super().__init__(
            model=AuditLog,
            search_fields=[
                AuditLog.entity_name,
                AuditLog.actor_identity,
                AuditLog.user_agent,
                AuditLog.changes_payload
            ]
        )

    def get_by_entity(self, db: Session, entity_name: str, entity_id: int) -> List[AuditLog]:
        return db.query(AuditLog).filter(
            AuditLog.entity_name == entity_name,
            AuditLog.entity_id == entity_id
        ).order_by(AuditLog.timestamp.desc()).all()

audit_service = AuditService()
