from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes import artists, events, health, uploads
from app.utils.logging import configure_logging

configure_logging()

app = FastAPI(title="Event Intelligence Engine API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router)
app.include_router(uploads.router)
app.include_router(events.router)
app.include_router(artists.router)
