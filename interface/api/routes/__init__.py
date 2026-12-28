from fastapi import APIRouter
from .prospecting import router as prospecting_router
from .database import router as database_router
from .export import router as export_router

router = APIRouter()
router.include_router(prospecting_router)
router.include_router(database_router)
router.include_router(export_router)
