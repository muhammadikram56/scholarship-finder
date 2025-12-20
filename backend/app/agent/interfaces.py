from abc import ABC, abstractmethod
from typing import List, Dict, Any

class ISearchTool(ABC):
    """
    Interface for Search Tools (e.g., Google Search, DuckDuckGo).
    Follows DIP: Agent depends on this interface, not specific API wrappers.
    """
    @abstractmethod
    def search(self, query: str, limit: int = 5) -> List[str]:
        """Returns a list of URLs matching the query."""
        pass

class IScraperTool(ABC):
    """
    Interface for Web Extraction Tools.
    """
    @abstractmethod
    def extract_content(self, url: str) -> str:
        """Returns raw text content from the URL."""
        pass

class ILLMService(ABC):
    """
    Interface for LLM interaction (Summarization, Extraction, Generation).
    """
    @abstractmethod
    def generate(self, prompt: str) -> str:
        pass
        
    @abstractmethod
    def extract_json(self, content: str, schema: Dict) -> Dict:
        pass
