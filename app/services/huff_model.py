from typing import Dict, Any

class HuffModel:
    def __init__(self, params: Dict[str, Any] = None):
        self.params = params or {}

    def compute(self, origin, destinations):
        """Placeholder Huff model: returns equal probability for each destination."""
        n = len(destinations)
        if n == 0:
            return {}
        prob = 1.0 / n
        return {d.get("id", str(i)): prob for i, d in enumerate(destinations)}
