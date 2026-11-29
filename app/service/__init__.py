from app.service.base import BaseService
from app.service.user_service import user_service, UserService
from app.service.role_service import role_service, RoleService
from app.service.agency_service import agency_service, AgencyService
from app.service.department_service import department_service, DepartmentService
from app.service.report_service import report_service, ReportService
from app.service.whistleblower_identity_service import (
    whistleblower_identity_service, WhistleblowerIdentityService
)
from app.service.report_message_service import (
    report_message_service, ReportMessageService
)
from app.service.case_service import case_service, CaseService
from app.service.case_report_link_service import (
    case_report_link_service, CaseReportLinkService
)
from app.service.case_note_service import case_note_service, CaseNoteService
from app.service.investigation_task_service import (
    investigation_task_service, InvestigationTaskService
)
from app.service.case_referral_service import (
    case_referral_service, CaseReferralService
)
from app.service.evidence_service import evidence_service, EvidenceService
from app.service.protection_service import protection_service, ProtectionService
from app.service.audit_service import audit_service, AuditService

__all__ = [
    "BaseService",
    "user_service", "UserService",
    "role_service", "RoleService",
    "agency_service", "AgencyService",
    "department_service", "DepartmentService",
    "report_service", "ReportService",
    "whistleblower_identity_service", "WhistleblowerIdentityService",
    "report_message_service", "ReportMessageService",
    "case_service", "CaseService",
    "case_report_link_service", "CaseReportLinkService",
    "case_note_service", "CaseNoteService",
    "investigation_task_service", "InvestigationTaskService",
    "case_referral_service", "CaseReferralService",
    "evidence_service", "EvidenceService",
    "protection_service", "ProtectionService",
    "audit_service", "AuditService",
]
