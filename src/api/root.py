from fastapi import APIRouter

from src.api.authors import router as authors_router
from src.api.genres import router as genres_router
from src.api.books import router as books_router
from src.api.health import router as health_router

router = APIRouter()
api_router = APIRouter(prefix="/api/v1")

api_router.include_router(authors_router)
api_router.include_router(genres_router)
api_router.include_router(books_router)

router.include_router(api_router)
router.include_router(health_router)