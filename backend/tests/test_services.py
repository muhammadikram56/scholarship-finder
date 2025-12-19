import pytest
from backend.app.services.search_service import MockSearchService

def test_mock_search_service():
    service = MockSearchService()
    results = service.search_scholarships("computer science")
    
    assert len(results) > 0
    assert "title" in results[0]
    assert "url" in results[0]
    assert results[0]["title"] == "Global Excellence Scholarship"
