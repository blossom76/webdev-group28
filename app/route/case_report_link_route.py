from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schema.case_report_link import (
    CaseReportLinkCreate, CaseReportLinkUpdate, CaseReportLinkOut
)
from app.schema.common import PaginatedResponse, DeleteResponse
from app.controller.case_report_link_controller import case_report_link_controller

router = APIRouter(prefix="/case-report-links", tags=["Case Report Links"])

@router.post("", response_model=CaseReportLinkOut, status_code=status.HTTP_201_CREATED)
def link_report_to_case(obj_in: CaseReportLinkCreate, db: Session = Depends(get_db)):
    """Consolidate a whistleblower report into an investigation case."""
    return case_report_link_controller.create(db, obj_in)

@router.get("", response_model=PaginatedResponse[CaseReportLinkOut])
def get_links_paginated(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    search: Optional[str] = Query(None),
    db: Session = Depends(get_db)
):
    """Get paginated case-report links."""
    return case_report_link_controller.get_paginated(
        db, page=page, page_size=page_size, search=search
    )

@router.get("/realtime-search", response_model=List[CaseReportLinkOut])
def realtime_search_links(
    q: str = Query(..., min_length=1),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """Real-time search across link rationales."""
    return case_report_link_controller.search_realtime(db, query_str=q, limit=limit)

@router.get("/by-case/{case_id}", response_model=List[CaseReportLinkOut])
def get_links_for_case(case_id: int, db: Session = Depends(get_db)):
    """Retrieve all reports aggregated under a specific case."""
    return case_report_link_controller.get_links_for_case(db, case_id)

@router.get("/{id}", response_model=CaseReportLinkOut)
def get_link_by_id(id: int, db: Session = Depends(get_db)):
    """Retrieve case-report link by ID."""
    return case_report_link_controller.get_by_id(db, id)

@router.put("/{id}", response_model=CaseReportLinkOut)
def update_link(
    id: int, obj_in: CaseReportLinkUpdate, db: Session = Depends(get_db)
):
    """Update link rationale."""
    return case_report_link_controller.update(db, id, obj_in)

@router.delete("/{id}", response_model=DeleteResponse)
def delete_link(id: int, db: Session = Depends(get_db)):
    """Unlink report from case."""
    return case_report_link_controller.delete(db, id)

@router.delete("", response_model=DeleteResponse)
def delete_all_links(db: Session = Depends(get_db)):
    """Delete all case-report links."""
    return case_report_link_controller.delete_all(db)
