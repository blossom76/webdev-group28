from typing import List
from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.model.case import CaseReportLink
from app.schema.case_report_link import (
    CaseReportLinkCreate, CaseReportLinkUpdate, CaseReportLinkOut
)
from app.service.case_report_link_service import case_report_link_service
from app.controller.base import BaseController

class CaseReportLinkController(
    BaseController[
        CaseReportLink,
        CaseReportLinkCreate,
        CaseReportLinkUpdate,
        CaseReportLinkOut
    ]
):
    def __init__(self):
        super().__init__(
            service=case_report_link_service,
            out_schema=CaseReportLinkOut,
            entity_name="CaseReportLink"
        )

    def create(self, db: Session, obj_in: CaseReportLinkCreate) -> CaseReportLinkOut:
        existing = case_report_link_service.get_by_case_and_report(
            db, obj_in.case_id, obj_in.report_id
        )
        if existing:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=f"Report {obj_in.report_id} is already linked to Case {obj_in.case_id}"
            )
        return super().create(db, obj_in)

    def get_links_for_case(self, db: Session, case_id: int) -> List[CaseReportLinkOut]:
        items = case_report_link_service.get_links_for_case(db, case_id)
        return [CaseReportLinkOut.model_validate(i) for i in items]

case_report_link_controller = CaseReportLinkController()
