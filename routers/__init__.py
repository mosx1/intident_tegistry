from fastapi import APIRouter
from routers import incidents


router = APIRouter()
router.include_router(incidents.router)