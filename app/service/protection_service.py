from datetime import datetime
from typing import List, Optional
from sqlalchemy.orm import Session
from app.model.protection import ProtectionRequest
from app.model.enums import ProtectionStatus
from app.schema.protection import ProtectionCreate, ProtectionUpdate
from app.service.base import BaseService

class ProtectionService(
    BaseService[ProtectionRequest, ProtectionCreate, ProtectionUpdate]
):
    def __init__(self):
        super().__init__(
            model=ProtectionRequest,
            search_fields=[
                ProtectionRequest.threat_source,
                ProtectionRequest.threat_nature,
                ProtectionRequest.protective_measures,
                ProtectionRequest.decision_notes
            ]
        )

    def get_requests_for_report(self, db: Session, report_id: int) -> List[ProtectionRequest]:
        return db.query(ProtectionRequest).filter(
            ProtectionRequest.report_id == report_id
        ).all()

    def grant_protection(
        self, db: Session, request_id: int, measures: str, notes: Optional[str] = None
    ) -> Optional[ProtectionRequest]:
        req = self.get_by_id(db, request_id)
        if not req:
            return None
        req.protection_status = ProtectionStatus.GRANTED_ACTIVE
        req.protective_measures = measures
        req.decision_date = datetime.utcnow()
        if notes:
            req.decision_notes = notes
        db.commit()
        db.refresh(req)
        return req

protection_service = ProtectionService()
