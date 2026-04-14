from pydantic import BaseModel
from typing import Any, Dict

class SimulationResponse(BaseModel):
    result: Dict[str, float]

class LLMResponse(BaseModel):
    response: str
