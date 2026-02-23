from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

comments = []

class CommentCreate(BaseModel):
    post_id: int
    text: str

@router.get("/")
def get_comments():
    return {"count": len(comments), "comments": comments}

@router.post("/")
def create_comment(data: CommentCreate):
    comment = {"id": len(comments) + 1, **data.model_dump()}
    comments.append(comment)
    return {"created": comment}
