import uuid
from datetime import datetime, date
from typing import Optional, Dict, Any, Union
from sqlalchemy.orm import Session
from app.model.case import CaseFile
from app.model.enums import CaseStage
from app.schema.case import CaseCreate, CaseUpdate
from app.service.base import BaseService

class CaseService(BaseService[CaseFile, CaseCreate, CaseUpdate]):
    def __init__(self):
        super().__init__(
            model=CaseFile,
            search_fields=[
                CaseFile.case_number,
                CaseFile.title,
                CaseFile.synopsis,
                CaseFile.findings_summary,
                CaseFile.corrective_actions
            ]
        )

    def generate_case_number(self) -> str:
        year = datetime.utcnow().year
        suffix = uuid.uuid4().hex[:6].upper()
        return f"CASE-{year}-{suffix}"

    def get_by_case_number(self, db: Session, case_number: str) -> Optional[CaseFile]:
        return db.query(CaseFile).filter(CaseFile.case_number == case_number).first()

    def create(self, db: Session, obj_in: Union[CaseCreate, Dict[str, Any]]) -> CaseFile:
        data = obj_in.model_dump() if isinstance(obj_in, CaseCreate) else obj_in.copy()
        
        if not data.get("case_number"):
            data["case_number"] = self.generate_case_number()

        if not data.get("opened_date"):
            data["opened_date"] = datetime.utcnow().date()

        db_case = CaseFile(**data)
        db.add(db_case)
        db.commit()
        db.refresh(db_case)
        return db_case

    def close_case(self, db: Session, case_id: int, findings: str, actions: Optional[str] = None) -> Optional[CaseFile]:
        db_case = self.get_by_id(db, case_id)
        if not db_case:
            return None
        db_case.stage = CaseStage.CLOSED_SUBSTANTIATED
        db_case.closed_date = datetime.utcnow().date()
        db_case.findings_summary = findings
        if actions:
            db_case.corrective_actions = actions
        db.commit()
        db.refresh(db_case)
        return db_case

case_service = CaseService()
