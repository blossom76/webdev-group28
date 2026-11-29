import hashlib
import uuid
from datetime import datetime
from typing import Optional, Dict, Any, Union
from sqlalchemy.orm import Session
from app.model.report import Report
from app.schema.report import ReportCreate, ReportUpdate
from app.service.base import BaseService

class ReportService(BaseService[Report, ReportCreate, ReportUpdate]):
    def __init__(self):
        super().__init__(
            model=Report,
            search_fields=[
                Report.tracking_number,
                Report.title,
                Report.description,
                Report.incident_location,
                Report.implicated_persons,
                Report.target_department_name
            ]
        )

    def _hash_access_key(self, raw_key: str) -> str:
        return hashlib.sha256(raw_key.strip().encode("utf-8")).hexdigest()

    def generate_tracking_number(self) -> str:
        year = datetime.utcnow().year
        suffix = uuid.uuid4().hex[:8].upper()
        return f"REP-{year}-{suffix}"

    def get_by_tracking_number(self, db: Session, tracking_number: str) -> Optional[Report]:
        return db.query(Report).filter(Report.tracking_number == tracking_number).first()

    def verify_access_key(self, report: Report, raw_key: str) -> bool:
        return report.access_key_hash == self._hash_access_key(raw_key)

    def create(self, db: Session, obj_in: Union[ReportCreate, Dict[str, Any]]) -> Report:
        data = obj_in.model_dump() if isinstance(obj_in, ReportCreate) else obj_in.copy()
        
        if not data.get("tracking_number"):
            data["tracking_number"] = self.generate_tracking_number()

        raw_key = data.pop("access_key", uuid.uuid4().hex[:12])
        data["access_key_hash"] = self._hash_access_key(raw_key)

        db_report = Report(**data)
        db.add(db_report)
        db.commit()
        db.refresh(db_report)
        return db_report

report_service = ReportService()
