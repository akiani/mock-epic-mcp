"""Pydantic models for patient data."""
from pydantic import BaseModel
from datetime import date
from typing import List, Optional


class Demographics(BaseModel):
    """Patient demographics."""
    name: str
    date_of_birth: date
    mrn: str
    gender: str
    phone: Optional[str] = None
    email: Optional[str] = None
    address: Optional[str] = None


class Allergy(BaseModel):
    """Patient allergy information."""
    id: str
    allergen: str
    reaction: str
    severity: str
    recorded_date: date


class Medication(BaseModel):
    """Patient medication information."""
    id: str
    name: str
    status: str  # active, discontinued, completed
    start_date: date
    end_date: Optional[date] = None
    instructions: str
    prescriber: Optional[str] = None


class Attachment(BaseModel):
    """Attachment metadata for clinical notes."""
    id: str
    filename: str
    type: str  # text/plain for .txt files
    description: str


class ClinicalNote(BaseModel):
    """Clinical note information."""
    id: str
    date: date
    type: str  # Progress Note, Discharge Summary, etc.
    provider: str
    summary: str
    content: str
    attachments: List[Attachment] = []


class LabComponent(BaseModel):
    """Individual lab test component."""
    component: str
    value: str
    unit: str
    reference_range: str
    status: Optional[str] = None  # normal, high, low


class LabResult(BaseModel):
    """Laboratory test results."""
    id: str
    date: date
    test_name: str
    ordering_provider: str
    results: List[LabComponent]


class VitalSigns(BaseModel):
    """Patient vital signs."""
    id: str
    date: date
    blood_pressure: Optional[str] = None
    heart_rate: Optional[int] = None
    temperature: Optional[float] = None
    respiratory_rate: Optional[int] = None
    oxygen_saturation: Optional[int] = None
    weight: Optional[float] = None  # lbs
    height: Optional[float] = None  # inches
    bmi: Optional[float] = None


class Condition(BaseModel):
    """Patient condition/diagnosis information."""
    id: str
    name: str
    status: str  # active, resolved, inactive
    onset_date: date
    resolved_date: Optional[date] = None
    severity: Optional[str] = None  # mild, moderate, severe
    notes: Optional[str] = None


class Procedure(BaseModel):
    """Medical procedure information."""
    id: str
    date: date
    name: str
    provider: str
    indication: str
    outcome: str
    location: Optional[str] = None
