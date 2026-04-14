import math


def haversine(a, b):
    # placeholder: expects dicts with lat/lon
    try:
        lat1, lon1 = a.get('lat'), a.get('lon')
        lat2, lon2 = b.get('lat'), b.get('lon')
        # very rough calculation
        return math.hypot(lat2 - lat1, lon2 - lon1)
    except Exception:
        return None
