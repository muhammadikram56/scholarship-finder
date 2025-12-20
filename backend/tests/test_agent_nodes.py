import pytest
from backend.app.agent.nodes import AgentNodes
from backend.app.agent.state import AgentState
from backend.app.models import StudentProfile, DegreeLevel
from backend.app.agent.interfaces import ISearchTool, IScraperTool, ILLMService

# --- Mocks ---

class MockTestSearchTool(ISearchTool):
    def search(self, query: str, limit: int = 5):
        return ["http://test.com/1"]

class MockTestScraperTool(IScraperTool):
    def extract_content(self, url: str):
        return "Scholarship Title: Test Grant. Req: GPA 3.0"

class MockTestLLMService(ILLMService):
    def generate(self, prompt: str):
        return "Generated Text"
    
    def extract_json(self, content: str, schema: dict):
        return {
            "title": "Test Grant",
            "provider": "Test Foundation",
            "min_gpa": 3.0,
            "eligibility": "GPA 3.0"
        }

# --- Tests ---

@pytest.fixture
def agent_nodes():
    return AgentNodes(MockTestSearchTool(), MockTestScraperTool(), MockTestLLMService())

@pytest.fixture
def base_state():
    profile = StudentProfile(
        name="John Doe",
        email="john@example.com",
        target_degree=DegreeLevel.MASTERS,
        gpa=3.5,
        major="CS"
    )
    return AgentState(
        student_profile=profile,
        search_query="CS Masters Scholarships",
        found_urls=[],
        visited_urls=[],
        scholarships=[],
        raw_scholarship_data=[],
        application_packages=[],
        errors=[],
        current_step="Start"
    )

def test_search_node(agent_nodes, base_state):
    result = agent_nodes.search_node(base_state)
    assert "found_urls" in result
    assert result["found_urls"] == ["http://test.com/1"]
    assert result["current_step"] == "Search Completed"

def test_extract_node(agent_nodes, base_state):
    # Setup state with URLs
    base_state["found_urls"] = ["http://test.com/1"]
    result = agent_nodes.extract_node(base_state)
    
    assert "scholarships" in result
    assert len(result["scholarships"]) == 1
    assert result["scholarships"][0].title == "Test Grant"

def test_filter_node(agent_nodes, base_state):
    # Setup state with Scholarships
    from backend.app.models import Scholarship
    s = Scholarship(title="Test", provider="Prov", description="Desc", url="url", min_gpa=3.0)
    base_state["scholarships"] = [s]
    
    result = agent_nodes.filter_node(base_state)
    # Profile GPA is 3.5, Req is 3.0 -> Should have positive match score
    assert result["scholarships"][0].match_score > 0
