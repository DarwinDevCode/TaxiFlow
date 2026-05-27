from fastapi import APIRouter
from app.api.v1.endpoints import auth, trips, statistics

api_router = APIRouter(prefix="/api/v1")

# Incluir routers de endpoints
api_router.include_router(auth.router)
api_router.include_router(trips.router)
api_router.include_router(statistics.router)

