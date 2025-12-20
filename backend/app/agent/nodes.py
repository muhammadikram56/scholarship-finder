from typing import Dict, Any
from backend.app.agent.state import AgentState
from backend.app.agent.interfaces import ISearchTool, IScraperTool, ILLMService
from backend.app.models import Scholarship, ApplicationStatus

class AgentNodes:
    """
    Container for Graph Nodes.
    Follows Dependency Injection for tools.
    """
    def __init__(self, search_tool: ISearchTool, scraper_tool: IScraperTool, llm_service: ILLMService):
        self.search_tool = search_tool
        self.scraper_tool = scraper_tool
        self.llm_service = llm_service

    def search_node(self, state: AgentState) -> Dict:
        """
        Step 1: Search for scholarship URLs based on profile.
        """
        query = state.get("search_query")
        # Enhance query with profile info if needed
        print(f"--- Node: Searching for '{query}' ---")
        
        urls = self.search_tool.search(query, limit=3)
        return {"found_urls": urls, "current_step": "Search Completed"}

    def extract_node(self, state: AgentState) -> Dict:
        """
        Step 2: Visit URLs and extract structured data.
        """
        urls = state.get("found_urls", [])
        scholarships = []
        raw_data = []
        
        print(f"--- Node: Extracting from {len(urls)} URLs ---")
        
        for url in urls:
            content = self.scraper_tool.extract_content(url)
            if not content:
                continue
                
            # Define schema for extraction
            schema = {
                "title": "Scholarship Title",
                "provider": "Provider Name",
                "description": "Brief description",
                "deadline": "YYYY-MM-DD or null",
                "eligibility": "List of criteria",
                "min_gpa": "Float or null",
                "major": "Target Major"
            }
            
            extracted = self.llm_service.extract_json(content, schema)
            
            # Create Scholarship Object
            # Handle date parsing safely in real app
            s = Scholarship(
                title=extracted.get("title", "Unknown"),
                provider=extracted.get("provider", "Unknown"),
                description=extracted.get("description", ""),
                url=url,
                eligibility_criteria={"raw": extracted.get("eligibility")},
                min_gpa=extracted.get("min_gpa"),
                # deadline parsing logic would go here
            )
            scholarships.append(s)
            raw_data.append(extracted)

        return {"scholarships": scholarships, "raw_scholarship_data": raw_data, "current_step": "Extraction Completed"}
    
    def filter_node(self, state: AgentState) -> Dict:
        """
        Step 3: Filter scholarships based on Student Profile.
        """
        scholarships = state.get("scholarships", [])
        profile = state.get("student_profile")
        
        print(f"--- Node: Filtering {len(scholarships)} scholarships ---")
        
        # Simple rule-based filtering (can be enhanced with LLM)
        for s in scholarships:
            s.match_score = 0.5 # Default
            # Example logic:
            if s.min_gpa and profile.gpa >= s.min_gpa:
                s.match_score += 0.3
            
            s.match_reasoning = f"Analyzed against profile GPA {profile.gpa}"
            
        return {"scholarships": scholarships, "current_step": "Filtering Completed"}
