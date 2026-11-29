from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schema.user import UserCreate, UserUpdate, UserOut
from app.schema.common import PaginatedResponse, DeleteResponse
from app.controller.user_controller import user_controller

router = APIRouter(prefix="/users", tags=["Users"])

@router.post("", response_model=UserOut, status_code=status.HTTP_201_CREATED)
def create_user(obj_in: UserCreate, db: Session = Depends(get_db)):
    """Create a new user."""
    return user_controller.create(db, obj_in)

@router.get("", response_model=PaginatedResponse[UserOut])
def get_users_paginated(
    page: int = Query(1, ge=1, description="Page number"),
    page_size: int = Query(10, ge=1, le=100, description="Items per page"),
    search: Optional[str] = Query(None, description="Search query string"),
    db: Session = Depends(get_db)
):
    """Get paginated users with optional search."""
    return user_controller.get_paginated(db, page=page, page_size=page_size, search=search)

@router.get("/realtime-search", response_model=List[UserOut])
def realtime_search_users(
    q: str = Query(..., min_length=1, description="Live search term"),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """Real-time fast search for autocomplete and instantaneous filtering."""
    return user_controller.search_realtime(db, query_str=q, limit=limit)

@router.get("/{id}", response_model=UserOut)
def get_user_by_id(id: int, db: Session = Depends(get_db)):
    """Retrieve user by ID."""
    return user_controller.get_by_id(db, id)

@router.put("/{id}", response_model=UserOut)
def update_user(id: int, obj_in: UserUpdate, db: Session = Depends(get_db)):
    """Update user by ID."""
    return user_controller.update(db, id, obj_in)

@router.delete("/{id}", response_model=DeleteResponse)
def delete_user(id: int, db: Session = Depends(get_db)):
    """Delete a single user by ID."""
    return user_controller.delete(db, id)

@router.delete("", response_model=DeleteResponse)
def delete_all_users(db: Session = Depends(get_db)):
    """Delete all users."""
    return user_controller.delete_all(db)
