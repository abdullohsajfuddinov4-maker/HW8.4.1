from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

tags = []

class TagCreate(BaseModel):
    name: str

@router.get("/")
def get_tags():
    return {"count": len(tags), "tags": tags}

@router.post("/")
def create_tag(data: TagCreate):
    tag = {"id": len(tags) + 1, **data.model_dump()}
    tags.append(tag)
    return {"created": tag}
