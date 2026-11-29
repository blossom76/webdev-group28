from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schema.case_note import CaseNoteCreate, CaseNoteUpdate, CaseNoteOut
from app.schema.common import PaginatedResponse, DeleteResponse
from app.controller.case_note_controller import case_note_controller

router = APIRouter(prefix="/case-notes", tags=["Case Notes"])

@router.post("", response_model=CaseNoteOut, status_code=status.HTTP_201_CREATED)
def create_case_note(obj_in: CaseNoteCreate, db: Session = Depends(get_db)):
    """Create an internal confidential case note or witness interview record."""
    return case_note_controller.create(db, obj_in)

@router.get("", response_model=PaginatedResponse[CaseNoteOut])
def get_case_notes_paginated(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    search: Optional[str] = Query(None),
    db: Session = Depends(get_db)
):
    """Get paginated case notes."""
    return case_note_controller.get_paginated(
        db, page=page, page_size=page_size, search=search
    )

@router.get("/realtime-search", response_model=List[CaseNoteOut])
def realtime_search_case_notes(
    q: str = Query(..., min_length=1),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """Real-time search across case notes, witness names, and subjects."""
    return case_note_controller.search_realtime(db, query_str=q, limit=limit)

@router.get("/by-case/{case_id}", response_model=List[CaseNoteOut])
def get_notes_for_case(case_id: int, db: Session = Depends(get_db)):
    """Retrieve all confidential notes and interviews for a case."""
    return case_note_controller.get_notes_for_case(db, case_id)

@router.get("/{id}", response_model=CaseNoteOut)
def get_case_note_by_id(id: int, db: Session = Depends(get_db)):
    """Retrieve case note by ID."""
    return case_note_controller.get_by_id(db, id)

@router.put("/{id}", response_model=CaseNoteOut)
def update_case_note(
    id: int, obj_in: CaseNoteUpdate, db: Session = Depends(get_db)
):
    """Update case note."""
    return case_note_controller.update(db, id, obj_in)

@router.delete("/{id}", response_model=DeleteResponse)
def delete_case_note(id: int, db: Session = Depends(get_db)):
    """Delete case note by ID."""
    return case_note_controller.delete(db, id)

@router.delete("", response_model=DeleteResponse)
def delete_all_case_notes(db: Session = Depends(get_db)):
    """Delete all case notes."""
    return case_note_controller.delete_all(db)
