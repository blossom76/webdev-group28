from typing import List
from sqlalchemy.orm import Session
from app.model.case import CaseNote
from app.schema.case_note import CaseNoteCreate, CaseNoteUpdate
from app.service.base import BaseService

class CaseNoteService(BaseService[CaseNote, CaseNoteCreate, CaseNoteUpdate]):
    def __init__(self):
        super().__init__(
            model=CaseNote,
            search_fields=[
                CaseNote.subject,
                CaseNote.body,
                CaseNote.note_type,
                CaseNote.interviewee_name
            ]
        )

    def get_notes_for_case(self, db: Session, case_id: int) -> List[CaseNote]:
        return db.query(CaseNote).filter(
            CaseNote.case_id == case_id
        ).order_by(CaseNote.created_at.desc()).all()

case_note_service = CaseNoteService()
