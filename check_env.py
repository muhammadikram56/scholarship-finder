import sys
import os

# Add current directory to path so we can import backend modules
sys.path.append(os.getcwd())

print(f"Current CWD: {os.getcwd()}")
print(f"Directory listing: {os.listdir('.')}")

try:
    from dotenv import load_dotenv
    loaded = load_dotenv()
    print(f"load_dotenv() returned: {loaded}")
    
    # Check os.environ directly
    print(f"os.environ['OPENAI_API_KEY']: {os.environ.get('OPENAI_API_KEY')}")

    from backend.app.core.config import settings
    print(f"Settings OPENAI_API_KEY: {settings.OPENAI_API_KEY}")
    
except Exception as e:
    print(f"Error: {e}")
