"""
UI server for evaluation results
"""

from fastapi import FastAPI
from typing import List, Dict, Any

app = FastAPI()

@app.get("/results")
async def get_results() -> List[Dict[str, Any]]:
    """Get evaluation results"""
    return []

@app.post("/results")
async def add_result(result: Dict[str, Any]):
    """Add evaluation result"""
    return {"status": "ok"}

