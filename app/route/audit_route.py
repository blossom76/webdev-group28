from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schema.audit import AuditCreate, AuditUpdate, AuditOut
from app.schema.common import PaginatedResponse, DeleteResponse
from app.controller.audit_controller import audit_controller

router = APIRouter(prefix="/audit-logs", tags=["Audit & Compliance"])

@router.post("", response_model=AuditOut, status_code=status.HTTP_201_CREATED)
def record_audit_entry(obj_in: AuditCreate, db: Session = Depends(get_db)):
    """Record an audit trail event for statutory compliance."""
    return audit_controller.create(db, obj_in)

@router.get("", response_model=PaginatedResponse[AuditOut])
def get_audit_logs_paginated(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    search: Optional[str] = Query(None),
    db: Session = Depends(get_db)
):
    """Get paginated system audit logs."""
    return audit_controller.get_paginated(
        db, page=page, page_size=page_size, search=search
    )

@router.get("/realtime-search", response_model=List[AuditOut])
def realtime_search_audit_logs(
    q: str = Query(..., min_length=1),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """Real-time search across audit logs, actor identities, and change payloads."""
    return audit_controller.search_realtime(db, query_str=q, limit=limit)

@router.get("/by-entity", response_model=List[AuditOut])
def get_audit_for_entity(
    entity_name: str = Query(..., description="e.g. Report, CaseFile, WhistleblowerIdentity"),
    entity_id: int = Query(...),
    db: Session = Depends(get_db)
):
    """Retrieve full audit history for a specific business entity."""
    return audit_controller.get_by_entity(db, entity_name, entity_id)

@router.get("/{id}", response_model=AuditOut)
def get_audit_log_by_id(id: int, db: Session = Depends(get_db)):
    """Retrieve single audit entry by ID."""
    return audit_controller.get_by_id(db, id)

@router.put("/{id}", response_model=AuditOut)
def update_audit_log(
    id: int, obj_in: AuditUpdate, db: Session = Depends(get_db)
):
    """Update audit entry."""
    return audit_controller.update(db, id, obj_in)

@router.delete("/{id}", response_model=DeleteResponse)
def delete_audit_log(id: int, db: Session = Depends(get_db)):
    """Delete audit entry by ID."""
    return audit_controller.delete(db, id)

@router.delete("", response_model=DeleteResponse)
def delete_all_audit_logs(db: Session = Depends(get_db)):
    """Delete all audit logs."""
    return audit_controller.delete_all(db)
