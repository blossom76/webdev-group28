import hashlib
from typing import Optional, List, Dict, Any, Union
from sqlalchemy.orm import Session
from app.model.user import User
from app.model.role import Role
from app.schema.user import UserCreate, UserUpdate
from app.service.base import BaseService

class UserService(BaseService[User, UserCreate, UserUpdate]):
    def __init__(self):
        super().__init__(
            model=User,
            search_fields=[User.username, User.email, User.full_name, User.badge_number, User.department]
        )

    def _hash_password(self, raw_password: str) -> str:
        return hashlib.sha256(raw_password.encode("utf-8")).hexdigest()

    def get_by_username(self, db: Session, username: str) -> Optional[User]:
        return db.query(User).filter(User.username == username).first()

    def get_by_email(self, db: Session, email: str) -> Optional[User]:
        return db.query(User).filter(User.email == email).first()

    def create(self, db: Session, obj_in: Union[UserCreate, Dict[str, Any]]) -> User:
        data = obj_in.model_dump() if isinstance(obj_in, UserCreate) else obj_in.copy()
        raw_password = data.pop("password", "secret123")
        role_ids = data.pop("role_ids", [])

        data["password"] = self._hash_password(raw_password)
        db_user = User(**data)

        if role_ids:
            roles = db.query(Role).filter(Role.id.in_(role_ids)).all()
            db_user.roles = roles

        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        return db_user

    def update(self, db: Session, id: int, obj_in: Union[UserUpdate, Dict[str, Any]]) -> Optional[User]:
        db_user = self.get_by_id(db, id)
        if not db_user:
            return None

        data = obj_in.model_dump(exclude_unset=True) if isinstance(obj_in, UserUpdate) else obj_in.copy()
        
        if "password" in data and data["password"]:
            data["password"] = self._hash_password(data["password"])

        if "role_ids" in data:
            role_ids = data.pop("role_ids")
            if role_ids is not None:
                roles = db.query(Role).filter(Role.id.in_(role_ids)).all()
                db_user.roles = roles

        for k, v in data.items():
            if hasattr(db_user, k) and v is not None:
                setattr(db_user, k, v)

        db.commit()
        db.refresh(db_user)
        return db_user

user_service = UserService()
