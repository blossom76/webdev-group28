from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schema.whistleblower_identity import (
    WhistleblowerIdentityCreate, WhistleblowerIdentityUpdate, WhistleblowerIdentityOut
)
from app.schema.common import PaginatedResponse, DeleteResponse
from app.controller.whistleblower_identity_controller import (
    whistleblower_identity_controller
)

router = APIRouter(prefix="/whistleblower-identities", tags=["Whistleblower Identities"])

@router.post("", response_model=WhistleblowerIdentityOut, status_code=status.HTTP_201_CREATED)
def create_identity(obj_in: WhistleblowerIdentityCreate, db: Session = Depends(get_db)):
    """Attach confidential whistleblower identity record."""
    return whistleblower_identity_controller.create(db, obj_in)

@router.get("", response_model=PaginatedResponse[WhistleblowerIdentityOut])
def get_identities_paginated(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    search: Optional[str] = Query(None),
    db: Session = Depends(get_db)
):
    """Get paginated whistleblower identities (restricted officer access)."""
    return whistleblower_identity_controller.get_paginated(
        db, page=page, page_size=page_size, search=search
    )

@router.get("/realtime-search", response_model=List[WhistleblowerIdentityOut])
def realtime_search_identities(
    q: str = Query(..., min_length=1),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """Real-time search across identity profiles."""
    return whistleblower_identity_controller.search_realtime(db, query_str=q, limit=limit)

@router.get("/by-report/{report_id}", response_model=WhistleblowerIdentityOut)
def get_identity_by_report(report_id: int, db: Session = Depends(get_db)):
    """Retrieve confidential identity linked to a specific report."""
    return whistleblower_identity_controller.get_by_report_id(db, report_id)

@router.get("/{id}", response_model=WhistleblowerIdentityOut)
def get_identity_by_id(id: int, db: Session = Depends(get_db)):
    """Retrieve identity record by ID."""
    return whistleblower_identity_controller.get_by_id(db, id)

@router.put("/{id}", response_model=WhistleblowerIdentityOut)
def update_identity(
    id: int, obj_in: WhistleblowerIdentityUpdate, db: Session = Depends(get_db)
):
    """Update identity details."""
    return whistleblower_identity_controller.update(db, id, obj_in)

@router.delete("/{id}", response_model=DeleteResponse)
def delete_identity(id: int, db: Session = Depends(get_db)):
    """Delete identity record by ID."""
    return whistleblower_identity_controller.delete(db, id)

@router.delete("", response_model=DeleteResponse)
def delete_all_identities(db: Session = Depends(get_db)):
    """Delete all identity records."""
    return whistleblower_identity_controller.delete_all(db)
