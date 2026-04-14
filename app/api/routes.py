from fastapi import APIRouter
from . import simulation, llm

router = APIRouter()
router.include_router(simulation.router, prefix="/simulation", tags=["simulation"])
router.include_router(llm.router, prefix="/llm", tags=["llm"])
