from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schema.role import RoleCreate, RoleUpdate, RoleOut
from app.schema.common import PaginatedResponse, DeleteResponse
from app.controller.role_controller import role_controller

router = APIRouter(prefix="/roles", tags=["Roles"])

@router.post("", response_model=RoleOut, status_code=status.HTTP_201_CREATED)
def create_role(obj_in: RoleCreate, db: Session = Depends(get_db)):
    """Create a new role."""
    return role_controller.create(db, obj_in)

@router.get("", response_model=PaginatedResponse[RoleOut])
def get_roles_paginated(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    search: Optional[str] = Query(None),
    db: Session = Depends(get_db)
):
    """Get paginated roles with optional search."""
    return role_controller.get_paginated(db, page=page, page_size=page_size, search=search)

@router.get("/realtime-search", response_model=List[RoleOut])
def realtime_search_roles(
    q: str = Query(..., min_length=1),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """Real-time search across roles."""
    return role_controller.search_realtime(db, query_str=q, limit=limit)

@router.get("/{id}", response_model=RoleOut)
def get_role_by_id(id: int, db: Session = Depends(get_db)):
    """Retrieve role by ID."""
    return role_controller.get_by_id(db, id)

@router.put("/{id}", response_model=RoleOut)
def update_role(id: int, obj_in: RoleUpdate, db: Session = Depends(get_db)):
    """Update role by ID."""
    return role_controller.update(db, id, obj_in)

@router.delete("/{id}", response_model=DeleteResponse)
def delete_role(id: int, db: Session = Depends(get_db)):
    """Delete role by ID."""
    return role_controller.delete(db, id)

@router.delete("", response_model=DeleteResponse)
def delete_all_roles(db: Session = Depends(get_db)):
    """Delete all roles."""
    return role_controller.delete_all(db)
