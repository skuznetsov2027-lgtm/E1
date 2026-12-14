from fastapi import APIRouter, Depends, FastAPI, status
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db

health_router = APIRouter(tags=["System"])


@health_router.get("/health", status_code=status.HTTP_200_OK)
async def health_check(db: AsyncSession = Depends(get_db)) -> dict[str, str]:
    await db.execute(text("SELECT 1"))
    return {"status": "ok", "database": "connected"}


app = FastAPI(title="Project & Task Management System", version="0.1.0")
app.include_router(health_router)
