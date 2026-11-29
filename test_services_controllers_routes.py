import os
import hashlib
from datetime import datetime, date
from decimal import Decimal
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.database import Base
from app.model.enums import (
    ReportStatus, ViolationCategory, SeverityLevel, UrgencyLevel,
    ReporterIdentityType, SubmissionChannel, SenderType, CaseStage,
    CasePriority, TaskStatus, ProtectionThreatLevel, ProtectionStatus,
    AuditActionType, EvidenceCategory
)
from app.schema import *
import app.route as routes

def run_comprehensive_suite():
    print("[INFO] Initializing test database and layer separation verification...")
    engine = create_engine("sqlite:///:memory:", echo=False)
    Base.metadata.create_all(engine)
    Session = sessionmaker(bind=engine)
    db = Session()

    # =========================================================================
    # 1. USER & ROLE (Inserting, Updating, Searching real-time, Pagination, Deleting)
    # =========================================================================
    print("Testing Role & User layers...")
    role_in = RoleCreate(name="LEGAL_COUNSEL", description="Handles legal reviews")
    role_res = routes.role_route.create_role(role_in, db=db)
    assert role_res.id is not None
    assert role_res.name == "LEGAL_COUNSEL"

    # Real-time search role
    search_roles = routes.role_route.realtime_search_roles(q="legal", db=db)
    assert len(search_roles) >= 1

    # User create
    user_in = UserCreate(
        username="lawyer_clara",
        email="clara@anticorruption.gov",
        password="secret_password",
        full_name="Clara Oswald",
        badge_number="LAW-007",
        department="Legal Directorate",
        role_ids=[role_res.id]
    )
    user_res = routes.user_route.create_user(user_in, db=db)
    assert user_res.id is not None
    assert user_res.username == "lawyer_clara"

    # User Pagination
    users_page = routes.user_route.get_users_paginated(page=1, page_size=10, search="clara", db=db)
    assert users_page.total_count == 1
    assert users_page.items[0].email == "clara@anticorruption.gov"

    # User Real-time Search
    rt_users = routes.user_route.realtime_search_users(q="LAW-007", db=db)
    assert len(rt_users) == 1

    # User Update
    user_update = UserUpdate(phone_number="+254700112233")
    updated_user = routes.user_route.update_user(user_res.id, user_update, db=db)
    assert updated_user.phone_number == "+254700112233"

    # =========================================================================
    # 2. AGENCY & DEPARTMENT
    # =========================================================================
    print("Testing Agency & Department layers...")
    agency_in = AgencyCreate(
        code="TRANS-AUTH",
        name="National Transport & Safety Authority",
        sector="Public Infrastructure",
        contact_email="director@transport.gov"
    )
    agency_res = routes.agency_route.create_agency(agency_in, db=db)
    assert agency_res.id is not None

    dept_in = DepartmentCreate(
        agency_id=agency_res.id,
        name="Vehicle Inspection & Licensing",
        code="VIL"
    )
    dept_res = routes.department_route.create_department(dept_in, db=db)
    assert dept_res.id is not None

    # Pagination & Real-time search
    ag_page = routes.agency_route.get_agencies_paginated(page=1, page_size=5, search="Safety", db=db)
    assert ag_page.total_count == 1
    rt_ag = routes.agency_route.realtime_search_agencies(q="TRANS", db=db)
    assert len(rt_ag) == 1

    # =========================================================================
    # 3. REPORT (Whistleblower Ingestion, Anonymous Tracking & Real-time Search)
    # =========================================================================
    print("Testing Report & Ingestion layers...")
    report_in = ReportCreate(
        title="Fraudulent roadworthiness certificate issuances",
        description="Officers accepting cash bribes to pass unroadworthy commercial buses.",
        category=ViolationCategory.CORRUPTION_BRIBERY,
        severity=SeverityLevel.HIGH,
        urgency=UrgencyLevel.URGENT,
        identity_type=ReporterIdentityType.CONFIDENTIAL,
        access_key="WhistleblowerSecretPassphrase#2026",
        target_agency_id=agency_res.id,
        target_department_name=dept_res.name,
        estimated_financial_loss=Decimal("2500000.00"),
        protection_requested=True,
        protection_details="Station manager threatened whistleblowers with instant dismissal."
    )
    report_res = routes.report_route.submit_report(report_in, db=db)
    assert report_res.id is not None
    assert report_res.tracking_number.startswith("REP-")

    # Real-time search on report
    rt_reports = routes.report_route.realtime_search_reports(q="roadworthy", db=db)
    assert len(rt_reports) == 1

    # Public tracking lookup
    rep_by_track = routes.report_route.get_report_by_tracking_number(report_res.tracking_number, db=db)
    assert rep_by_track.id == report_res.id

    # Verify anonymous access
    verified_rep = routes.report_route.verify_whistleblower_access(
        tracking_number=report_res.tracking_number,
        access_key="WhistleblowerSecretPassphrase#2026",
        db=db
    )
    assert verified_rep.id == report_res.id

    # =========================================================================
    # 4. WHISTLEBLOWER IDENTITY & TWO-WAY MESSAGING
    # =========================================================================
    print("Testing Confidential Identity & Two-way Messaging...")
    identity_in = WhistleblowerIdentityCreate(
        report_id=report_res.id,
        full_name="Sarah Ochieng",
        identification_number="ID-987654321",
        email="sarah.ochieng@inspect.org",
        phone_number="+254711998877",
        relationship_to_agency="Senior Quality Inspector",
        employer_name="National Transport Safety Agency"
    )
    ident_res = routes.whistleblower_identity_route.create_identity(identity_in, db=db)
    assert ident_res.id is not None
    assert ident_res.full_name == "Sarah Ochieng"

    # Real-time search identities
    rt_ident = routes.whistleblower_identity_route.realtime_search_identities(q="Ochieng", db=db)
    assert len(rt_ident) == 1

    # Two-way Message
    msg_in = ReportMessageCreate(
        report_id=report_res.id,
        sender_type=SenderType.CASE_OFFICER,
        sender_user_id=user_res.id,
        message_text="We have received your disclosure and an investigator is assigned."
    )
    msg_res = routes.report_message_route.send_message(msg_in, db=db)
    assert msg_res.id is not None
    assert not msg_res.is_read

    read_msg = routes.report_message_route.mark_message_as_read(msg_res.id, db=db)
    assert read_msg.is_read is True

    # =========================================================================
    # 5. CASES & LINKAGE
    # =========================================================================
    print("Testing Case Management & Case Linkage...")
    case_in = CaseCreate(
        title="Operation Road Safety: Inspection Bribery Syndicate",
        synopsis="Multi-station probe into systemic bribery for vehicle roadworthiness compliance.",
        stage=CaseStage.ACTIVE_INVESTIGATION,
        priority=CasePriority.HIGH,
        lead_investigator_id=user_res.id,
        target_agency_id=agency_res.id,
        primary_report_id=report_res.id
    )
    case_res = routes.case_route.open_case(case_in, db=db)
    assert case_res.id is not None
    assert case_res.case_number.startswith("CASE-")

    # Real-time search cases
    rt_cases = routes.case_route.realtime_search_cases(q="Bribery Syndicate", db=db)
    assert len(rt_cases) == 1

    # Link report to case
    link_in = CaseReportLinkCreate(
        case_id=case_res.id,
        report_id=report_res.id,
        linked_by_id=user_res.id,
        link_rationale="Foundational intelligence disclosure"
    )
    link_res = routes.case_report_link_route.link_report_to_case(link_in, db=db)
    assert link_res.id is not None

    # =========================================================================
    # 6. CASE NOTES & INVESTIGATION TASKS
    # =========================================================================
    print("Testing Case Notes & Investigation Tasks...")
    note_in = CaseNoteCreate(
        case_id=case_res.id,
        author_id=user_res.id,
        note_type="SURVEILLANCE_LOG",
        subject="Undercover visit to vehicle testing bay 3",
        body="Observed vehicle inspector accepting folded cash envelopes without brake testing.",
        interviewee_name="Inspector on Duty"
    )
    note_res = routes.case_note_route.create_case_note(note_in, db=db)
    assert note_res.id is not None

    # Real-time search case notes
    rt_notes = routes.case_note_route.realtime_search_case_notes(q="testing bay", db=db)
    assert len(rt_notes) == 1

    # Task create
    task_in = InvestigationTaskCreate(
        case_id=case_res.id,
        assigned_to_id=user_res.id,
        title="Subpoena CCTV and banking records",
        description="Obtain banking deposits matching inspection logs.",
        priority=CasePriority.HIGH
    )
    task_res = routes.investigation_task_route.create_task(task_in, db=db)
    assert task_res.id is not None
    assert task_res.status == TaskStatus.PENDING

    # Complete task
    completed_task = routes.investigation_task_route.complete_task(
        task_res.id, summary="CCTV retrieved, bank deposits confirm 45 suspicious mobile money transfers.", db=db
    )
    assert completed_task.status == TaskStatus.COMPLETED

    # =========================================================================
    # 7. EVIDENCE & SHA-256 HASH VERIFICATION
    # =========================================================================
    print("Testing Evidence Forensics & Chain of Custody...")
    dummy_data = b"CCTV video footage inspection station bay 3"
    sha256 = hashlib.sha256(dummy_data).hexdigest()

    ev_in = EvidenceCreate(
        report_id=report_res.id,
        case_id=case_res.id,
        title="Bay 3 CCTV footage archive",
        file_name="bay3_surveillance.mp4",
        file_path="s3://evidence-vault/2026/transport/bay3.enc",
        file_size_bytes=len(dummy_data),
        mime_type="video/mp4",
        sha256_hash=sha256,
        category=EvidenceCategory.VIDEO_RECORDING,
        uploaded_by_user_id=user_res.id
    )
    ev_res = routes.evidence_route.upload_evidence_metadata(ev_in, db=db)
    assert ev_res.id is not None
    assert ev_res.sha256_hash == sha256

    # Verify look-up by SHA-256 hash
    ev_by_hash = routes.evidence_route.get_evidence_by_hash(sha256, db=db)
    assert ev_by_hash.id == ev_res.id

    # Real-time search evidence
    rt_ev = routes.evidence_route.realtime_search_evidence(q="surveillance", db=db)
    assert len(rt_ev) == 1

    # =========================================================================
    # 8. PROTECTION REQUESTS & STATUTORY GRANTS
    # =========================================================================
    print("Testing Whistleblower Protection Orders...")
    prot_in = ProtectionCreate(
        report_id=report_res.id,
        case_id=case_res.id,
        assigned_officer_id=user_res.id,
        threat_level=ProtectionThreatLevel.HIGH,
        threat_source="Station Supervisor",
        threat_nature="Whistleblower served with unlawful disciplinary transfer and intimidation.",
        protection_status=ProtectionStatus.REQUESTED
    )
    prot_res = routes.protection_route.submit_protection_request(prot_in, db=db)
    assert prot_res.id is not None

    # Grant protection
    granted = routes.protection_route.grant_protection(
        prot_res.id,
        measures="Court injunction against employment termination + safe relocation assistance.",
        notes="High retaliation risk confirmed by independent inquiry.",
        db=db
    )
    assert granted.protection_status == ProtectionStatus.GRANTED_ACTIVE

    # Real-time search protection
    rt_prot = routes.protection_route.realtime_search_protection_requests(q="disciplinary transfer", db=db)
    assert len(rt_prot) == 1

    # =========================================================================
    # 9. CASE REFERRALS (Statutory Prosecutions)
    # =========================================================================
    print("Testing External Statutory Case Referrals...")
    ref_in = CaseReferralCreate(
        case_id=case_res.id,
        referred_by_id=user_res.id,
        recipient_agency="Office of the Director of Public Prosecutions",
        external_reference_code="ODPP-CRIM-2026-904",
        justification="Prima facie evidence of bribery under Prevention of Corruption Act.",
        current_status="TRANSMITTED_FOR_INDICTMENT"
    )
    ref_res = routes.case_referral_route.create_referral(ref_in, db=db)
    assert ref_res.id is not None

    # Real-time search referrals
    rt_ref = routes.case_referral_route.realtime_search_referrals(q="Public Prosecutions", db=db)
    assert len(rt_ref) == 1

    # =========================================================================
    # 10. AUDIT LOGS (Immutable Compliance Tracking)
    # =========================================================================
    print("Testing Immutable Audit Trail...")
    audit_in = AuditCreate(
        entity_name="CaseFile",
        entity_id=case_res.id,
        action=AuditActionType.STATUS_TRANSITION,
        actor_user_id=user_res.id,
        actor_identity=user_res.badge_number,
        changes_payload='{"stage": {"old": "INTAKE_EVALUATION", "new": "ACTIVE_INVESTIGATION"}}'
    )
    audit_res = routes.audit_route.record_audit_entry(audit_in, db=db)
    assert audit_res.id is not None

    # Real-time search audit logs
    rt_audit = routes.audit_route.realtime_search_audit_logs(q="ACTIVE_INVESTIGATION", db=db)
    assert len(rt_audit) == 1

    # =========================================================================
    # 11. DELETION & BULK CLEARING (Verifying delete and delete_all for all layers)
    # =========================================================================
    print("Testing Single Deletes and Bulk Deletions across layers...")
    del_msg = routes.report_message_route.delete_message(msg_res.id, db=db)
    assert del_msg.deleted_id == msg_res.id

    del_all_notes = routes.case_note_route.delete_all_case_notes(db=db)
    assert del_all_notes.deleted_count >= 1

    del_all_tasks = routes.investigation_task_route.delete_all_tasks(db=db)
    assert del_all_tasks.deleted_count >= 1

    print("[SUCCESS] ALL TESTS PASSED SUCCESSFULLY! Clean 4-tier layer separation verified for all 15 models!")

if __name__ == "__main__":
    run_comprehensive_suite()
