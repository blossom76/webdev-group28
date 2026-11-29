from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.model.report import Report
from app.schema.report import ReportCreate, ReportUpdate, ReportOut
from app.service.report_service import report_service
from app.controller.base import BaseController

class ReportController(BaseController[Report, ReportCreate, ReportUpdate, ReportOut]):
    def __init__(self):
        super().__init__(
            service=report_service,
            out_schema=ReportOut,
            entity_name="Report"
        )

    def get_by_tracking_number(self, db: Session, tracking_number: str) -> ReportOut:
        report = report_service.get_by_tracking_number(db, tracking_number)
        if not report:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Report with tracking number '{tracking_number}' not found"
            )
        return ReportOut.model_validate(report)

    def verify_anonymous_access(self, db: Session, tracking_number: str, access_key: str) -> ReportOut:
        report = report_service.get_by_tracking_number(db, tracking_number)
        if not report or not report_service.verify_access_key(report, access_key):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid tracking number or access key"
            )
        return ReportOut.model_validate(report)

report_controller = ReportController()
