from datetime import datetime
from typing import List, Optional
from sqlalchemy.orm import Session
from app.model.case import InvestigationTask
from app.model.enums import TaskStatus
from app.schema.investigation_task import (
    InvestigationTaskCreate, InvestigationTaskUpdate
)
from app.service.base import BaseService

class InvestigationTaskService(
    BaseService[InvestigationTask, InvestigationTaskCreate, InvestigationTaskUpdate]
):
    def __init__(self):
        super().__init__(
            model=InvestigationTask,
            search_fields=[
                InvestigationTask.title,
                InvestigationTask.description,
                InvestigationTask.findings_summary
            ]
        )

    def get_tasks_for_case(self, db: Session, case_id: int) -> List[InvestigationTask]:
        return db.query(InvestigationTask).filter(
            InvestigationTask.case_id == case_id
        ).all()

    def mark_completed(self, db: Session, task_id: int, summary: Optional[str] = None) -> Optional[InvestigationTask]:
        task = self.get_by_id(db, task_id)
        if not task:
            return None
        task.status = TaskStatus.COMPLETED
        task.completed_at = datetime.utcnow()
        if summary:
            task.findings_summary = summary
        db.commit()
        db.refresh(task)
        return task

investigation_task_service = InvestigationTaskService()
