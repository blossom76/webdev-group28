from typing import List
from sqlalchemy.orm import Session
from app.model.agency import Department
from app.schema.department import DepartmentCreate, DepartmentUpdate, DepartmentOut
from app.service.department_service import department_service
from app.controller.base import BaseController

class DepartmentController(
    BaseController[Department, DepartmentCreate, DepartmentUpdate, DepartmentOut]
):
    def __init__(self):
        super().__init__(
            service=department_service,
            out_schema=DepartmentOut,
            entity_name="Department"
        )

    def get_by_agency(self, db: Session, agency_id: int) -> List[DepartmentOut]:
        items = department_service.get_by_agency(db, agency_id)
        return [DepartmentOut.model_validate(i) for i in items]

department_controller = DepartmentController()
