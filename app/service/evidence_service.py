from typing import List, Optional
from sqlalchemy.orm import Session
from app.model.evidence import EvidenceAttachment
from app.schema.evidence import EvidenceCreate, EvidenceUpdate
from app.service.base import BaseService

class EvidenceService(BaseService[EvidenceAttachment, EvidenceCreate, EvidenceUpdate]):
    def __init__(self):
        super().__init__(
            model=EvidenceAttachment,
            search_fields=[
                EvidenceAttachment.title,
                EvidenceAttachment.file_name,
                EvidenceAttachment.description,
                EvidenceAttachment.sha256_hash,
                EvidenceAttachment.chain_of_custody_log
            ]
        )

    def get_by_sha256(self, db: Session, sha256_hash: str) -> Optional[EvidenceAttachment]:
        return db.query(EvidenceAttachment).filter(
            EvidenceAttachment.sha256_hash == sha256_hash
        ).first()

    def get_evidence_for_report(self, db: Session, report_id: int) -> List[EvidenceAttachment]:
        return db.query(EvidenceAttachment).filter(
            EvidenceAttachment.report_id == report_id
        ).all()

    def get_evidence_for_case(self, db: Session, case_id: int) -> List[EvidenceAttachment]:
        return db.query(EvidenceAttachment).filter(
            EvidenceAttachment.case_id == case_id
        ).all()

evidence_service = EvidenceService()
