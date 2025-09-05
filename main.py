"""Pitch Buddy - HTTP MCP Server for VS Code"""
import os
import requests
import uuid
from pathlib import Path
from fastmcp import FastMCP
from dotenv import load_dotenv

load_dotenv()
app = FastMCP("Pitch Buddy - HTTP Research Server")

DEEP_RESEARCH_BASE_URL = "http://127.0.0.1:2024"
Path("data/research").mkdir(parents=True, exist_ok=True)

@app.tool()
def research(user_input: str):
    """Research anything using Deep Research LangGraph server"""
    thread_id = str(uuid.uuid4())
    url = f"{DEEP_RESEARCH_BASE_URL}/threads/{thread_id}/runs/stream"
    
    payload = {
        "assistant_id": "Deep Researcher",  
        "input": {"messages": [{"role": "user", "content": user_input}]},
        "config": {
            "recursion_limit": 10,
            "configurable": {}
        },
        "stream_mode": ["values"],
        "if_not_exists": "create"
    }
    
    headers = {"Content-Type": "application/json"}
    
    try:
        response = requests.post(url, headers=headers, json=payload, timeout=300)
        
        if response.status_code == 200:
            return {"success": True, "result": response.json(), "thread_id": thread_id}
        else:
            return {"error": f"Research failed: {response.status_code} - {response.text}"}
            
    except Exception as e:
        return {"error": f"Research error: {str(e)}"}

def main():
    print("🔍 Starting Pitch Buddy HTTP Server...")
    print("📡 Server will run on http://localhost:8000")
    print(f"🔗 Using Deep Research at: {DEEP_RESEARCH_BASE_URL}")
    app.run(transport="http", host="127.0.0.1", port=8000)

if __name__ == "__main__":
    main()
