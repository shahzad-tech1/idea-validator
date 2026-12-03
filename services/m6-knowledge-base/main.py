"""M6: lexical retrieval from configured source cards."""

from fastapi import HTTPException

from services.shared.app_factory import create_app
from services.shared.schemas import SearchRequest, SearchResponse
from services.workflow_providers import search_cards

app = create_app("M6 Knowledge Base", version="0.1.0")


@app.post("/search", response_model=SearchResponse)
def search(request: SearchRequest) -> SearchResponse:
    """Lexical retrieval from configured source cards, capped at 20 results."""
    try:
        return search_cards(request)
    except OSError as error:
        raise HTTPException(503, "KB source data unavailable or invalid") from error
    except ValueError as error:
        raise HTTPException(422, str(error)) from error


@app.get("/")
async def root():
    return {"module": "M6", "description": "Knowledge Base / RAG"}
