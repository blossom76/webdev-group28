from typing import List
from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.model.report import ReportMessage
from app.schema.report_message import (
    ReportMessageCreate, ReportMessageUpdate, ReportMessageOut
)
from app.service.report_message_service import report_message_service
from app.controller.base import BaseController

class ReportMessageController(
    BaseController[
        ReportMessage,
        ReportMessageCreate,
        ReportMessageUpdate,
        ReportMessageOut
    ]
):
    def __init__(self):
        super().__init__(
            service=report_message_service,
            out_schema=ReportMessageOut,
            entity_name="ReportMessage"
        )

    def get_by_report_id(self, db: Session, report_id: int) -> List[ReportMessageOut]:
        items = report_message_service.get_by_report_id(db, report_id)
        return [ReportMessageOut.model_validate(i) for i in items]

    def mark_as_read(self, db: Session, message_id: int) -> ReportMessageOut:
        msg = report_message_service.mark_as_read(db, message_id)
        if not msg:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Message with id {message_id} not found"
            )
        return ReportMessageOut.model_validate(msg)

report_message_controller = ReportMessageController()
