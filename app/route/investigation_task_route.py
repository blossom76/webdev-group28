from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schema.investigation_task import (
    InvestigationTaskCreate, InvestigationTaskUpdate, InvestigationTaskOut
)
from app.schema.common import PaginatedResponse, DeleteResponse
from app.controller.investigation_task_controller import investigation_task_controller

router = APIRouter(prefix="/investigation-tasks", tags=["Investigation Tasks"])

@router.post("", response_model=InvestigationTaskOut, status_code=status.HTTP_201_CREATED)
def create_task(obj_in: InvestigationTaskCreate, db: Session = Depends(get_db)):
    """Create an investigation task or milestone."""
    return investigation_task_controller.create(db, obj_in)

@router.get("", response_model=PaginatedResponse[InvestigationTaskOut])
def get_tasks_paginated(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    search: Optional[str] = Query(None),
    db: Session = Depends(get_db)
):
    """Get paginated investigation tasks."""
    return investigation_task_controller.get_paginated(
        db, page=page, page_size=page_size, search=search
    )

@router.get("/realtime-search", response_model=List[InvestigationTaskOut])
def realtime_search_tasks(
    q: str = Query(..., min_length=1),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """Real-time search across investigation tasks and milestones."""
    return investigation_task_controller.search_realtime(db, query_str=q, limit=limit)

@router.get("/by-case/{case_id}", response_model=List[InvestigationTaskOut])
def get_tasks_for_case(case_id: int, db: Session = Depends(get_db)):
    """Retrieve all tasks assigned to a specific case."""
    return investigation_task_controller.get_tasks_for_case(db, case_id)

@router.put("/{id}/complete", response_model=InvestigationTaskOut)
def complete_task(
    id: int,
    summary: Optional[str] = Query(None, description="Summary of task findings"),
    db: Session = Depends(get_db)
):
    """Mark an investigation task as completed."""
    return investigation_task_controller.mark_completed(db, id, summary)

@router.get("/{id}", response_model=InvestigationTaskOut)
def get_task_by_id(id: int, db: Session = Depends(get_db)):
    """Retrieve task by ID."""
    return investigation_task_controller.get_by_id(db, id)

@router.put("/{id}", response_model=InvestigationTaskOut)
def update_task(
    id: int, obj_in: InvestigationTaskUpdate, db: Session = Depends(get_db)
):
    """Update task priority, assignee, status, or due date."""
    return investigation_task_controller.update(db, id, obj_in)

@router.delete("/{id}", response_model=DeleteResponse)
def delete_task(id: int, db: Session = Depends(get_db)):
    """Delete task by ID."""
    return investigation_task_controller.delete(db, id)

@router.delete("", response_model=DeleteResponse)
def delete_all_tasks(db: Session = Depends(get_db)):
    """Delete all investigation tasks."""
    return investigation_task_controller.delete_all(db)
