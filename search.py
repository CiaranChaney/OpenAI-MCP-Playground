from typing import List, Optional
from openai import OpenAI


def search_vector_store(client: OpenAI, vector_store_id: str, query: str, top_k: int = 1) -> Optional[object]:
    """Search the vector store and return either the top result string or a list of result strings.

    Returns:
      - If top_k == 1: the top result string or None when no results.
      - If top_k > 1: a list of up to top_k result strings (may be empty).
    """
    results = client.vector_stores.search(vector_store_id=vector_store_id, query=query)

    data = getattr(results, "data", []) or []
    contents: List[str] = [getattr(r, "content", None) or "" for r in data]

    if top_k == 1:
        return contents[0] if contents else None
    return contents[:top_k]
