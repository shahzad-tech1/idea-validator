"""M6 — Knowledge Base (hybrid RAG retrieval)."""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from shared.app_factory import create_app
from shared.schemas import SearchRequest, SearchResponse

app = create_app("M6 Knowledge Base", version="0.1.0")


@app.post("/search", response_model=SearchResponse)
async def search(request: SearchRequest):
    """Hybrid BM25 + vector search with reranking."""
    # TODO: implement retrieval pipeline
    return SearchResponse(query=request.query, results=[], total_found=0)


@app.get("/")
async def root():
    return {"module": "M6", "description": "Knowledge Base / RAG"}
