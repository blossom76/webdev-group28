from typing import List, Optional
from sqlalchemy.orm import Session
from app.model.agency import Department
from app.schema.department import DepartmentCreate, DepartmentUpdate
from app.service.base import BaseService

class DepartmentService(BaseService[Department, DepartmentCreate, DepartmentUpdate]):
    def __init__(self):
        super().__init__(
            model=Department,
            search_fields=[Department.name, Department.code, Department.head_of_unit]
        )

    def get_by_agency(self, db: Session, agency_id: int) -> List[Department]:
        return db.query(Department).filter(Department.agency_id == agency_id).all()

department_service = DepartmentService()
