from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schema.case import CaseCreate, CaseUpdate, CaseOut
from app.schema.common import PaginatedResponse, DeleteResponse
from app.controller.case_controller import case_controller

router = APIRouter(prefix="/cases", tags=["Cases"])

@router.post("", response_model=CaseOut, status_code=status.HTTP_201_CREATED)
def open_case(obj_in: CaseCreate, db: Session = Depends(get_db)):
    """Open an official investigation case file."""
    return case_controller.create(db, obj_in)

@router.get("", response_model=PaginatedResponse[CaseOut])
def get_cases_paginated(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    search: Optional[str] = Query(None, description="Search across case number, title, synopsis, findings"),
    db: Session = Depends(get_db)
):
    """Get paginated cases with multi-field search."""
    return case_controller.get_paginated(db, page=page, page_size=page_size, search=search)

@router.get("/realtime-search", response_model=List[CaseOut])
def realtime_search_cases(
    q: str = Query(..., min_length=1),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """Real-time instant search across investigation cases."""
    return case_controller.search_realtime(db, query_str=q, limit=limit)

@router.get("/number/{case_number}", response_model=CaseOut)
def get_case_by_number(case_number: str, db: Session = Depends(get_db)):
    """Retrieve case by official case number (e.g. CASE-2026-0042)."""
    return case_controller.get_by_case_number(db, case_number)

@router.post("/{id}/close", response_model=CaseOut)
def close_case(
    id: int,
    findings: str = Query(..., description="Summary of final investigation findings"),
    corrective_actions: Optional[str] = Query(None, description="Recommended systemic/disciplinary actions"),
    db: Session = Depends(get_db)
):
    """Officially conclude and close a case file."""
    return case_controller.close_case(db, id, findings=findings, actions=corrective_actions)

@router.get("/{id}", response_model=CaseOut)
def get_case_by_id(id: int, db: Session = Depends(get_db)):
    """Retrieve case by ID."""
    return case_controller.get_by_id(db, id)

@router.put("/{id}", response_model=CaseOut)
def update_case(id: int, obj_in: CaseUpdate, db: Session = Depends(get_db)):
    """Update case status, synopsis, or milestones."""
    return case_controller.update(db, id, obj_in)

@router.delete("/{id}", response_model=DeleteResponse)
def delete_case(id: int, db: Session = Depends(get_db)):
    """Delete case file by ID."""
    return case_controller.delete(db, id)

@router.delete("", response_model=DeleteResponse)
def delete_all_cases(db: Session = Depends(get_db)):
    """Delete all case files."""
    return case_controller.delete_all(db)
