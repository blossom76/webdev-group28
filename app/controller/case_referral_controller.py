from typing import List
from sqlalchemy.orm import Session
from app.model.case import CaseReferral
from app.schema.case_referral import (
    CaseReferralCreate, CaseReferralUpdate, CaseReferralOut
)
from app.service.case_referral_service import case_referral_service
from app.controller.base import BaseController

class CaseReferralController(
    BaseController[
        CaseReferral,
        CaseReferralCreate,
        CaseReferralUpdate,
        CaseReferralOut
    ]
):
    def __init__(self):
        super().__init__(
            service=case_referral_service,
            out_schema=CaseReferralOut,
            entity_name="CaseReferral"
        )

    def get_referrals_for_case(self, db: Session, case_id: int) -> List[CaseReferralOut]:
        items = case_referral_service.get_referrals_for_case(db, case_id)
        return [CaseReferralOut.model_validate(i) for i in items]

case_referral_controller = CaseReferralController()
