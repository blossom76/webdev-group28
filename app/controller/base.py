from typing import Generic, TypeVar, Type, Optional, List, Dict, Any
from pydantic import BaseModel
from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.service.base import BaseService
from app.schema.common import PaginatedResponse, DeleteResponse

ModelType = TypeVar("ModelType")
CreateSchemaType = TypeVar("CreateSchemaType", bound=BaseModel)
UpdateSchemaType = TypeVar("UpdateSchemaType", bound=BaseModel)
OutSchemaType = TypeVar("OutSchemaType", bound=BaseModel)

class BaseController(Generic[ModelType, CreateSchemaType, UpdateSchemaType, OutSchemaType]):
    """
    Base controller coordinating incoming requests, exception handling,
    calling business services, and formatting outbound DTO responses.
    """
    def __init__(
        self,
        service: BaseService[ModelType, CreateSchemaType, UpdateSchemaType],
        out_schema: Type[OutSchemaType],
        entity_name: str
    ):
        self.service = service
        self.out_schema = out_schema
        self.entity_name = entity_name

    def create(self, db: Session, obj_in: CreateSchemaType) -> OutSchemaType:
        try:
            db_obj = self.service.create(db, obj_in)
            return self.out_schema.model_validate(db_obj)
        except Exception as e:
            db.rollback()
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Failed to create {self.entity_name}: {str(e)}"
            )

    def get_by_id(self, db: Session, id: int) -> OutSchemaType:
        db_obj = self.service.get_by_id(db, id)
        if not db_obj:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"{self.entity_name} with id {id} not found"
            )
        return self.out_schema.model_validate(db_obj)

    def update(self, db: Session, id: int, obj_in: UpdateSchemaType) -> OutSchemaType:
        db_obj = self.service.get_by_id(db, id)
        if not db_obj:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"{self.entity_name} with id {id} not found"
            )
        try:
            updated_obj = self.service.update(db, id, obj_in)
            return self.out_schema.model_validate(updated_obj)
        except Exception as e:
            db.rollback()
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Failed to update {self.entity_name}: {str(e)}"
            )

    def delete(self, db: Session, id: int) -> DeleteResponse:
        db_obj = self.service.get_by_id(db, id)
        if not db_obj:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"{self.entity_name} with id {id} not found"
            )
        try:
            self.service.delete(db, id)
            return DeleteResponse(
                message=f"{self.entity_name} successfully deleted",
                deleted_id=id
            )
        except Exception as e:
            db.rollback()
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Failed to delete {self.entity_name}: {str(e)}"
            )

    def delete_all(self, db: Session) -> DeleteResponse:
        try:
            count = self.service.delete_all(db)
            return DeleteResponse(
                message=f"All {self.entity_name} records successfully deleted",
                deleted_count=count
            )
        except Exception as e:
            db.rollback()
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Failed to delete all {self.entity_name} records: {str(e)}"
            )

    def search_realtime(self, db: Session, query_str: str, limit: int = 20) -> List[OutSchemaType]:
        items = self.service.search(db, query_str, limit=limit)
        return [self.out_schema.model_validate(item) for item in items]

    def get_paginated(
        self,
        db: Session,
        page: int = 1,
        page_size: int = 10,
        search: Optional[str] = None,
        filter_criteria: Optional[Dict[str, Any]] = None
    ) -> PaginatedResponse[OutSchemaType]:
        items, total_count, total_pages = self.service.get_paginated(
            db, page=page, page_size=page_size, search=search, filter_criteria=filter_criteria
        )
        return PaginatedResponse[OutSchemaType](
            items=[self.out_schema.model_validate(item) for item in items],
            total_count=total_count,
            page=page,
            page_size=page_size,
            total_pages=total_pages
        )
