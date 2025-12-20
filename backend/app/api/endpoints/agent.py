from fastapi import APIRouter, BackgroundTasks, HTTPException
from pydantic import BaseModel
from typing import Dict, Any
import uuid
from datetime import datetime

from backend.app.models import StudentProfile, ApplicationPackage, Scholarship
from backend.app.agent.graph import create_scholarship_agent_graph
from backend.app.agent.state import AgentState

router = APIRouter()

# In-memory storage for demo purposes
# In production, use Redis or SQL DB
jobs: Dict[str, Dict[str, Any]] = {}

class AgentRunRequest(BaseModel):
    profile: StudentProfile
    query: str

class AgentRunResponse(BaseModel):
    run_id: str
    message: str

def run_agent_background(run_id: str, profile: StudentProfile, query: str):
    """
    Background task to execute local LangGraph agent.
    """
    try:
        jobs[run_id]["status"] = "Searching"
        jobs[run_id]["logs"].append({"time": str(datetime.now()), "message": "Starting background search..."})
        
        # Initialize Graph
        app = create_scholarship_agent_graph()
        
        # Initial State
        initial_state = AgentState(
            student_profile=profile,
            search_query=query,
            found_urls=[],
            visited_urls=[],
            scholarships=[],
            raw_scholarship_data=[],
            application_packages=[],
            errors=[],
            current_step="Start"
        )
        
        # Run Graph
        # invoke returns the final state
        jobs[run_id]["status"] = "Processing"
        final_state = app.invoke(initial_state)
        
        # Store Results
        jobs[run_id]["scholarships"] = final_state.get("scholarships", [])
        jobs[run_id]["status"] = "Completed"
        jobs[run_id]["progress"] = 100
        jobs[run_id]["logs"].append({"time": str(datetime.now()), "message": "Workflow completed successfully."})
        
    except Exception as e:
        jobs[run_id]["status"] = "Failed"
        jobs[run_id]["error"] = str(e)
        jobs[run_id]["logs"].append({"time": str(datetime.now()), "message": f"Error: {str(e)}"})

@router.post("/run", response_model=AgentRunResponse)
async def run_agent(request: AgentRunRequest, background_tasks: BackgroundTasks):
    run_id = str(uuid.uuid4())
    
    # Initialize Job State
    jobs[run_id] = {
        "status": "Queued",
        "progress": 0,
        "logs": [{"time": str(datetime.now()), "message": "Request received."}],
        "scholarships": []
    }
    
    # Start Background Task
    background_tasks.add_task(run_agent_background, run_id, request.profile, request.query)
    
    return AgentRunResponse(run_id=run_id, message="Agent workflow started.")

@router.get("/status/{run_id}")
async def get_run_status(run_id: str):
    if run_id not in jobs:
        raise HTTPException(status_code=404, detail="Run ID not found")
    
    return jobs[run_id]
