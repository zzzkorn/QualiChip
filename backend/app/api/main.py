from fastapi import APIRouter

from app.api.routes import challenge_modes

api_router = APIRouter()
api_router.include_router(challenge_modes.router)
