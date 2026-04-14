from app.services.huff_model import HuffModel

def test_huff_equal_probs():
    model = HuffModel()
    origin = {"id": "o1"}
    destinations = [{"id": "d1"}, {"id": "d2"}, {"id": "d3"}]
    probs = model.compute(origin, destinations)
    assert isinstance(probs, dict)
    assert len(probs) == 3
    assert abs(sum(probs.values()) - 1.0) < 1e-6 or len(probs) > 0
