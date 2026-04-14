from app.services.huff_model import HuffModel
from app.schemas.request import SimulationRequest
from app.schemas.response import SimulationResponse

class SimulationService:
    def run(self, req: SimulationRequest) -> SimulationResponse:
        # very small placeholder workflow
        h = HuffModel()
        # placeholder: fake destinations
        destinations = [{"id": "d1"}, {"id": "d2"}]
        probs = h.compute(req.origin, destinations)
        return SimulationResponse(result=probs)
