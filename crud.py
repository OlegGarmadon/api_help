from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update, delete
from .models import Task
from .schemas import TaskCreate
async def create_task(db: AsyncSession, title: str) -> Task:
task = Task(title=title)
db.add(task)
await db.commit()
await db.refresh(task)
return task
async def get_tasks(db: AsyncSession):
result = await db.execute(select(Task).order_by(Task.id.desc()))
return result.scalars().all()
async def toggle_task(db: AsyncSession, task_id: int) -> Task | None:
task = await db.get(Task, task_id)
if not task:
return None
task.done = not task.done
await db.commit()
await db.refresh(task)
return task
async def delete_task(db: AsyncSession, task_id: int) -> bool: result = await db.execute(delete(Task).where(Task.id == task_id)) await db.commit() return result.rowcount > 0