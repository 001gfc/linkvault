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


class LinkCreate(BaseModel):
    url:str
    title:str



class LinkUpdate(BaseModel):
    url: str | None = None
    title: str | None = None

@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/links/count")
def count_links():
    return {"count": len(LINKS)}


@app.get("/links", response_model=list[Link])
def list_links(limit: int = 10, offset: int = 0):
    return LINKS[offset : offset + limit]


@app.post("/links",response_model=Link,status_code=201)
def create_link(date: LinkCreate):
    new_id = max([link["id"] for link in LINKS], default=0) + 1
    new_link = {
        "id": new_id,
        "url": date.url,
        "title": date.title,
        "created_at": datetime.now().isoformat(),
    }
    LINKS.append(new_link)
    return new_link


@app.get("/links/{link_id}", response_model=Link)
def get_link(link_id: int):
    for link in LINKS:
        if link["id"] == link_id:
            return link
    raise HTTPException(status_code=404, detail="Link not found")


@app.patch("/links/{link_id}",response_model=Link)
def update_link(link_id:int,data:LinkUpdate):
    for link in LINKS:
        if link["id"] == link_id:
            if data.url is not None:
                link["url"] = data.url
            if data.title is not None:
                    link["title"] = data.title
            return link
    raise HTTPException(status_code=404, detail="link not found")


@app.delete("/links/{link_id}",status_code=204)
def delete_link(link_id:int):
    for index,link in enumerate(LINKS):
        if link["id"] == link_id:
            LINKS.pop(index)
            return 
    raise HTTPException(status_code=404,detail="link not found")
          