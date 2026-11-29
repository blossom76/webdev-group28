"""Create national whistleblower reporting and case management system models

Revision ID: 7b8e1a90c234
Revises: 6a4d98661581
Create Date: 2026-11-08 23:20:00.000000

"""
from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import mysql

# revision identifiers, used by Alembic.
revision: str = '7b8e1a90c234'
down_revision: Union[str, None] = '6a4d98661581'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # 1. Update roles table
    op.add_column('roles', sa.Column('description', sa.String(length=255), nullable=True))

    # 2. Update users table
    op.add_column('users', sa.Column('full_name', sa.String(length=100), nullable=True))
    op.add_column('users', sa.Column('badge_number', sa.String(length=50), nullable=True))
    op.add_column('users', sa.Column('department', sa.String(length=100), nullable=True))
    op.add_column('users', sa.Column('phone_number', sa.String(length=50), nullable=True))
    op.add_column('users', sa.Column('is_active', sa.Boolean(), server_default=sa.text('1'), nullable=False))
    op.add_column('users', sa.Column('created_at', sa.DateTime(), server_default=sa.text('CURRENT_TIMESTAMP'), nullable=False))
    op.add_column('users', sa.Column('updated_at', sa.DateTime(), server_default=sa.text('CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP'), nullable=False))
    op.create_index(op.f('ix_users_badge_number'), 'users', ['badge_number'], unique=True)

    # 3. Create agencies table
    op.create_table(
        'agencies',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('code', sa.String(length=50), nullable=False),
        sa.Column('name', sa.String(length=255), nullable=False),
        sa.Column('sector', sa.String(length=100), nullable=False),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column('contact_email', sa.String(length=150), nullable=True),
        sa.Column('contact_phone', sa.String(length=50), nullable=True),
        sa.Column('jurisdiction_region', sa.String(length=100), nullable=True),
        sa.Column('is_active', sa.Boolean(), server_default=sa.text('1'), nullable=False),
        sa.Column('created_at', sa.DateTime(), server_default=sa.text('CURRENT_TIMESTAMP'), nullable=False),
        sa.Column('updated_at', sa.DateTime(), server_default=sa.text('CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP'), nullable=False),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_agencies_id'), 'agencies', ['id'], unique=False)
    op.create_index(op.f('ix_agencies_code'), 'agencies', ['code'], unique=True)
    op.create_index(op.f('ix_agencies_name'), 'agencies', ['name'], unique=False)

    # 4. Create departments table
    op.create_table(
        'departments',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('agency_id', sa.Integer(), nullable=False),
        sa.Column('name', sa.String(length=150), nullable=False),
        sa.Column('code', sa.String(length=50), nullable=True),
        sa.Column('head_of_unit', sa.String(length=150), nullable=True),
        sa.Column('is_active', sa.Boolean(), server_default=sa.text('1'), nullable=False),
        sa.Column('created_at', sa.DateTime(), server_default=sa.text('CURRENT_TIMESTAMP'), nullable=False),
        sa.Column('updated_at', sa.DateTime(), server_default=sa.text('CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP'), nullable=False),
        sa.ForeignKeyConstraint(['agency_id'], ['agencies.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_departments_id'), 'departments', ['id'], unique=False)
    op.create_index(op.f('ix_departments_agency_id'), 'departments', ['agency_id'], unique=False)

    # 5. Create reports table
    op.create_table(
        'reports',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('tracking_number', sa.String(length=64), nullable=False),
        sa.Column('access_key_hash', sa.String(length=255), nullable=False),
        sa.Column('title', sa.String(length=255), nullable=False),
        sa.Column('description', sa.Text(), nullable=False),
        sa.Column('category', sa.String(length=50), nullable=False),
        sa.Column('severity', sa.String(length=20), nullable=False),
        sa.Column('urgency', sa.String(length=20), nullable=False),
        sa.Column('status', sa.String(length=30), nullable=False),
        sa.Column('identity_type', sa.String(length=30), nullable=False),
        sa.Column('submission_channel', sa.String(length=40), nullable=False),
        sa.Column('incident_date_start', sa.Date(), nullable=True),
        sa.Column('incident_date_end', sa.Date(), nullable=True),
        sa.Column('incident_location', sa.String(length=255), nullable=True),
        sa.Column('target_agency_id', sa.Integer(), nullable=True),
        sa.Column('target_department_name', sa.String(length=150), nullable=True),
        sa.Column('implicated_persons', sa.Text(), nullable=True),
        sa.Column('estimated_financial_loss', sa.Numeric(precision=15, scale=2), nullable=True),
        sa.Column('public_interest_rationale', sa.Text(), nullable=True),
        sa.Column('protection_requested', sa.Boolean(), server_default=sa.text('0'), nullable=False),
        sa.Column('protection_details', sa.Text(), nullable=True),
        sa.Column('triage_officer_id', sa.Integer(), nullable=True),
        sa.Column('triage_notes', sa.Text(), nullable=True),
        sa.Column('triaged_at', sa.DateTime(), nullable=True),
        sa.Column('ip_hash', sa.String(length=128), nullable=True),
        sa.Column('created_at', sa.DateTime(), server_default=sa.text('CURRENT_TIMESTAMP'), nullable=False),
        sa.Column('updated_at', sa.DateTime(), server_default=sa.text('CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP'), nullable=False),
        sa.ForeignKeyConstraint(['target_agency_id'], ['agencies.id'], ondelete='SET NULL'),
        sa.ForeignKeyConstraint(['triage_officer_id'], ['users.id'], ondelete='SET NULL'),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_reports_id'), 'reports', ['id'], unique=False)
    op.create_index(op.f('ix_reports_tracking_number'), 'reports', ['tracking_number'], unique=True)
    op.create_index(op.f('ix_reports_category'), 'reports', ['category'], unique=False)
    op.create_index(op.f('ix_reports_severity'), 'reports', ['severity'], unique=False)
    op.create_index(op.f('ix_reports_status'), 'reports', ['status'], unique=False)
    op.create_index(op.f('ix_reports_identity_type'), 'reports', ['identity_type'], unique=False)
    op.create_index(op.f('ix_reports_target_agency_id'), 'reports', ['target_agency_id'], unique=False)
    op.create_index(op.f('ix_reports_triage_officer_id'), 'reports', ['triage_officer_id'], unique=False)
    op.create_index(op.f('ix_reports_created_at'), 'reports', ['created_at'], unique=False)

    # 6. Create whistleblower_identities table
    op.create_table(
        'whistleblower_identities',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('report_id', sa.Integer(), nullable=False),
        sa.Column('full_name', sa.String(length=150), nullable=True),
        sa.Column('identification_number', sa.String(length=100), nullable=True),
        sa.Column('email', sa.String(length=150), nullable=True),
        sa.Column('phone_number', sa.String(length=50), nullable=True),
        sa.Column('address', sa.Text(), nullable=True),
        sa.Column('relationship_to_agency', sa.String(length=100), nullable=True),
        sa.Column('employer_name', sa.String(length=150), nullable=True),
        sa.Column('is_confidentiality_agreed', sa.Boolean(), server_default=sa.text('1'), nullable=False),
        sa.Column('created_at', sa.DateTime(), server_default=sa.text('CURRENT_TIMESTAMP'), nullable=False),
        sa.Column('updated_at', sa.DateTime(), server_default=sa.text('CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP'), nullable=False),
        sa.ForeignKeyConstraint(['report_id'], ['reports.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('report_id')
    )
    op.create_index(op.f('ix_whistleblower_identities_id'), 'whistleblower_identities', ['id'], unique=False)
    op.create_index(op.f('ix_whistleblower_identities_report_id'), 'whistleblower_identities', ['report_id'], unique=True)

    # 7. Create report_messages table
    op.create_table(
        'report_messages',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('report_id', sa.Integer(), nullable=False),
        sa.Column('sender_type', sa.String(length=30), nullable=False),
        sa.Column('sender_user_id', sa.Integer(), nullable=True),
        sa.Column('message_text', sa.Text(), nullable=False),
        sa.Column('is_read', sa.Boolean(), server_default=sa.text('0'), nullable=False),
        sa.Column('read_at', sa.DateTime(), nullable=True),
        sa.Column('created_at', sa.DateTime(), server_default=sa.text('CURRENT_TIMESTAMP'), nullable=False),
        sa.ForeignKeyConstraint(['report_id'], ['reports.id'], ondelete='CASCADE'),
        sa.ForeignKeyConstraint(['sender_user_id'], ['users.id'], ondelete='SET NULL'),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_report_messages_id'), 'report_messages', ['id'], unique=False)
    op.create_index(op.f('ix_report_messages_report_id'), 'report_messages', ['report_id'], unique=False)
    op.create_index(op.f('ix_report_messages_sender_user_id'), 'report_messages', ['sender_user_id'], unique=False)
    op.create_index(op.f('ix_report_messages_created_at'), 'report_messages', ['created_at'], unique=False)

    # 8. Create cases table
    op.create_table(
        'cases',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('case_number', sa.String(length=64), nullable=False),
        sa.Column('title', sa.String(length=255), nullable=False),
        sa.Column('synopsis', sa.Text(), nullable=False),
        sa.Column('stage', sa.String(length=40), nullable=False),
        sa.Column('priority', sa.String(length=30), nullable=False),
        sa.Column('outcome', sa.String(length=50), nullable=True),
        sa.Column('lead_investigator_id', sa.Integer(), nullable=True),
        sa.Column('case_manager_id', sa.Integer(), nullable=True),
        sa.Column('target_agency_id', sa.Integer(), nullable=True),
        sa.Column('primary_report_id', sa.Integer(), nullable=True),
        sa.Column('opened_date', sa.Date(), nullable=False),
        sa.Column('target_completion_date', sa.Date(), nullable=True),
        sa.Column('closed_date', sa.Date(), nullable=True),
        sa.Column('findings_summary', sa.Text(), nullable=True),
        sa.Column('corrective_actions', sa.Text(), nullable=True),
        sa.Column('is_confidential', sa.Boolean(), server_default=sa.text('1'), nullable=False),
        sa.Column('created_at', sa.DateTime(), server_default=sa.text('CURRENT_TIMESTAMP'), nullable=False),
        sa.Column('updated_at', sa.DateTime(), server_default=sa.text('CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP'), nullable=False),
        sa.ForeignKeyConstraint(['case_manager_id'], ['users.id'], ondelete='RESTRICT'),
        sa.ForeignKeyConstraint(['lead_investigator_id'], ['users.id'], ondelete='RESTRICT'),
        sa.ForeignKeyConstraint(['primary_report_id'], ['reports.id'], ondelete='SET NULL'),
        sa.ForeignKeyConstraint(['target_agency_id'], ['agencies.id'], ondelete='SET NULL'),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_cases_id'), 'cases', ['id'], unique=False)
    op.create_index(op.f('ix_cases_case_number'), 'cases', ['case_number'], unique=True)
    op.create_index(op.f('ix_cases_stage'), 'cases', ['stage'], unique=False)
    op.create_index(op.f('ix_cases_priority'), 'cases', ['priority'], unique=False)
    op.create_index(op.f('ix_cases_lead_investigator_id'), 'cases', ['lead_investigator_id'], unique=False)
    op.create_index(op.f('ix_cases_case_manager_id'), 'cases', ['case_manager_id'], unique=False)
    op.create_index(op.f('ix_cases_target_agency_id'), 'cases', ['target_agency_id'], unique=False)
    op.create_index(op.f('ix_cases_primary_report_id'), 'cases', ['primary_report_id'], unique=False)

    # 9. Create case_report_links table
    op.create_table(
        'case_report_links',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('case_id', sa.Integer(), nullable=False),
        sa.Column('report_id', sa.Integer(), nullable=False),
        sa.Column('linked_by_id', sa.Integer(), nullable=True),
        sa.Column('link_rationale', sa.String(length=255), nullable=True),
        sa.Column('linked_at', sa.DateTime(), server_default=sa.text('CURRENT_TIMESTAMP'), nullable=False),
        sa.ForeignKeyConstraint(['case_id'], ['cases.id'], ondelete='CASCADE'),
        sa.ForeignKeyConstraint(['linked_by_id'], ['users.id'], ondelete='SET NULL'),
        sa.ForeignKeyConstraint(['report_id'], ['reports.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('case_id', 'report_id', name='uq_case_report')
    )
    op.create_index(op.f('ix_case_report_links_id'), 'case_report_links', ['id'], unique=False)
    op.create_index(op.f('ix_case_report_links_case_id'), 'case_report_links', ['case_id'], unique=False)
    op.create_index(op.f('ix_case_report_links_report_id'), 'case_report_links', ['report_id'], unique=False)

    # 10. Create case_notes table
    op.create_table(
        'case_notes',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('case_id', sa.Integer(), nullable=False),
        sa.Column('author_id', sa.Integer(), nullable=False),
        sa.Column('note_type', sa.String(length=50), nullable=False),
        sa.Column('subject', sa.String(length=255), nullable=False),
        sa.Column('body', sa.Text(), nullable=False),
        sa.Column('interviewee_name', sa.String(length=150), nullable=True),
        sa.Column('interview_date', sa.DateTime(), nullable=True),
        sa.Column('is_restricted', sa.Boolean(), server_default=sa.text('0'), nullable=False),
        sa.Column('created_at', sa.DateTime(), server_default=sa.text('CURRENT_TIMESTAMP'), nullable=False),
        sa.Column('updated_at', sa.DateTime(), server_default=sa.text('CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP'), nullable=False),
        sa.ForeignKeyConstraint(['author_id'], ['users.id'], ondelete='RESTRICT'),
        sa.ForeignKeyConstraint(['case_id'], ['cases.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_case_notes_id'), 'case_notes', ['id'], unique=False)
    op.create_index(op.f('ix_case_notes_case_id'), 'case_notes', ['case_id'], unique=False)
    op.create_index(op.f('ix_case_notes_author_id'), 'case_notes', ['author_id'], unique=False)

    # 11. Create investigation_tasks table
    op.create_table(
        'investigation_tasks',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('case_id', sa.Integer(), nullable=False),
        sa.Column('assigned_to_id', sa.Integer(), nullable=True),
        sa.Column('created_by_id', sa.Integer(), nullable=True),
        sa.Column('title', sa.String(length=200), nullable=False),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column('priority', sa.String(length=30), nullable=False),
        sa.Column('status', sa.String(length=30), nullable=False),
        sa.Column('due_date', sa.Date(), nullable=True),
        sa.Column('completed_at', sa.DateTime(), nullable=True),
        sa.Column('findings_summary', sa.Text(), nullable=True),
        sa.Column('created_at', sa.DateTime(), server_default=sa.text('CURRENT_TIMESTAMP'), nullable=False),
        sa.Column('updated_at', sa.DateTime(), server_default=sa.text('CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP'), nullable=False),
        sa.ForeignKeyConstraint(['assigned_to_id'], ['users.id'], ondelete='SET NULL'),
        sa.ForeignKeyConstraint(['case_id'], ['cases.id'], ondelete='CASCADE'),
        sa.ForeignKeyConstraint(['created_by_id'], ['users.id'], ondelete='SET NULL'),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_investigation_tasks_id'), 'investigation_tasks', ['id'], unique=False)
    op.create_index(op.f('ix_investigation_tasks_case_id'), 'investigation_tasks', ['case_id'], unique=False)
    op.create_index(op.f('ix_investigation_tasks_assigned_to_id'), 'investigation_tasks', ['assigned_to_id'], unique=False)
    op.create_index(op.f('ix_investigation_tasks_status'), 'investigation_tasks', ['status'], unique=False)

    # 12. Create case_referrals table
    op.create_table(
        'case_referrals',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('case_id', sa.Integer(), nullable=False),
        sa.Column('referred_by_id', sa.Integer(), nullable=False),
        sa.Column('recipient_agency', sa.String(length=200), nullable=False),
        sa.Column('external_reference_code', sa.String(length=100), nullable=True),
        sa.Column('referral_date', sa.Date(), nullable=False),
        sa.Column('justification', sa.Text(), nullable=False),
        sa.Column('current_status', sa.String(length=100), nullable=False),
        sa.Column('status_update_notes', sa.Text(), nullable=True),
        sa.Column('created_at', sa.DateTime(), server_default=sa.text('CURRENT_TIMESTAMP'), nullable=False),
        sa.Column('updated_at', sa.DateTime(), server_default=sa.text('CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP'), nullable=False),
        sa.ForeignKeyConstraint(['case_id'], ['cases.id'], ondelete='CASCADE'),
        sa.ForeignKeyConstraint(['referred_by_id'], ['users.id'], ondelete='RESTRICT'),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_case_referrals_id'), 'case_referrals', ['id'], unique=False)
    op.create_index(op.f('ix_case_referrals_case_id'), 'case_referrals', ['case_id'], unique=False)

    # 13. Create evidence_attachments table
    op.create_table(
        'evidence_attachments',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('report_id', sa.Integer(), nullable=True),
        sa.Column('case_id', sa.Integer(), nullable=True),
        sa.Column('title', sa.String(length=255), nullable=False),
        sa.Column('file_name', sa.String(length=255), nullable=False),
        sa.Column('file_path', sa.String(length=500), nullable=False),
        sa.Column('file_size_bytes', sa.Integer(), nullable=False),
        sa.Column('mime_type', sa.String(length=100), nullable=False),
        sa.Column('sha256_hash', sa.String(length=64), nullable=False),
        sa.Column('category', sa.String(length=50), nullable=False),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column('uploaded_by_user_id', sa.Integer(), nullable=True),
        sa.Column('is_uploaded_by_whistleblower', sa.Boolean(), server_default=sa.text('0'), nullable=False),
        sa.Column('is_confidential', sa.Boolean(), server_default=sa.text('1'), nullable=False),
        sa.Column('is_redacted', sa.Boolean(), server_default=sa.text('0'), nullable=False),
        sa.Column('redacted_file_path', sa.String(length=500), nullable=True),
        sa.Column('chain_of_custody_log', sa.Text(), nullable=True),
        sa.Column('created_at', sa.DateTime(), server_default=sa.text('CURRENT_TIMESTAMP'), nullable=False),
        sa.ForeignKeyConstraint(['case_id'], ['cases.id'], ondelete='CASCADE'),
        sa.ForeignKeyConstraint(['report_id'], ['reports.id'], ondelete='CASCADE'),
        sa.ForeignKeyConstraint(['uploaded_by_user_id'], ['users.id'], ondelete='SET NULL'),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_evidence_attachments_id'), 'evidence_attachments', ['id'], unique=False)
    op.create_index(op.f('ix_evidence_attachments_case_id'), 'evidence_attachments', ['case_id'], unique=False)
    op.create_index(op.f('ix_evidence_attachments_report_id'), 'evidence_attachments', ['report_id'], unique=False)
    op.create_index(op.f('ix_evidence_attachments_sha256_hash'), 'evidence_attachments', ['sha256_hash'], unique=False)
    op.create_index(op.f('ix_evidence_attachments_uploaded_by_user_id'), 'evidence_attachments', ['uploaded_by_user_id'], unique=False)

    # 14. Create protection_requests table
    op.create_table(
        'protection_requests',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('report_id', sa.Integer(), nullable=True),
        sa.Column('case_id', sa.Integer(), nullable=True),
        sa.Column('assigned_officer_id', sa.Integer(), nullable=True),
        sa.Column('threat_level', sa.String(length=30), nullable=False),
        sa.Column('threat_source', sa.String(length=255), nullable=True),
        sa.Column('threat_nature', sa.Text(), nullable=False),
        sa.Column('protection_status', sa.String(length=30), nullable=False),
        sa.Column('protective_measures', sa.Text(), nullable=True),
        sa.Column('requested_at', sa.DateTime(), server_default=sa.text('CURRENT_TIMESTAMP'), nullable=False),
        sa.Column('decision_date', sa.DateTime(), nullable=True),
        sa.Column('decision_notes', sa.Text(), nullable=True),
        sa.Column('expiry_date', sa.Date(), nullable=True),
        sa.Column('created_at', sa.DateTime(), server_default=sa.text('CURRENT_TIMESTAMP'), nullable=False),
        sa.Column('updated_at', sa.DateTime(), server_default=sa.text('CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP'), nullable=False),
        sa.ForeignKeyConstraint(['assigned_officer_id'], ['users.id'], ondelete='SET NULL'),
        sa.ForeignKeyConstraint(['case_id'], ['cases.id'], ondelete='SET NULL'),
        sa.ForeignKeyConstraint(['report_id'], ['reports.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_protection_requests_id'), 'protection_requests', ['id'], unique=False)
    op.create_index(op.f('ix_protection_requests_case_id'), 'protection_requests', ['case_id'], unique=False)
    op.create_index(op.f('ix_protection_requests_report_id'), 'protection_requests', ['report_id'], unique=False)
    op.create_index(op.f('ix_protection_requests_assigned_officer_id'), 'protection_requests', ['assigned_officer_id'], unique=False)
    op.create_index(op.f('ix_protection_requests_protection_status'), 'protection_requests', ['protection_status'], unique=False)

    # 15. Create audit_logs table
    op.create_table(
        'audit_logs',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('entity_name', sa.String(length=64), nullable=False),
        sa.Column('entity_id', sa.Integer(), nullable=False),
        sa.Column('action', sa.String(length=40), nullable=False),
        sa.Column('actor_user_id', sa.Integer(), nullable=True),
        sa.Column('actor_identity', sa.String(length=100), nullable=True),
        sa.Column('client_ip_hash', sa.String(length=64), nullable=True),
        sa.Column('user_agent', sa.String(length=255), nullable=True),
        sa.Column('changes_payload', sa.Text(), nullable=True),
        sa.Column('timestamp', sa.DateTime(), server_default=sa.text('CURRENT_TIMESTAMP'), nullable=False),
        sa.ForeignKeyConstraint(['actor_user_id'], ['users.id'], ondelete='SET NULL'),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_audit_logs_id'), 'audit_logs', ['id'], unique=False)
    op.create_index(op.f('ix_audit_logs_entity_name'), 'audit_logs', ['entity_name'], unique=False)
    op.create_index(op.f('ix_audit_logs_entity_id'), 'audit_logs', ['entity_id'], unique=False)
    op.create_index(op.f('ix_audit_logs_action'), 'audit_logs', ['action'], unique=False)
    op.create_index(op.f('ix_audit_logs_actor_user_id'), 'audit_logs', ['actor_user_id'], unique=False)
    op.create_index(op.f('ix_audit_logs_timestamp'), 'audit_logs', ['timestamp'], unique=False)


def downgrade() -> None:
    op.drop_table('audit_logs')
    op.drop_table('protection_requests')
    op.drop_table('evidence_attachments')
    op.drop_table('case_referrals')
    op.drop_table('investigation_tasks')
    op.drop_table('case_notes')
    op.drop_table('case_report_links')
    op.drop_table('cases')
    op.drop_table('report_messages')
    op.drop_table('whistleblower_identities')
    op.drop_table('reports')
    op.drop_table('departments')
    op.drop_table('agencies')

    op.drop_index(op.f('ix_users_badge_number'), table_name='users')
    op.drop_column('users', 'updated_at')
    op.drop_column('users', 'created_at')
    op.drop_column('users', 'is_active')
    op.drop_column('users', 'phone_number')
    op.drop_column('users', 'department')
    op.drop_column('users', 'badge_number')
    op.drop_column('users', 'full_name')

    op.drop_column('roles', 'description')
