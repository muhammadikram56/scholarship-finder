from typing import List, Dict, Any
from backend.app.services.interfaces import ISearchService

class MockSearchService(ISearchService):
    """
    Mock implementation of search service for testing/development.
    """
    def search_scholarships(self, query: str, limit: int = 5) -> List[Dict[str, Any]]:
        # Return dummy data matching the expected schema
        return [
            {
                "title": "Global Excellence Scholarship",
                "url": "https://example.com/scholarship1",
                "snippet": "Full tuition coverage for international students with high GPA."
            },
            {
                "title": "AI Research Grant",
                "url": "https://example.com/scholarship2",
                "snippet": "Funding for PhD students in Artificial Intelligence."
            }
        ]
