from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

posts = []

class PostCreate(BaseModel):
    title: str
    content: str

@router.get("/")
def get_posts():
    return {"count": len(posts), "posts": posts}

@router.post("/")
def create_post(data: PostCreate):
    post = {"id": len(posts) + 1, **data.model_dump()}
    posts.append(post)
    return {"created": post}
