from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from database import get_db
import models
from duckduckgo_search import DDGS

router = APIRouter(prefix="/search", tags=["Search"])

class SearchRequest(BaseModel):
    query: str

@router.post("/")
def perform_search(request: SearchRequest, db: Session = Depends(get_db)):
    results = []
    try:
        with DDGS() as ddgs:
            # We grab a few results
            res = list(ddgs.text(request.query, max_results=10))
            for item in res:
                # Check if exists to avoid UNIQUE constraint failed if already searched
                existing = db.query(models.SearchResult).filter(models.SearchResult.url == item.get("href")).first()
                if not existing:
                    db_item = models.SearchResult(
                        query=request.query,
                        title=item.get("title", ""),
                        url=item.get("href", ""),
                        description=item.get("body", "")
                    )
                    db.add(db_item)
                results.append(item)
            db.commit()
    except Exception as e:
        return {"error": str(e), "results": []}
    
    return {"query": request.query, "results": results}
