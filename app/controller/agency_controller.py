from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.model.agency import Agency
from app.schema.agency import AgencyCreate, AgencyUpdate, AgencyOut
from app.service.agency_service import agency_service
from app.controller.base import BaseController

class AgencyController(BaseController[Agency, AgencyCreate, AgencyUpdate, AgencyOut]):
    def __init__(self):
        super().__init__(
            service=agency_service,
            out_schema=AgencyOut,
            entity_name="Agency"
        )

    def create(self, db: Session, obj_in: AgencyCreate) -> AgencyOut:
        if agency_service.get_by_code(db, obj_in.code):
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=f"Agency with code '{obj_in.code}' already exists"
            )
        return super().create(db, obj_in)

agency_controller = AgencyController()
