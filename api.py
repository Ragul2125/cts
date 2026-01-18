from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from src.agents.graph import app as agent_app
import uvicorn
import os

app = FastAPI(title="Prior Authorization Agent API")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for dev
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class PatientRequest(BaseModel):
    patient_text: str

@app.post("/analyze")
async def analyze_patient(request: PatientRequest):
    try:
        initial_state = {"patient_text": request.patient_text}
        result = agent_app.invoke(initial_state)
        
        return {
            "decision": result.get("final_decision"),
            "reason": result.get("final_reason"),
            "full_state": result # Optional: return full state for debugging
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
def health_check():
    return {"status": "ok"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
