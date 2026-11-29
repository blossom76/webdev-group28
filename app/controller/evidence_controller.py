from typing import List
from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.model.evidence import EvidenceAttachment
from app.schema.evidence import EvidenceCreate, EvidenceUpdate, EvidenceOut
from app.service.evidence_service import evidence_service
from app.controller.base import BaseController

class EvidenceController(
    BaseController[EvidenceAttachment, EvidenceCreate, EvidenceUpdate, EvidenceOut]
):
    def __init__(self):
        super().__init__(
            service=evidence_service,
            out_schema=EvidenceOut,
            entity_name="EvidenceAttachment"
        )

    def get_by_sha256(self, db: Session, sha256_hash: str) -> EvidenceOut:
        ev = evidence_service.get_by_sha256(db, sha256_hash)
        if not ev:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Evidence with SHA-256 hash '{sha256_hash}' not found"
            )
        return EvidenceOut.model_validate(ev)

    def get_by_report(self, db: Session, report_id: int) -> List[EvidenceOut]:
        items = evidence_service.get_evidence_for_report(db, report_id)
        return [EvidenceOut.model_validate(i) for i in items]

    def get_by_case(self, db: Session, case_id: int) -> List[EvidenceOut]:
        items = evidence_service.get_evidence_for_case(db, case_id)
        return [EvidenceOut.model_validate(i) for i in items]

evidence_controller = EvidenceController()
