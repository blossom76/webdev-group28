from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schema.department import DepartmentCreate, DepartmentUpdate, DepartmentOut
from app.schema.common import PaginatedResponse, DeleteResponse
from app.controller.department_controller import department_controller

router = APIRouter(prefix="/departments", tags=["Departments"])

@router.post("", response_model=DepartmentOut, status_code=status.HTTP_201_CREATED)
def create_department(obj_in: DepartmentCreate, db: Session = Depends(get_db)):
    """Create a new department."""
    return department_controller.create(db, obj_in)

@router.get("", response_model=PaginatedResponse[DepartmentOut])
def get_departments_paginated(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    search: Optional[str] = Query(None),
    db: Session = Depends(get_db)
):
    """Get paginated departments with optional search."""
    return department_controller.get_paginated(db, page=page, page_size=page_size, search=search)

@router.get("/realtime-search", response_model=List[DepartmentOut])
def realtime_search_departments(
    q: str = Query(..., min_length=1),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """Real-time search across departments."""
    return department_controller.search_realtime(db, query_str=q, limit=limit)

@router.get("/by-agency/{agency_id}", response_model=List[DepartmentOut])
def get_departments_by_agency(agency_id: int, db: Session = Depends(get_db)):
    """Retrieve all departments under a specific agency."""
    return department_controller.get_by_agency(db, agency_id)

@router.get("/{id}", response_model=DepartmentOut)
def get_department_by_id(id: int, db: Session = Depends(get_db)):
    """Retrieve department by ID."""
    return department_controller.get_by_id(db, id)

@router.put("/{id}", response_model=DepartmentOut)
def update_department(id: int, obj_in: DepartmentUpdate, db: Session = Depends(get_db)):
    """Update department by ID."""
    return department_controller.update(db, id, obj_in)

@router.delete("/{id}", response_model=DeleteResponse)
def delete_department(id: int, db: Session = Depends(get_db)):
    """Delete department by ID."""
    return department_controller.delete(db, id)

@router.delete("", response_model=DeleteResponse)
def delete_all_departments(db: Session = Depends(get_db)):
    """Delete all departments."""
    return department_controller.delete_all(db)
