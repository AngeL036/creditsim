from fastapi import FastAPI
from contextlib import asynccontextmanager

from app.database import engine, Base
from app.routes import simulate
from fastapi.middleware.cors import CORSMiddleware

@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # frontend
    allow_credentials=True,
    allow_methods=["*"],   # incluye OPTIONS
    allow_headers=["*"],
)



app.include_router(simulate.router)

@app.get("/health")
def health():
    return {"status": "ok"}

