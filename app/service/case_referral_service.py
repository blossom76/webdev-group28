from typing import List
from sqlalchemy.orm import Session
from app.model.case import CaseReferral
from app.schema.case_referral import CaseReferralCreate, CaseReferralUpdate
from app.service.base import BaseService

class CaseReferralService(
    BaseService[CaseReferral, CaseReferralCreate, CaseReferralUpdate]
):
    def __init__(self):
        super().__init__(
            model=CaseReferral,
            search_fields=[
                CaseReferral.recipient_agency,
                CaseReferral.external_reference_code,
                CaseReferral.justification,
                CaseReferral.current_status,
                CaseReferral.status_update_notes
            ]
        )

    def get_referrals_for_case(self, db: Session, case_id: int) -> List[CaseReferral]:
        return db.query(CaseReferral).filter(CaseReferral.case_id == case_id).all()

case_referral_service = CaseReferralService()
