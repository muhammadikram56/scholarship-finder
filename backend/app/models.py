from pydantic import BaseModel, Field, EmailStr
from typing import List, Optional, Dict, Any
from enum import Enum
from datetime import datetime
import uuid

# Enums for strong typing
class DegreeLevel(str, Enum):
    BACHELORS = "Bachelors"
    MASTERS = "Masters"
    PHD = "PhD"

class ApplicationStatus(str, Enum):
    FOUND = "Found"
    ANALYZING = "Analyzing"
    DRAFTING = "Drafting"
    COMPLETED = "Completed"

# Base Entity Class
class BaseEntity(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    created_at: datetime = Field(default_factory=datetime.now)

# --- Domain Entites ---

class StudentProfile(BaseEntity):
    """
    Represents the user/student applying for scholarships.
    SRP: Handles only student data.
    """
    name: str
    email: EmailStr
    target_degree: DegreeLevel
    gpa: float
    major: str
    universities_of_interest: List[str] = []
    research_interests: List[str] = []
    achievements: List[str] = []

class Scholarship(BaseEntity):
    """
    Represents a scholarship opportunity.
    """
    title: str
    provider: str
    description: str
    url: str
    deadline: Optional[datetime] = None
    eligibility_criteria: Dict[str, Any] = Field(default_factory=dict, description="Structured criteria for matching")
    benefits: List[str] = []
    
    def is_expired(self) -> bool:
        if not self.deadline:
            return False
        return datetime.now() > self.deadline

class ApplicationPackage(BaseEntity):
    """
    Represents the generated output for a specific scholarship application.
    """
    scholarship_id: str
    student_id: str
    status: ApplicationStatus = ApplicationStatus.FOUND
    sop_draft: Optional[str] = None
    checklist: List[str] = []
    email_drafts: Dict[str, str] = {}
