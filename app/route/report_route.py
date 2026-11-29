from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schema.report import ReportCreate, ReportUpdate, ReportOut
from app.schema.common import PaginatedResponse, DeleteResponse
from app.controller.report_controller import report_controller

router = APIRouter(prefix="/reports", tags=["Reports"])

@router.post("", response_model=ReportOut, status_code=status.HTTP_201_CREATED)
def submit_report(obj_in: ReportCreate, db: Session = Depends(get_db)):
    """Submit a new whistleblower report / disclosure."""
    return report_controller.create(db, obj_in)

@router.get("", response_model=PaginatedResponse[ReportOut])
def get_reports_paginated(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    search: Optional[str] = Query(None, description="Search across title, description, location, accused parties"),
    db: Session = Depends(get_db)
):
    """Get paginated reports with multi-field search."""
    return report_controller.get_paginated(db, page=page, page_size=page_size, search=search)

@router.get("/realtime-search", response_model=List[ReportOut])
def realtime_search_reports(
    q: str = Query(..., min_length=1),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """Real-time instant search across reports."""
    return report_controller.search_realtime(db, query_str=q, limit=limit)

@router.get("/tracking/{tracking_number}", response_model=ReportOut)
def get_report_by_tracking_number(tracking_number: str, db: Session = Depends(get_db)):
    """Look up report by its public tracking number (e.g. REP-2026-X8F9Z2)."""
    return report_controller.get_by_tracking_number(db, tracking_number)

@router.post("/verify-access", response_model=ReportOut)
def verify_whistleblower_access(
    tracking_number: str = Query(...),
    access_key: str = Query(...),
    db: Session = Depends(get_db)
):
    """Verify anonymous access using tracking number and private access key."""
    return report_controller.verify_anonymous_access(db, tracking_number, access_key)

@router.get("/{id}", response_model=ReportOut)
def get_report_by_id(id: int, db: Session = Depends(get_db)):
    """Retrieve report by internal ID."""
    return report_controller.get_by_id(db, id)

@router.put("/{id}", response_model=ReportOut)
def update_report(id: int, obj_in: ReportUpdate, db: Session = Depends(get_db)):
    """Update report details or triage assessment."""
    return report_controller.update(db, id, obj_in)

@router.delete("/{id}", response_model=DeleteResponse)
def delete_report(id: int, db: Session = Depends(get_db)):
    """Delete report by ID."""
    return report_controller.delete(db, id)

@router.delete("", response_model=DeleteResponse)
def delete_all_reports(db: Session = Depends(get_db)):
    """Delete all reports."""
    return report_controller.delete_all(db)
