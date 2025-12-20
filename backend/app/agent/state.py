from typing import TypedDict, List, Dict, Annotated
from backend.app.models import StudentProfile, Scholarship, ApplicationPackage
import operator

# Using Annotated with operator.add allows us to append to lists in the state
# instead of overwriting them when nodes update the state.

class AgentState(TypedDict):
    """
    State object passed between nodes in the LangGraph workflow.
    """
    # Inputs
    student_profile: StudentProfile
    search_query: str
    
    # Internal Processing
    found_urls: Annotated[List[str], operator.add]
    visited_urls: Annotated[List[str], operator.add]
    
    # Outcomes
    raw_scholarship_data: Annotated[List[Dict], operator.add] # Extracted JSONs
    scholarships: Annotated[List[Scholarship], operator.add] # Processed Models
    
    # Final Output
    application_packages: Annotated[List[ApplicationPackage], operator.add]
    
    # Flow Control
    errors: List[str]
    current_step: str
