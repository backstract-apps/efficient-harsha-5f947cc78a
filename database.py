

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-6abfdc24f4074a89bb8abd5a13879e3a-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Njg5OTg2NjYsInAiOnsicm9hIjp7Im5zIjpbIjVjOTBmZDljLTQ4MzQtNDMwNy05MmQxLWM4NzE5ZTVlYTk3ZSJdfSwicnciOnsibnMiOlsiNWM5MGZkOWMtNDgzNC00MzA3LTkyZDEtYzg3MTllNWVhOTdlIl19fSwicmlkIjoiZTY2NDVlNTQtYTI3Zi00ODhkLWI2ZDItMDEzNmZiNDk5OTVjIn0.yTesMD62r4DiTQiskEYof_ND3du6JUuwMc6NGx_C57ktCmCid77p47dTugEJwDPW9MCQ0wJgJSssQtzWDJvUDw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

