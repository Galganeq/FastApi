from typing import Union
from fastapi import FastAPI, Body, Response, status, HTTPException, Depends
from pydantic import BaseModel
from typing import Optional, List
from random import randrange
import psycopg2
from psycopg2.extras import RealDictCursor
import time
from sqlalchemy.orm import Session
from . import models, schemas, utils
from .database import engine, get_db
from .routers import post, user, auth, vote
from .config import settings
#models.Base.metadata.create_all(bind=engine) Generuej tables z sqlalchemy, ale już niepotrzebne bo jest alembic
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI()

origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)





my_posts = [{"title":"title of post 1", "content": "content of post 1", "id": 1}, {"title":"Favorite Cuisine", "content": "I am keen of pizza and coffe", "id": 2} ]


# def find_posts(id):
#     for post in my_posts:
#         if post["id"] == id:
#             return post
        

# def find_index_post(id):
#     for i, p in enumerate(my_posts):
#         if p['id'] == id:
#             return i 
        
app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(vote.router)

@app.get("/")
def read_root():
    return {"message":"Hello World"}



 