from typing import Dict, Any
import json
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from backend.app.agent.interfaces import ILLMService
from backend.app.core.config import settings

class OpenAILLMService(ILLMService):
    def __init__(self):
        # Initialize OpenAI with API Key from settings
        if not settings.OPENAI_API_KEY:
            print("WARNING: OPENAI_API_KEY not found. LLM calls will fail.")
            
        self.llm = ChatOpenAI(
            model="gpt-4o",
            temperature=0.7,
            api_key=settings.OPENAI_API_KEY
        )

    def generate(self, prompt_text: str) -> str:
        try:
            response = self.llm.invoke(prompt_text)
            return response.content
        except Exception as e:
            return f"LLM Generation Error: {str(e)}"

    def extract_json(self, content: str, schema_description: Dict) -> Dict:
        """
        Uses OpenAI to extract structured JSON from text.
        """
        prompt = f"""
        You are a data extraction assistant.
        Extract information from the provided text according to the following schema description:
        {json.dumps(schema_description, indent=2)}
        
        Text content:
        {content[:15000]} # Truncate to avoid context limit if needed
        
        Return ONLY valid JSON. Do not include markdown formatting like ```json ... ```.
        If a field is not found, use null.
        """
        
        try:
            response_text = self.generate(prompt)
            # Clean up potential markdown formatting
            cleaned_text = response_text.replace("```json", "").replace("```", "").strip()
            return json.loads(cleaned_text)
        except json.JSONDecodeError:
            print(f"Failed to parse JSON: {response_text}")
            return {} 
        except Exception as e:
            print(f"Extraction Error: {str(e)}")
            return {}
