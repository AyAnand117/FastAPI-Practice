from contextlib import asynccontextmanager
from fastapi import FastAPI
from database import create_table
from routes.reviews import router as reviews_router

@asynccontextmanager #helps to run things asynchronouosly and manage the context side-by-side
async def lifespan(app:FastAPI):
    print("Lifespan started")
    create_table()
    print("Database tables created")
    yield
    # shutdown:cleanup here
    print("Shutting down the app")

app = FastAPI(
    title= "Rangmanch Reviews API",
    description= "Theatre reviews API for Pune Rangmanch",
    lifespan=lifespan
)

app.include_router(reviews_router)

@app.get("/")
def root():
    return {"message":"Welcome to the Rangmanch review API"}