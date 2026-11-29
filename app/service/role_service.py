from typing import Optional
from sqlalchemy.orm import Session
from app.model.role import Role
from app.schema.role import RoleCreate, RoleUpdate
from app.service.base import BaseService

class RoleService(BaseService[Role, RoleCreate, RoleUpdate]):
    def __init__(self):
        super().__init__(
            model=Role,
            search_fields=[Role.name, Role.description]
        )

    def get_by_name(self, db: Session, name: str) -> Optional[Role]:
        return db.query(Role).filter(Role.name == name).first()

role_service = RoleService()
