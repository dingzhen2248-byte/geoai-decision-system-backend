from pydantic import BaseModel
from typing import Any, Dict

class SimulationRequest(BaseModel):
    origin: Dict[str, Any]
    params: Dict[str, Any] = {}

class LLMRequest(BaseModel):
    prompt: str
