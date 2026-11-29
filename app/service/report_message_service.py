from datetime import datetime
from typing import List, Optional
from sqlalchemy.orm import Session
from app.model.report import ReportMessage
from app.schema.report_message import ReportMessageCreate, ReportMessageUpdate
from app.service.base import BaseService

class ReportMessageService(
    BaseService[ReportMessage, ReportMessageCreate, ReportMessageUpdate]
):
    def __init__(self):
        super().__init__(
            model=ReportMessage,
            search_fields=[ReportMessage.message_text]
        )

    def get_by_report_id(self, db: Session, report_id: int) -> List[ReportMessage]:
        return db.query(ReportMessage).filter(
            ReportMessage.report_id == report_id
        ).order_by(ReportMessage.created_at.asc()).all()

    def mark_as_read(self, db: Session, message_id: int) -> Optional[ReportMessage]:
        msg = self.get_by_id(db, message_id)
        if msg and not msg.is_read:
            msg.is_read = True
            msg.read_at = datetime.utcnow()
            db.commit()
            db.refresh(msg)
        return msg

report_message_service = ReportMessageService()
