from typing import Dict, Any
import json
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import PromptTemplate
from backend.app.agent.interfaces import ILLMService
from backend.app.core.config import settings

class GeminiLLMService(ILLMService):
    def __init__(self):
        # Initialize Gemini with API Key from settings
        # Ensure GOOGLE_API_KEY is set in environment or .env
        if not settings.GOOGLE_API_KEY:
            print("WARNING: GOOGLE_API_KEY not found. LLM calls will fail.")
            
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-pro",
            temperature=0.7,
            google_api_key=settings.GOOGLE_API_KEY,
            convert_system_message_to_human=True
        )

    def generate(self, prompt_text: str) -> str:
        try:
            response = self.llm.invoke(prompt_text)
            return response.content
        except Exception as e:
            return f"LLM Generation Error: {str(e)}"

    def extract_json(self, content: str, schema_description: Dict) -> Dict:
        """
        Uses Gemini to extract structured JSON from text.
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
