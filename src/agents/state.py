from typing import TypedDict, List, Optional

class AgentState(TypedDict):
    patient_text: str
    patient_data: dict  # Extracted entities (Name, Procedure, PolicyID)
    retrieved_docs: List[str]  # Text chunks from RAG
    medical_necessity_check: str # Result of clinical check
    policy_check: str # Result of admin check
    final_decision: str
    final_reason: str
