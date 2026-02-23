from fastapi import FastAPI
from routers import posts, comments, tags

app = FastAPI(title="Project Blog")

app.include_router(posts.router, prefix="/posts", tags=["Posts"])
app.include_router(comments.router, prefix="/comments", tags=["Comments"])
app.include_router(tags.router, prefix="/tags", tags=["Tags"])
