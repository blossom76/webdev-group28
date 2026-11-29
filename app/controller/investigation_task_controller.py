from typing import List, Optional
from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.model.case import InvestigationTask
from app.schema.investigation_task import (
    InvestigationTaskCreate, InvestigationTaskUpdate, InvestigationTaskOut
)
from app.service.investigation_task_service import investigation_task_service
from app.controller.base import BaseController

class InvestigationTaskController(
    BaseController[
        InvestigationTask,
        InvestigationTaskCreate,
        InvestigationTaskUpdate,
        InvestigationTaskOut
    ]
):
    def __init__(self):
        super().__init__(
            service=investigation_task_service,
            out_schema=InvestigationTaskOut,
            entity_name="InvestigationTask"
        )

    def get_tasks_for_case(self, db: Session, case_id: int) -> List[InvestigationTaskOut]:
        items = investigation_task_service.get_tasks_for_case(db, case_id)
        return [InvestigationTaskOut.model_validate(i) for i in items]

    def mark_completed(
        self, db: Session, task_id: int, summary: Optional[str] = None
    ) -> InvestigationTaskOut:
        task = investigation_task_service.mark_completed(db, task_id, summary)
        if not task:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Task with id {task_id} not found"
            )
        return InvestigationTaskOut.model_validate(task)

investigation_task_controller = InvestigationTaskController()
