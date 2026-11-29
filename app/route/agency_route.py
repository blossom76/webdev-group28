from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schema.agency import AgencyCreate, AgencyUpdate, AgencyOut
from app.schema.common import PaginatedResponse, DeleteResponse
from app.controller.agency_controller import agency_controller

router = APIRouter(prefix="/agencies", tags=["Agencies"])

@router.post("", response_model=AgencyOut, status_code=status.HTTP_201_CREATED)
def create_agency(obj_in: AgencyCreate, db: Session = Depends(get_db)):
    """Create a new agency."""
    return agency_controller.create(db, obj_in)

@router.get("", response_model=PaginatedResponse[AgencyOut])
def get_agencies_paginated(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    search: Optional[str] = Query(None),
    db: Session = Depends(get_db)
):
    """Get paginated agencies with optional search."""
    return agency_controller.get_paginated(db, page=page, page_size=page_size, search=search)

@router.get("/realtime-search", response_model=List[AgencyOut])
def realtime_search_agencies(
    q: str = Query(..., min_length=1),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """Real-time search across agencies."""
    return agency_controller.search_realtime(db, query_str=q, limit=limit)

@router.get("/{id}", response_model=AgencyOut)
def get_agency_by_id(id: int, db: Session = Depends(get_db)):
    """Retrieve agency by ID."""
    return agency_controller.get_by_id(db, id)

@router.put("/{id}", response_model=AgencyOut)
def update_agency(id: int, obj_in: AgencyUpdate, db: Session = Depends(get_db)):
    """Update agency by ID."""
    return agency_controller.update(db, id, obj_in)

@router.delete("/{id}", response_model=DeleteResponse)
def delete_agency(id: int, db: Session = Depends(get_db)):
    """Delete agency by ID."""
    return agency_controller.delete(db, id)

@router.delete("", response_model=DeleteResponse)
def delete_all_agencies(db: Session = Depends(get_db)):
    """Delete all agencies."""
    return agency_controller.delete_all(db)
