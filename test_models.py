import hashlib
from datetime import datetime, date
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.model import (
    Base, User, Role, Agency, Department, Report, WhistleblowerIdentity,
    ReportMessage, CaseFile, CaseReportLink, CaseNote, InvestigationTask,
    CaseReferral, EvidenceAttachment, ProtectionRequest, AuditLog,
    ReportStatus, ViolationCategory, SeverityLevel, UrgencyLevel,
    ReporterIdentityType, SenderType, EvidenceCategory, CaseStage,
    CasePriority, TaskStatus, ProtectionThreatLevel, ProtectionStatus,
    AuditActionType
)

def run_test():
    print("Initializing in-memory SQLite database...")
    engine = create_engine("sqlite:///:memory:", echo=False)
    Base.metadata.create_all(engine)
    Session = sessionmaker(bind=engine)
    session = Session()

    # 1. Roles
    r_admin = Role(name="SUPER_ADMIN", description="Full system oversight and security")
    r_triage = Role(name="TRIAGE_OFFICER", description="Initial intake assessment")
    r_investigator = Role(name="SENIOR_INVESTIGATOR", description="Primary case investigator")
    session.add_all([r_admin, r_triage, r_investigator])
    session.commit()

    # 2. Users
    u_triage = User(
        username="officer_alice",
        email="alice@anticorruption.gov",
        password="hashed_pw_alice",
        full_name="Alice Mutua",
        badge_number="BADGE-001",
        department="Triage & Intake Division"
    )
    u_triage.roles.append(r_triage)

    u_inv = User(
        username="investigator_bob",
        email="bob@anticorruption.gov",
        password="hashed_pw_bob",
        full_name="Robert Mensah",
        badge_number="BADGE-042",
        department="Special Investigations Bureau"
    )
    u_inv.roles.append(r_investigator)
    session.add_all([u_triage, u_inv])
    session.commit()

    # 3. Agency & Department
    agency = Agency(code="MOH-GOV", name="Ministry of Health", sector="Public Healthcare")
    department = Department(name="Procurement and Medical Supplies", agency=agency)
    session.add_all([agency, department])
    session.commit()

    # 4. Report
    report = Report(
        tracking_number="REP-2026-X8F9Z2",
        access_key_hash=hashlib.sha256(b"secret_key_123").hexdigest(),
        title="Bribe demanded for pharmaceutical cold-chain procurement tender",
        description="Senior procurement officer requested a 15% kickback on vaccine refrigeration contract.",
        category=ViolationCategory.CORRUPTION_BRIBERY,
        severity=SeverityLevel.HIGH,
        urgency=UrgencyLevel.URGENT,
        status=ReportStatus.ACCEPTED,
        identity_type=ReporterIdentityType.CONFIDENTIAL,
        target_agency=agency,
        target_department_name=department.name,
        triage_officer=u_triage,
        triaged_at=datetime.utcnow(),
        triage_notes="Credible documentation provided. Priority investigation recommended."
    )
    session.add(report)
    session.commit()

    # 5. Whistleblower Identity
    identity = WhistleblowerIdentity(
        report=report,
        full_name="Dr. Jane Doe",
        email="dr.jane.doe@supplier.org",
        relationship_to_agency="Contractor / Medical Supplier",
        is_confidentiality_agreed=True
    )
    session.add(identity)

    # 6. Secure Two-Way Message
    message = ReportMessage(
        report=report,
        sender_type=SenderType.CASE_OFFICER,
        sender_user=u_triage,
        message_text="Thank you for your report. A formal investigation has been opened under CASE-2026-0042."
    )
    session.add(message)

    # 7. Evidence
    evidence = EvidenceAttachment(
        report=report,
        title="Tender Kickback Audio and Bank Details",
        file_name="tender_audio_evidence.mp3",
        file_path="s3://secure-evidence-vault/2026/tender_audio.enc",
        file_size_bytes=1048576,
        mime_type="audio/mpeg",
        sha256_hash="e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        category=EvidenceCategory.AUDIO_RECORDING,
        is_uploaded_by_whistleblower=True
    )
    session.add(evidence)

    # 8. Case File
    case = CaseFile(
        case_number="CASE-2026-0042",
        title="Investigation into Cold-Chain Procurement Kickbacks at MOH",
        synopsis="Allegations of corrupt solicitations involving medical supply contracts.",
        stage=CaseStage.ACTIVE_INVESTIGATION,
        priority=CasePriority.HIGH,
        lead_investigator=u_inv,
        target_agency=agency,
        primary_report=report
    )
    session.add(case)
    session.commit()

    # Link evidence to case
    evidence.case = case

    # 9. CaseReportLink
    link = CaseReportLink(case=case, report=report, linked_by=u_triage, link_rationale="Originating whistleblower disclosure")
    session.add(link)

    # 10. Notes & Tasks
    note = CaseNote(
        case=case,
        author=u_inv,
        subject="Subpoena of banking records",
        body="Bank statements confirmed suspicious wire transfer."
    )
    task = InvestigationTask(
        case=case,
        assignee=u_inv,
        title="Interview procurement committee secretary",
        status=TaskStatus.IN_PROGRESS
    )
    session.add_all([note, task])

    # 11. Protection Request
    protection = ProtectionRequest(
        report=report,
        case=case,
        threat_level=ProtectionThreatLevel.HIGH,
        threat_nature="Whistleblower received anonymous phone threats warning not to testify.",
        protection_status=ProtectionStatus.GRANTED_ACTIVE,
        protective_measures="Witness identity seal, safe housing relocation, 24/7 liaison officer."
    )
    session.add(protection)

    # 12. Referral
    referral = CaseReferral(
        case=case,
        referred_by=u_inv,
        recipient_agency="Special Prosecution Division",
        justification="Substantiated criminal corruption under Anti-Corruption Act Section 42."
    )
    session.add(referral)

    # 13. Audit Log
    audit = AuditLog(
        entity_name="Report",
        entity_id=report.id,
        action=AuditActionType.STATUS_TRANSITION,
        actor_user_id=u_triage.id,
        actor_identity=u_triage.badge_number,
        changes_payload='{"status": {"old": "SUBMITTED", "new": "ACCEPTED"}}'
    )
    session.add(audit)
    session.commit()

    # Assertions & Verification
    assert len(Base.metadata.tables) == 16, f"Expected 16 tables, found {len(Base.metadata.tables)}"
    assert case.primary_report.tracking_number == "REP-2026-X8F9Z2"
    assert len(case.linked_reports) == 1
    assert len(case.notes) == 1
    assert len(case.tasks) == 1
    assert len(case.evidence) == 1
    assert report.identity_profile.full_name == "Dr. Jane Doe"
    assert report.messages[0].sender_user.username == "officer_alice"
    assert protection.protection_status == ProtectionStatus.GRANTED_ACTIVE

    print("SUCCESS: All 16 models created, mapped, populated, and queried with full relational integrity!")
    print(f"- Tables in schema: {list(Base.metadata.tables.keys())}")
    print(f"- Case dossier: {case.case_number} linked to Report {case.linked_reports[0].report.tracking_number}")
    print(f"- Lead Investigator: {case.lead_investigator.full_name} ({case.lead_investigator.badge_number})")
    print(f"- Target Agency: {case.target_agency.name} ({case.target_agency.code})")

if __name__ == "__main__":
    run_test()
