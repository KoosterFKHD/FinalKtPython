from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.api.dependencies import get_current_user
from app.db.session import get_db
from app.models.entities import Comment, Task, User
from app.schemas.api import CommentCreate, CommentRead

router = APIRouter(prefix="/tasks/{task_id}/comments", tags=["Comments"])

@router.post("", response_model=CommentRead, status_code=status.HTTP_201_CREATED)
async def add_comment(task_id: int, data: CommentCreate, user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    task = await db.scalar(select(Task).where(Task.id == task_id))
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    comment = Comment(body=data.body, task_id=task_id, author_id=user.id)
    db.add(comment)
    await db.commit()
    await db.refresh(comment)
    return comment

@router.get("", response_model=list[CommentRead])
async def list_comments(task_id: int, user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    result = await db.scalars(select(Comment).where(Comment.task_id == task_id).order_by(Comment.id))
    return list(result)
