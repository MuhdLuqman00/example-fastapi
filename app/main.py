from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from . import models
from .database import engine
from .routers import post, user, auth, vote
from .config import Settings


settings = Settings()

#models.Base.metadata.create_all(bind=engine) # create the database tables using sqlalchemy without alembic

# Create a FastAPI instance
app = FastAPI()

origins = ["*"] # Allow all origins('https://google.com')  for CORS

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,  # You can specify allowed origins here
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    )

app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(vote.router)

@app.get("/")
def root():
    return {"message": "Welcome to the FastAPI application!!!"}


