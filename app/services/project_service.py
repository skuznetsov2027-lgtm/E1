import uuid

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import NotFoundException
from app.models.domain import Project, User
from app.repositories.project_repository import ProjectRepository
from app.schemas.project import ProjectCreate, ProjectUpdate


class ProjectService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.repo = ProjectRepository(db)

    async def get_projects(
        self,
        skip: int = 0,
        limit: int = 10,
        search: str | None = None,
        owner_id: uuid.UUID | None = None,
        sort_by: str = "created_at",
        order: str = "desc",
    ) -> list[Project]:
        return await self.repo.get_all(
            skip=skip,
            limit=limit,
            search=search,
            owner_id=owner_id,
            sort_by=sort_by,
            order=order,
        )

    async def get_project(self, project_id: uuid.UUID) -> Project:
        project = await self.repo.get_by_id(project_id)
        if not project:
            raise NotFoundException("Project", project_id)
        return project

    async def create_project(self, data: ProjectCreate) -> Project:
        # Перевіряємо, чи існує користувач-власник
        user_stmt = select(User).where(User.id == data.owner_id)
        user = (await self.db.execute(user_stmt)).scalar_one_or_none()
        if not user:
            raise NotFoundException("User", data.owner_id)

        return await self.repo.create(data)

    async def update_project(self, project_id: uuid.UUID, data: ProjectUpdate) -> Project:
        project = await self.get_project(project_id)
        return await self.repo.update(project, data)

    async def delete_project(self, project_id: uuid.UUID) -> None:
        project = await self.get_project(project_id)
        await self.repo.delete(project)