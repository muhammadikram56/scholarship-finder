from abc import ABC, abstractmethod
from typing import List, Optional, Dict
from backend.app.models import Scholarship, StudentProfile, ApplicationPackage

class ISearchService(ABC):
    """
    Interface for searching scholarships.
    Implementations could be Tavily, Google Search, Mock, etc.
    """
    @abstractmethod
    def search_scholarships(self, query: str, limit: int = 5) -> List[Dict[str, Any]]:
        pass

class IExtractorService(ABC):
    """
    Interface for extracting structured data from unstructured sources.
    """
    @abstractmethod
    def extract_details(self, url: str) -> Scholarship:
        pass

class IMatchingService(ABC):
    """
    Interface for matching students to scholarships.
    """
    @abstractmethod
    def match_score(self, student: StudentProfile, scholarship: Scholarship) -> float:
        pass

class IGeneratorService(ABC):
    """
    Interface for generating application documents.
    """
    @abstractmethod
    def generate_sop(self, student: StudentProfile, scholarship: Scholarship) -> str:
        pass
