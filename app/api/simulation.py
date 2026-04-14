from fastapi import APIRouter
from app.schemas.request import SimulationRequest
from app.schemas.response import SimulationResponse
from app.services.simulation_service import SimulationService

router = APIRouter()

@router.post("/run", response_model=SimulationResponse)
async def run_simulation(req: SimulationRequest):
    svc = SimulationService()
    result = svc.run(req)
    return result
