from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schema.protection import ProtectionCreate, ProtectionUpdate, ProtectionOut
from app.schema.common import PaginatedResponse, DeleteResponse
from app.controller.protection_controller import protection_controller

router = APIRouter(prefix="/protection-requests", tags=["Whistleblower Protection"])

@router.post("", response_model=ProtectionOut, status_code=status.HTTP_201_CREATED)
def submit_protection_request(obj_in: ProtectionCreate, db: Session = Depends(get_db)):
    """Request statutory anti-retaliation and witness security protection."""
    return protection_controller.create(db, obj_in)

@router.get("", response_model=PaginatedResponse[ProtectionOut])
def get_protection_requests_paginated(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    search: Optional[str] = Query(None),
    db: Session = Depends(get_db)
):
    """Get paginated protection requests."""
    return protection_controller.get_paginated(
        db, page=page, page_size=page_size, search=search
    )

@router.get("/realtime-search", response_model=List[ProtectionOut])
def realtime_search_protection_requests(
    q: str = Query(..., min_length=1),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """Real-time search across threat sources, nature, and protective measures."""
    return protection_controller.search_realtime(db, query_str=q, limit=limit)

@router.get("/by-report/{report_id}", response_model=List[ProtectionOut])
def get_protection_by_report(report_id: int, db: Session = Depends(get_db)):
    """Retrieve all protection requests filed under a report."""
    return protection_controller.get_by_report(db, report_id)

@router.post("/{id}/grant", response_model=ProtectionOut)
def grant_protection(
    id: int,
    measures: str = Query(..., description="Protective measures granted"),
    notes: Optional[str] = Query(None),
    db: Session = Depends(get_db)
):
    """Officially grant protective measures (e.g. identity seal, safe transfer, court injunction)."""
    return protection_controller.grant_protection(db, id, measures=measures, notes=notes)

@router.get("/{id}", response_model=ProtectionOut)
def get_protection_request_by_id(id: int, db: Session = Depends(get_db)):
    """Retrieve protection request by ID."""
    return protection_controller.get_by_id(db, id)

@router.put("/{id}", response_model=ProtectionOut)
def update_protection_request(
    id: int, obj_in: ProtectionUpdate, db: Session = Depends(get_db)
):
    """Update protection status, threat evaluation, or expiry date."""
    return protection_controller.update(db, id, obj_in)

@router.delete("/{id}", response_model=DeleteResponse)
def delete_protection_request(id: int, db: Session = Depends(get_db)):
    """Delete protection request by ID."""
    return protection_controller.delete(db, id)

@router.delete("", response_model=DeleteResponse)
def delete_all_protection_requests(db: Session = Depends(get_db)):
    """Delete all protection requests."""
    return protection_controller.delete_all(db)
