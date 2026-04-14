# Small collection of helper tools for agents

def summarize(text: str, max_len: int = 200) -> str:
    return text[:max_len]
