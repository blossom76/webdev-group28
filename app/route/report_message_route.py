from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schema.report_message import (
    ReportMessageCreate, ReportMessageUpdate, ReportMessageOut
)
from app.schema.common import PaginatedResponse, DeleteResponse
from app.controller.report_message_controller import report_message_controller

router = APIRouter(prefix="/report-messages", tags=["Report Messages"])

@router.post("", response_model=ReportMessageOut, status_code=status.HTTP_201_CREATED)
def send_message(obj_in: ReportMessageCreate, db: Session = Depends(get_db)):
    """Send two-way message between whistleblower and case officers."""
    return report_message_controller.create(db, obj_in)

@router.get("", response_model=PaginatedResponse[ReportMessageOut])
def get_messages_paginated(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    search: Optional[str] = Query(None),
    db: Session = Depends(get_db)
):
    """Get paginated report messages."""
    return report_message_controller.get_paginated(
        db, page=page, page_size=page_size, search=search
    )

@router.get("/realtime-search", response_model=List[ReportMessageOut])
def realtime_search_messages(
    q: str = Query(..., min_length=1),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """Real-time search message contents."""
    return report_message_controller.search_realtime(db, query_str=q, limit=limit)

@router.get("/by-report/{report_id}", response_model=List[ReportMessageOut])
def get_messages_for_report(report_id: int, db: Session = Depends(get_db)):
    """Retrieve full chronological message thread for a report."""
    return report_message_controller.get_by_report_id(db, report_id)

@router.put("/{id}/mark-read", response_model=ReportMessageOut)
def mark_message_as_read(id: int, db: Session = Depends(get_db)):
    """Mark a message as read."""
    return report_message_controller.mark_as_read(db, id)

@router.get("/{id}", response_model=ReportMessageOut)
def get_message_by_id(id: int, db: Session = Depends(get_db)):
    """Retrieve single message by ID."""
    return report_message_controller.get_by_id(db, id)

@router.put("/{id}", response_model=ReportMessageOut)
def update_message(
    id: int, obj_in: ReportMessageUpdate, db: Session = Depends(get_db)
):
    """Update message details."""
    return report_message_controller.update(db, id, obj_in)

@router.delete("/{id}", response_model=DeleteResponse)
def delete_message(id: int, db: Session = Depends(get_db)):
    """Delete message by ID."""
    return report_message_controller.delete(db, id)

@router.delete("", response_model=DeleteResponse)
def delete_all_messages(db: Session = Depends(get_db)):
    """Delete all messages."""
    return report_message_controller.delete_all(db)
