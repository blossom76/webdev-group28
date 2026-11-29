from typing import Optional
from sqlalchemy.orm import Session
from app.model.agency import Agency
from app.schema.agency import AgencyCreate, AgencyUpdate
from app.service.base import BaseService

class AgencyService(BaseService[Agency, AgencyCreate, AgencyUpdate]):
    def __init__(self):
        super().__init__(
            model=Agency,
            search_fields=[Agency.code, Agency.name, Agency.sector, Agency.description, Agency.jurisdiction_region]
        )

    def get_by_code(self, db: Session, code: str) -> Optional[Agency]:
        return db.query(Agency).filter(Agency.code == code).first()

agency_service = AgencyService()
