from fastapi import FastAPI,HTTPException,File,UploadFile,Form,Depends
from app.schemas import postCreate
from app.db import *
from sqlalchemy.ext.asyncio import AsyncSession
from contextlib import asynccontextmanager
from sqlalchemy import select

@asynccontextmanager
async def lifespan(app:FastAPI):
    await init_db()
    yield

app = FastAPI(lifespan=lifespan)

# @app.get("/hello-world")
# def hello_world():
#     return {"message" : "hello world bro "}



@app.post("/upload")
async def upload_file(
    filem: UploadFile = File(...),
    caption: str = Form(""),
    session: AsyncSession = Depends(get_async_session)
):
    post = Post(
        caption = caption,
        url = "dummy url",
        file_type="photo",
        file_name="dummy name "

    )
    session.add(post)
    await session.commit()
    await session.refresh(post)
    return post



@app.get("/feed")
async def get_feed(
    session: AsyncSession = Depends(get_async_session)
):
    result = await session.execute(select(Post).order_by(Post.created_at.desc()))
    posts = [row[0] for row in result.all()]

    posts_data =[]
    for post in posts:
        posts_data.append(
            {
                "id": str(post.id),
                "caption": post.caption,
                "url":post.url,
                "file_type": post.file_type,
                "file_name" : post.file_name,
                "created_at":post.created_at.isoformat()

            }
        )

    return {"posts" : posts_data}
    









































 

# text_posts={
    
#     1: {"title": "new post","content":"cool test post"},
#     2: {"title": "new post2","content":"cool test post2"}, 
#     3: {"title": "new post2","content":"cool test post2"},  
#     4: {"title": "new post2","content":"cool test post2"}  

#             }

# @app.get("/posts")
# def get_all_posts(limit: int = None):
#     if limit:
#         return list(text_posts.values())[:limit]
#     return text_posts

# @app.get("/posts/{id}")
# def specify_posts(id: int) ->  list[postCreate]:
#     if id not in text_posts:
#         raise HTTPException(status_code=404,detail="post not found")

#     return text_posts.get(id)

# @app.post("/posts")
# def create_post(post: postCreate) -> postCreate:
#     new_post = {"title": post.title,"content": post.content}
#     text_posts[max(text_posts.keys())+ 1] = new_post
#     return new_post
 