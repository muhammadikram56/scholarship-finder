import requests
from bs4 import BeautifulSoup
from typing import List, Dict
from backend.app.agent.interfaces import ISearchTool, IScraperTool

class MockSearchTool(ISearchTool):
    """
    Mock search tool for testing without API keys.
    """
    def search(self, query: str, limit: int = 5) -> List[str]:
        # Return a fixed set of URLs for testing flow
        return [
            "https://example.com/scholarship-a",
            "https://university.edu/funding/grant-b"
        ]

class DuckDuckGoSearchTool(ISearchTool):
    """
    Real search tool using DuckDuckGo (via a library or scrape).
    For stability in this demo, we might stick to Mock, but here is the placeholder for the real one.
    """
    def search(self, query: str, limit: int = 5) -> List[str]:
        # Implementation would go here, e.g. using ddg-python
        pass

class SimpleScraperTool(IScraperTool):
    """
    Basic web scraper using Requests and BeautifulSoup.
    """
    def extract_content(self, url: str) -> str:
        try:
            if "example.com" in url:
                return "Mock content for Example Scholarship. Criteria: GPA > 3.5, Physics Major. Deadline: 2025-12-01."
            
            # Real request (with timeout and headers to avoid basic bot detection)
            response = requests.get(url, timeout=10, headers={'User-Agent': 'Mozilla/5.0'})
            if response.status_code == 200:
                soup = BeautifulSoup(response.text, 'html.parser')
                # Remove script and style elements
                for script in soup(["script", "style"]):
                    script.decompose()
                return soup.get_text(separator=' ', strip=True)[:10000] # Limit content size
            return ""
        except Exception as e:
            return f"Error scraping {url}: {str(e)}"
