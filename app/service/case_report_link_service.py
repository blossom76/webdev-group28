from typing import List, Optional
from sqlalchemy.orm import Session
from app.model.case import CaseReportLink
from app.schema.case_report_link import CaseReportLinkCreate, CaseReportLinkUpdate
from app.service.base import BaseService

class CaseReportLinkService(
    BaseService[CaseReportLink, CaseReportLinkCreate, CaseReportLinkUpdate]
):
    def __init__(self):
        super().__init__(
            model=CaseReportLink,
            search_fields=[CaseReportLink.link_rationale]
        )

    def get_by_case_and_report(self, db: Session, case_id: int, report_id: int) -> Optional[CaseReportLink]:
        return db.query(CaseReportLink).filter(
            CaseReportLink.case_id == case_id,
            CaseReportLink.report_id == report_id
        ).first()

    def get_links_for_case(self, db: Session, case_id: int) -> List[CaseReportLink]:
        return db.query(CaseReportLink).filter(CaseReportLink.case_id == case_id).all()

case_report_link_service = CaseReportLinkService()
