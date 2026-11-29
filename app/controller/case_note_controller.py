from typing import List
from sqlalchemy.orm import Session
from app.model.case import CaseNote
from app.schema.case_note import CaseNoteCreate, CaseNoteUpdate, CaseNoteOut
from app.service.case_note_service import case_note_service
from app.controller.base import BaseController

class CaseNoteController(
    BaseController[CaseNote, CaseNoteCreate, CaseNoteUpdate, CaseNoteOut]
):
    def __init__(self):
        super().__init__(
            service=case_note_service,
            out_schema=CaseNoteOut,
            entity_name="CaseNote"
        )

    def get_notes_for_case(self, db: Session, case_id: int) -> List[CaseNoteOut]:
        items = case_note_service.get_notes_for_case(db, case_id)
        return [CaseNoteOut.model_validate(i) for i in items]

case_note_controller = CaseNoteController()
