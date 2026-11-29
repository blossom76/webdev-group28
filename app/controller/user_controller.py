from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.model.user import User
from app.schema.user import UserCreate, UserUpdate, UserOut
from app.service.user_service import user_service
from app.controller.base import BaseController

class UserController(BaseController[User, UserCreate, UserUpdate, UserOut]):
    def __init__(self):
        super().__init__(
            service=user_service,
            out_schema=UserOut,
            entity_name="User"
        )

    def create(self, db: Session, obj_in: UserCreate) -> UserOut:
        if user_service.get_by_username(db, obj_in.username):
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=f"Username '{obj_in.username}' is already taken"
            )
        if user_service.get_by_email(db, obj_in.email):
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=f"Email '{obj_in.email}' is already registered"
            )
        return super().create(db, obj_in)

user_controller = UserController()
