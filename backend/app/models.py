from pydantic import BaseModel, Field, EmailStr
from typing import List, Optional, Dict, Any
from enum import Enum
from datetime import datetime
import uuid

# --- Enums (Value Objects) ---
class DegreeLevel(str, Enum):
    BACHELORS = "Bachelors"
    MASTERS = "Masters"
    PHD = "PhD"

class ApplicationStatus(str, Enum):
    FOUND = "Found"
    PROCESSING = "Processing" # Analyzing/Extracting
    MATCHED = "Matched"       # Good fit
    REJECTED = "Rejected"     # Not a fit
    DRAFTING = "Drafting"     # Generating docs
    COMPLETED = "Completed"

class MatchConfidence(str, Enum):
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"

# --- Domain Entities ---

class BaseEntity(BaseModel):
    """Base class for all persistent entities."""
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)

class StudentProfile(BaseEntity):
    """
    Represents the user/student applying for scholarships.
    SRP: Encapsulates student data and preferences.
    """
    name: str
    email: EmailStr
    target_degree: DegreeLevel
    gpa: float
    major: str
    target_countries: List[str] = []
    universities_of_interest: List[str] = []
    research_interests: List[str] = []
    achievements: List[str] = []
    cv_text: Optional[str] = None # For calculating fit/extracting info

class Scholarship(BaseEntity):
    """
    Represents a scholarship opportunity.
    Contains both raw extracted data and analysis results.
    """
    title: str
    provider: str
    description: str
    url: str
    deadline: Optional[datetime] = None
    
    # Eligibility Data (Extracted)
    eligibility_criteria: Dict[str, Any] = Field(default_factory=dict)
    min_gpa: Optional[float] = None
    required_degree: Optional[DegreeLevel] = None
    target_majors: List[str] = []
    funding_type: Optional[str] = None # Full, Partial
    
    # Match Analysis (Computed by Agent)
    match_score: float = 0.0 # 0.0 to 1.0
    match_confidence: MatchConfidence = MatchConfidence.LOW
    match_reasoning: str = "" # Explanation from LLM why it fits/doesn't fit
    
    def is_expired(self) -> bool:
        if not self.deadline:
            return False
        return datetime.now() > self.deadline

class ApplicationPackage(BaseEntity):
    """
    Represents the generated output for a specific scholarship application.
    Computed result of the 'Generation' phase.
    """
    scholarship_id: str
    student_id: str
    status: ApplicationStatus = ApplicationStatus.FOUND
    
    # Generated Content
    sop_content: Optional[str] = None
    cover_letter_content: Optional[str] = None
    
    # Action Plan
    checklist: List[str] = []
    missing_documents: List[str] = []
    
    # Communication
    email_drafts: Dict[str, str] = {} # e.g., {'inquiry': '...', 'ref_request': '...'}

