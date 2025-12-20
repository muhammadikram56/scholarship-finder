from backend.app.agent.nodes import AgentNodes
from backend.app.agent.state import AgentState
from backend.app.models import StudentProfile, DegreeLevel
from backend.app.agent.interfaces import ISearchTool, IScraperTool, ILLMService
import sys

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

def run_verification():
    print("Starting verification...")
    nodes = AgentNodes(MockTestSearchTool(), MockTestScraperTool(), MockTestLLMService())
    
    profile = StudentProfile(
        name="John Doe", email="john@example.com", target_degree=DegreeLevel.MASTERS,
        gpa=3.5, major="CS"
    )
    state = AgentState(
        student_profile=profile, search_query="CS Masters Scholarships",
        found_urls=[], visited_urls=[], scholarships=[],
        raw_scholarship_data=[], application_packages=[], errors=[], current_step="Start"
    )
    
    # 1. Search
    print("Testing Search Node...")
    res_search = nodes.search_node(state)
    if res_search["found_urls"] == ["http://test.com/1"]:
        print("Search Node: PASS")
        state["found_urls"] = res_search["found_urls"]
    else:
        print(f"Search Node: FAIL {res_search}")
        
    # 2. Extract
    print("Testing Extract Node...")
    res_extract = nodes.extract_node(state)
    if len(res_extract["scholarships"]) == 1 and res_extract["scholarships"][0].title == "Test Grant":
        print("Extract Node: PASS")
        state["scholarships"] = res_extract["scholarships"]
    else:
        print(f"Extract Node: FAIL {res_extract}")

    # 3. Filter
    print("Testing Filter Node...")
    res_filter = nodes.filter_node(state)
    score = res_filter["scholarships"][0].match_score
    if score > 0:
        print(f"Filter Node: PASS (Score: {score})")
    else:
        print(f"Filter Node: FAIL (Score: {score})")

if __name__ == "__main__":
    run_verification()
