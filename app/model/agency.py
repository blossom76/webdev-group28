from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class Agency(Base):
    """
    Represents a public or private entity, ministry, statutory corporation,
    department, or regulated institution subject to oversight or reports.
    """
    __tablename__ = "agencies"

    id = Column(Integer, primary_key=True, index=True)
    code = Column(String(50), unique=True, index=True, nullable=False)  # e.g., 'MIN-FINANCE', 'HEALTH-AUTH'
    name = Column(String(255), nullable=False, index=True)
    sector = Column(String(100), nullable=False, default="Public Sector")  # e.g., 'Public Administration', 'Judiciary', 'Defense', 'State Enterprise', 'Healthcare'
    description = Column(Text, nullable=True)
    contact_email = Column(String(150), nullable=True)
    contact_phone = Column(String(50), nullable=True)
    jurisdiction_region = Column(String(100), nullable=True)
    is_active = Column(Boolean, default=True, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    # Relationships
    departments = relationship("Department", back_populates="agency", cascade="all, delete-orphan")
    reports = relationship("Report", back_populates="target_agency")
    cases = relationship("CaseFile", back_populates="target_agency")


class Department(Base):
    """
    Represents internal organizational divisions, directorates, or units within an Agency.
    """
    __tablename__ = "departments"

    id = Column(Integer, primary_key=True, index=True)
    agency_id = Column(Integer, ForeignKey("agencies.id", ondelete="CASCADE"), nullable=False, index=True)
    name = Column(String(150), nullable=False)
    code = Column(String(50), nullable=True)
    head_of_unit = Column(String(150), nullable=True)
    is_active = Column(Boolean, default=True, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    # Relationships
    agency = relationship("Agency", back_populates="departments")
