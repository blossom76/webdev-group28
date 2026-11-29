from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.model.role import Role
from app.schema.role import RoleCreate, RoleUpdate, RoleOut
from app.service.role_service import role_service
from app.controller.base import BaseController

class RoleController(BaseController[Role, RoleCreate, RoleUpdate, RoleOut]):
    def __init__(self):
        super().__init__(
            service=role_service,
            out_schema=RoleOut,
            entity_name="Role"
        )

    def create(self, db: Session, obj_in: RoleCreate) -> RoleOut:
        if role_service.get_by_name(db, obj_in.name):
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=f"Role with name '{obj_in.name}' already exists"
            )
        return super().create(db, obj_in)

role_controller = RoleController()
