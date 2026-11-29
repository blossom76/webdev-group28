from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schema.case_referral import (
    CaseReferralCreate, CaseReferralUpdate, CaseReferralOut
)
from app.schema.common import PaginatedResponse, DeleteResponse
from app.controller.case_referral_controller import case_referral_controller

router = APIRouter(prefix="/case-referrals", tags=["Case Referrals"])

@router.post("", response_model=CaseReferralOut, status_code=status.HTTP_201_CREATED)
def create_referral(obj_in: CaseReferralCreate, db: Session = Depends(get_db)):
    """Refer a case to an external statutory body (DPP, Police, Anti-Corruption)."""
    return case_referral_controller.create(db, obj_in)

@router.get("", response_model=PaginatedResponse[CaseReferralOut])
def get_referrals_paginated(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    search: Optional[str] = Query(None),
    db: Session = Depends(get_db)
):
    """Get paginated external case referrals."""
    return case_referral_controller.get_paginated(
        db, page=page, page_size=page_size, search=search
    )

@router.get("/realtime-search", response_model=List[CaseReferralOut])
def realtime_search_referrals(
    q: str = Query(..., min_length=1),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """Real-time search across external agency referrals."""
    return case_referral_controller.search_realtime(db, query_str=q, limit=limit)

@router.get("/by-case/{case_id}", response_model=List[CaseReferralOut])
def get_referrals_for_case(case_id: int, db: Session = Depends(get_db)):
    """Retrieve all external referrals for a case."""
    return case_referral_controller.get_referrals_for_case(db, case_id)

@router.get("/{id}", response_model=CaseReferralOut)
def get_referral_by_id(id: int, db: Session = Depends(get_db)):
    """Retrieve referral by ID."""
    return case_referral_controller.get_by_id(db, id)

@router.put("/{id}", response_model=CaseReferralOut)
def update_referral(
    id: int, obj_in: CaseReferralUpdate, db: Session = Depends(get_db)
):
    """Update referral feedback status or notes."""
    return case_referral_controller.update(db, id, obj_in)

@router.delete("/{id}", response_model=DeleteResponse)
def delete_referral(id: int, db: Session = Depends(get_db)):
    """Delete referral by ID."""
    return case_referral_controller.delete(db, id)

@router.delete("", response_model=DeleteResponse)
def delete_all_referrals(db: Session = Depends(get_db)):
    """Delete all case referrals."""
    return case_referral_controller.delete_all(db)
