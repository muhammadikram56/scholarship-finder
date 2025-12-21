import requests
import time
import sys

BASE_URL = "http://localhost:8000/api/v1"

def test_agent_workflow():
    print("Testing Agent Workflow via API...")
    
    # 1. Start Agent
    payload = {
        "profile": {
            "name": "Test User",
            "email": "test@example.com",
            "target_degree": "Masters",
            "gpa": 3.5,
            "major": "Computer Science"
        },
        "query": "Masters Computer Science Scholarships"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/agent/run", json=payload)
        response.raise_for_status()
        data = response.json()
        run_id = data["run_id"]
        print(f"Agent started. Run ID: {run_id}")
    except Exception as e:
        print(f"Failed to start agent: {e}")
        return False

    # 2. Poll Status
    status = "Queued"
    while status not in ["Completed", "Failed"]:
        time.sleep(2)
        try:
            res_status = requests.get(f"{BASE_URL}/agent/status/{run_id}")
            res_status.raise_for_status()
            status_data = res_status.json()
            status = status_data["status"]
            print(f"Status: {status}, Progress: {status_data.get('progress')}%")
            
            if status == "Failed":
                error_msg = status_data.get('error')
                print(f"Agent execution failed: {error_msg}")
                with open("failure_details.txt", "w", encoding="utf-8") as f:
                    f.write(error_msg)
                return False
                
        except Exception as e:
            print(f"Polling failed: {e}")
            return False
            
    # 3. Verify Results
    scholarships = status_data.get("scholarships", [])
    print(f"Workflow completed. Found {len(scholarships)} scholarships.")
    return True

if __name__ == "__main__":
    if test_agent_workflow():
        print("Integration Test PASSED")
        sys.exit(0)
    else:
        print("Integration Test FAILED")
        sys.exit(1)
