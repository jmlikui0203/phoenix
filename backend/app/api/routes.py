from fastapi import APIRouter

from app.api.v1 import health, inspections

api_router = APIRouter()
api_router.include_router(health.router, tags=["health"])
api_router.include_router(inspections.router, prefix="/inspections", tags=["inspections"])
