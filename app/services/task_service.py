import uuid
from app.models.domain import Task, TaskPriority, User, UserRole
from app.repositories.task_repository import TaskRepository


class PermissionDeniedError(Exception):
    pass


class TaskService:
    def __init__(self, task_repo: TaskRepository) -> None:
        self.task_repo = task_repo

    async def create_task(
        self,
        current_user: User,
        project_id: uuid.UUID,
        title: str,
        description: str | None = None,
        priority: TaskPriority = TaskPriority.MEDIUM,
    ) -> Task:
        if current_user.role not in (UserRole.ADMIN, UserRole.PROJECT_MANAGER):
            raise PermissionDeniedError("Only admins or project managers can create tasks.")
        task = Task(
            project_id=project_id,
            title=title,
            description=description,
            priority=priority,
        )
        return await self.task_repo.create(task)
