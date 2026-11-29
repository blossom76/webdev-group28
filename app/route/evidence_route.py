from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schema.evidence import EvidenceCreate, EvidenceUpdate, EvidenceOut
from app.schema.common import PaginatedResponse, DeleteResponse
from app.controller.evidence_controller import evidence_controller

router = APIRouter(prefix="/evidence", tags=["Evidence & Forensics"])

@router.post("", response_model=EvidenceOut, status_code=status.HTTP_201_CREATED)
def upload_evidence_metadata(obj_in: EvidenceCreate, db: Session = Depends(get_db)):
    """Register evidence item with SHA-256 chain-of-custody checksum."""
    return evidence_controller.create(db, obj_in)

@router.get("", response_model=PaginatedResponse[EvidenceOut])
def get_evidence_paginated(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    search: Optional[str] = Query(None),
    db: Session = Depends(get_db)
):
    """Get paginated evidence records."""
    return evidence_controller.get_paginated(
        db, page=page, page_size=page_size, search=search
    )

@router.get("/realtime-search", response_model=List[EvidenceOut])
def realtime_search_evidence(
    q: str = Query(..., min_length=1),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """Real-time search across evidence titles, descriptions, and file hashes."""
    return evidence_controller.search_realtime(db, query_str=q, limit=limit)

@router.get("/hash/{sha256_hash}", response_model=EvidenceOut)
def get_evidence_by_hash(sha256_hash: str, db: Session = Depends(get_db)):
    """Verify evidence integrity by SHA-256 cryptographic hash."""
    return evidence_controller.get_by_sha256(db, sha256_hash)

@router.get("/by-report/{report_id}", response_model=List[EvidenceOut])
def get_evidence_for_report(report_id: int, db: Session = Depends(get_db)):
    """Retrieve all evidence attached to a report."""
    return evidence_controller.get_by_report(db, report_id)

@router.get("/by-case/{case_id}", response_model=List[EvidenceOut])
def get_evidence_for_case(case_id: int, db: Session = Depends(get_db)):
    """Retrieve all evidence registered in a case dossier."""
    return evidence_controller.get_by_case(db, case_id)

@router.get("/{id}", response_model=EvidenceOut)
def get_evidence_by_id(id: int, db: Session = Depends(get_db)):
    """Retrieve evidence by ID."""
    return evidence_controller.get_by_id(db, id)

@router.put("/{id}", response_model=EvidenceOut)
def update_evidence(
    id: int, obj_in: EvidenceUpdate, db: Session = Depends(get_db)
):
    """Update evidence metadata, classification, or chain of custody."""
    return evidence_controller.update(db, id, obj_in)

@router.delete("/{id}", response_model=DeleteResponse)
def delete_evidence(id: int, db: Session = Depends(get_db)):
    """Delete evidence item by ID."""
    return evidence_controller.delete(db, id)

@router.delete("", response_model=DeleteResponse)
def delete_all_evidence(db: Session = Depends(get_db)):
    """Delete all evidence records."""
    return evidence_controller.delete_all(db)
