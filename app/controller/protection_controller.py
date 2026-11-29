from typing import List, Optional
from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.model.protection import ProtectionRequest
from app.schema.protection import ProtectionCreate, ProtectionUpdate, ProtectionOut
from app.service.protection_service import protection_service
from app.controller.base import BaseController

class ProtectionController(
    BaseController[ProtectionRequest, ProtectionCreate, ProtectionUpdate, ProtectionOut]
):
    def __init__(self):
        super().__init__(
            service=protection_service,
            out_schema=ProtectionOut,
            entity_name="ProtectionRequest"
        )

    def get_by_report(self, db: Session, report_id: int) -> List[ProtectionOut]:
        items = protection_service.get_requests_for_report(db, report_id)
        return [ProtectionOut.model_validate(i) for i in items]

    def grant_protection(
        self, db: Session, request_id: int, measures: str, notes: Optional[str] = None
    ) -> ProtectionOut:
        granted = protection_service.grant_protection(
            db, request_id, measures=measures, notes=notes
        )
        if not granted:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Protection request with id {request_id} not found"
            )
        return ProtectionOut.model_validate(granted)

protection_controller = ProtectionController()
