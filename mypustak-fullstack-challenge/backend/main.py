from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import uvicorn

app = FastAPI(title="MyPustak Post Management API")

# Enable CORS for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Data Models
class PostCreate(BaseModel):
    title: str
    body: str

class Post(BaseModel):
    id: int
    title: str
    body: str

# In-memory storage
posts_db: List[Post] = [
    Post(id=1, title="Hello World", body="My first post"),
    Post(id=2, title="Welcome to MyPustak", body="This is a sample post management app")
]
next_id = 3

# API Endpoints
@app.get("/")
def read_root():
    return {"message": "MyPustak Post Management API"}

@app.get("/posts", response_model=List[Post])
def get_posts():
    """Get all posts"""
    return posts_db

@app.post("/posts", response_model=Post, status_code=201)
def create_post(post: PostCreate):
    """Create a new post"""
    global next_id
    new_post = Post(
        id=next_id,
        title=post.title,
        body=post.body
    )
    posts_db.append(new_post)
    next_id += 1
    return new_post

@app.delete("/posts/{post_id}", status_code=204)
def delete_post(post_id: int):
    """Delete a post by ID"""
    for i, post in enumerate(posts_db):
        if post.id == post_id:
            posts_db.pop(i)
            return
    raise HTTPException(status_code=404, detail="Post not found")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
