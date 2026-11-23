from datetime import datetime

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="linkvault")

# 假装这是数据库，先用列表存着
LINKS = [
    {"id": 1, "url": "https://fastapi.tiangolo.com", "title": "FastAPI 文档", "created_at": "2026-11-20T10:00:00"},
    {"id": 2, "url": "https://docs.python.org/3/", "title": "Python 文档", "created_at": "2026-11-20T11:00:00"},
    {"id": 3, "url": "https://github.com", "title": "GitHub", "created_at": "2026-11-20T12:00:00"},
]


class Link(BaseModel):
    id: int
    url: str
    title: str
    created_at: datetime
    
    
@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/links/count")
def count_links():
    return {"count": len(LINKS)}


@app.get("/links", response_model=list[Link])
def list_links(limit: int = 10, offset: int = 0):
    return LINKS[offset : offset + limit]


@app.get("/links/{link_id}", response_model=Link)
def get_link(link_id: int):
    for link in LINKS:
        if link["id"] == link_id:
            return link
    raise HTTPException(status_code=404, detail="Link not found")