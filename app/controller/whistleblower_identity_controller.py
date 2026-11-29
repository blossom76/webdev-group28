from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.model.report import WhistleblowerIdentity
from app.schema.whistleblower_identity import (
    WhistleblowerIdentityCreate, WhistleblowerIdentityUpdate, WhistleblowerIdentityOut
)
from app.service.whistleblower_identity_service import whistleblower_identity_service
from app.controller.base import BaseController

class WhistleblowerIdentityController(
    BaseController[
        WhistleblowerIdentity,
        WhistleblowerIdentityCreate,
        WhistleblowerIdentityUpdate,
        WhistleblowerIdentityOut
    ]
):
    def __init__(self):
        super().__init__(
            service=whistleblower_identity_service,
            out_schema=WhistleblowerIdentityOut,
            entity_name="WhistleblowerIdentity"
        )

    def get_by_report_id(self, db: Session, report_id: int) -> WhistleblowerIdentityOut:
        identity = whistleblower_identity_service.get_by_report_id(db, report_id)
        if not identity:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Whistleblower identity record for report {report_id} not found"
            )
        return WhistleblowerIdentityOut.model_validate(identity)

whistleblower_identity_controller = WhistleblowerIdentityController()
