from typing import Optional
from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.model.case import CaseFile
from app.schema.case import CaseCreate, CaseUpdate, CaseOut
from app.service.case_service import case_service
from app.controller.base import BaseController

class CaseController(BaseController[CaseFile, CaseCreate, CaseUpdate, CaseOut]):
    def __init__(self):
        super().__init__(
            service=case_service,
            out_schema=CaseOut,
            entity_name="CaseFile"
        )

    def get_by_case_number(self, db: Session, case_number: str) -> CaseOut:
        case = case_service.get_by_case_number(db, case_number)
        if not case:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Case with number '{case_number}' not found"
            )
        return CaseOut.model_validate(case)

    def close_case(
        self, db: Session, case_id: int, findings: str, actions: Optional[str] = None
    ) -> CaseOut:
        closed = case_service.close_case(db, case_id, findings=findings, actions=actions)
        if not closed:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Case with id {case_id} not found"
            )
        return CaseOut.model_validate(closed)

case_controller = CaseController()
