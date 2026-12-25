from fastapi import APIRouter, Depends
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from app.api.dependencies import require_role
from app.db.session import get_db
from app.models.entities import Task, User, UserRole

router = APIRouter(prefix="/admin", tags=["Admin"])

@router.get("/stats")
async def stats(user: User = Depends(require_role(UserRole.ADMIN)), db: AsyncSession = Depends(get_db)):
    users_count = await db.scalar(select(func.count(User.id)))
    tasks_count = await db.scalar(select(func.count(Task.id)))
    return {"users": users_count, "tasks": tasks_count}
