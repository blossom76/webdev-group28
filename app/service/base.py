import math
from typing import Generic, TypeVar, Type, Optional, List, Dict, Any, Tuple, Union
from pydantic import BaseModel
from sqlalchemy.orm import Session
from sqlalchemy import or_, func, cast, String

ModelType = TypeVar("ModelType")
CreateSchemaType = TypeVar("CreateSchemaType", bound=BaseModel)
UpdateSchemaType = TypeVar("UpdateSchemaType", bound=BaseModel)

class BaseService(Generic[ModelType, CreateSchemaType, UpdateSchemaType]):
    """
    Base service encapsulating core business logic, database operations,
    real-time multi-field search, pagination, bulk deletion, and CRUD.
    """
    def __init__(self, model: Type[ModelType], search_fields: Optional[List[Any]] = None):
        self.model = model
        self.search_fields = search_fields or []

    def _sanitize_int(self, val: Any, default: int) -> int:
        if hasattr(val, "default"):
            return val.default if isinstance(val.default, int) else default
        try:
            return int(val)
        except (TypeError, ValueError):
            return default

    def get_by_id(self, db: Session, id: int) -> Optional[ModelType]:
        target_id = self._sanitize_int(id, 0)
        return db.query(self.model).filter(getattr(self.model, "id") == target_id).first()

    def create(self, db: Session, obj_in: Union[CreateSchemaType, Dict[str, Any]]) -> ModelType:
        if isinstance(obj_in, dict):
            create_data = obj_in.copy()
        else:
            create_data = obj_in.model_dump(exclude_unset=True)

        db_obj = self.model(**create_data)
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def update(
        self, db: Session, id: int, obj_in: Union[UpdateSchemaType, Dict[str, Any]]
    ) -> Optional[ModelType]:
        db_obj = self.get_by_id(db, id)
        if not db_obj:
            return None

        if isinstance(obj_in, dict):
            update_data = obj_in
        else:
            update_data = obj_in.model_dump(exclude_unset=True)

        for field, value in update_data.items():
            if hasattr(db_obj, field) and value is not None:
                setattr(db_obj, field, value)

        db.commit()
        db.refresh(db_obj)
        return db_obj

    def delete(self, db: Session, id: int) -> Optional[ModelType]:
        db_obj = self.get_by_id(db, id)
        if not db_obj:
            return None
        db.delete(db_obj)
        db.commit()
        return db_obj

    def delete_all(self, db: Session) -> int:
        records = db.query(self.model).all()
        count = len(records)
        for r in records:
            db.delete(r)
        db.commit()
        return count

    def search(self, db: Session, query_str: str, limit: int = 20) -> List[ModelType]:
        """
        Fast real-time search across designated model text columns.
        """
        clean_limit = self._sanitize_int(limit, 20)
        if clean_limit < 1:
            clean_limit = 20

        if not query_str or not self.search_fields:
            return db.query(self.model).limit(clean_limit).all()

        filters = []
        term = f"%{str(query_str).strip()}%"
        for field in self.search_fields:
            filters.append(cast(field, String).ilike(term))

        return db.query(self.model).filter(or_(*filters)).limit(clean_limit).all()

    def get_paginated(
        self,
        db: Session,
        page: int = 1,
        page_size: int = 10,
        search: Optional[str] = None,
        filter_criteria: Optional[Dict[str, Any]] = None
    ) -> Tuple[List[ModelType], int, int]:
        """
        Returns (items, total_count, total_pages) with optional real-time search and filtering.
        """
        clean_page = self._sanitize_int(page, 1)
        clean_page_size = self._sanitize_int(page_size, 10)

        if clean_page < 1:
            clean_page = 1
        if clean_page_size < 1:
            clean_page_size = 10

        query = db.query(self.model)

        # Apply specific field criteria if provided
        if filter_criteria:
            for k, v in filter_criteria.items():
                if hasattr(self.model, k) and v is not None:
                    query = query.filter(getattr(self.model, k) == v)

        # Apply real-time search across designated search columns
        if search and self.search_fields:
            term = f"%{str(search).strip()}%"
            filters = [cast(field, String).ilike(term) for field in self.search_fields]
            query = query.filter(or_(*filters))

        total_count = query.count()
        total_pages = math.ceil(total_count / clean_page_size) if total_count > 0 else 0

        offset = (clean_page - 1) * clean_page_size
        items = query.offset(offset).limit(clean_page_size).all()

        return items, total_count, total_pages
