from typing import Optional
from sqlalchemy.orm import Session
from app.model.report import WhistleblowerIdentity
from app.schema.whistleblower_identity import (
    WhistleblowerIdentityCreate, WhistleblowerIdentityUpdate
)
from app.service.base import BaseService

class WhistleblowerIdentityService(
    BaseService[WhistleblowerIdentity, WhistleblowerIdentityCreate, WhistleblowerIdentityUpdate]
):
    def __init__(self):
        super().__init__(
            model=WhistleblowerIdentity,
            search_fields=[
                WhistleblowerIdentity.full_name,
                WhistleblowerIdentity.identification_number,
                WhistleblowerIdentity.email,
                WhistleblowerIdentity.phone_number,
                WhistleblowerIdentity.relationship_to_agency,
                WhistleblowerIdentity.employer_name
            ]
        )

    def get_by_report_id(self, db: Session, report_id: int) -> Optional[WhistleblowerIdentity]:
        return db.query(WhistleblowerIdentity).filter(
            WhistleblowerIdentity.report_id == report_id
        ).first()

whistleblower_identity_service = WhistleblowerIdentityService()
