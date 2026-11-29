from app.route.api_router import api_router
from app.route.user_route import router as user_router
from app.route.role_route import router as role_router
from app.route.agency_route import router as agency_router
from app.route.department_route import router as department_router
from app.route.report_route import router as report_router
from app.route.whistleblower_identity_route import router as whistleblower_identity_router
from app.route.report_message_route import router as report_message_router
from app.route.case_route import router as case_router
from app.route.case_report_link_route import router as case_report_link_router
from app.route.case_note_route import router as case_note_router
from app.route.investigation_task_route import router as investigation_task_router
from app.route.case_referral_route import router as case_referral_router
from app.route.evidence_route import router as evidence_router
from app.route.protection_route import router as protection_router
from app.route.audit_route import router as audit_router

__all__ = [
    "api_router",
    "user_router",
    "role_router",
    "agency_router",
    "department_router",
    "report_router",
    "whistleblower_identity_router",
    "report_message_router",
    "case_router",
    "case_report_link_router",
    "case_note_router",
    "investigation_task_router",
    "case_referral_router",
    "evidence_router",
    "protection_router",
    "audit_router",
]
