import uuid

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import NotFoundException
from app.models.domain import Task, TaskPriority, TaskStatus, User
from app.repositories.project_repository import ProjectRepository
from app.repositories.task_repository import TaskRepository
from app.schemas.task import TaskCreate, TaskUpdate


class TaskService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.repo = TaskRepository(db)
        self.project_repo = ProjectRepository(db)

    async def get_tasks(
        self,
        skip: int = 0,
        limit: int = 10,
        project_id: uuid.UUID | None = None,
        status: TaskStatus | None = None,
        priority: TaskPriority | None = None,
        assignee_id: uuid.UUID | None = None,
        sort_by: str = "position",
        order: str = "asc",
    ) -> list[Task]:
        return await self.repo.get_all(
            skip=skip,
            limit=limit,
            project_id=project_id,
            status=status,
            priority=priority,
            assignee_id=assignee_id,
            sort_by=sort_by,
            order=order,
        )

    async def get_task(self, task_id: uuid.UUID) -> Task:
        task = await self.repo.get_by_id(task_id)
        if not task:
            raise NotFoundException("Task", task_id)
        return task

    async def create_task(self, data: TaskCreate) -> Task:
        # Перевіряємо існування проєкту
        project = await self.project_repo.get_by_id(data.project_id)
        if not project:
            raise NotFoundException("Project", data.project_id)

        # Якщо вказано виконавця, перевіряємо чи він існує
        if data.assignee_id:
            user_stmt = select(User).where(User.id == data.assignee_id)
            user = (await self.db.execute(user_stmt)).scalar_one_or_none()
            if not user:
                raise NotFoundException("User", data.assignee_id)

        return await self.repo.create(data)

    async def update_task(self, task_id: uuid.UUID, data: TaskUpdate) -> Task:
        task = await self.get_task(task_id)
        if data.assignee_id:
            user_stmt = select(User).where(User.id == data.assignee_id)
            user = (await self.db.execute(user_stmt)).scalar_one_or_none()
            if not user:
                raise NotFoundException("User", data.assignee_id)

        return await self.repo.update(task, data)

    async def delete_task(self, task_id: uuid.UUID) -> None:
        task = await self.get_task(task_id)
        await self.repo.delete(task)