import sys
import os
sys.path.append(os.getcwd())

try:
    print("Attempting imports...")
    from backend.app.models import StudentProfile
    print("Models imported.")
    from backend.app.agent.state import AgentState
    print("State imported.")
    from backend.app.agent.nodes import AgentNodes
    print("Nodes imported.")
    print("Success!")
except Exception as e:
    print(f"Import Error: {e}")
    import traceback
    traceback.print_exc()
