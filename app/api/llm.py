from fastapi import APIRouter
from app.schemas.request import LLMRequest
from app.schemas.response import LLMResponse
from app.agents.llm_agent import LLMAgent

router = APIRouter()

@router.post("/ask", response_model=LLMResponse)
async def ask_llm(req: LLMRequest):
    agent = LLMAgent()
    resp = agent.ask(req.prompt)
    return {"response": resp}
