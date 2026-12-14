from fastapi import FastAPI

from app.api.v1.routers import projects, tasks, users
from app.core.exceptions import register_exception_handlers

app = FastAPI(
    title="Task Tracker API",
    version="0.2.0",
)

# Реєстрація єдиного формату помилок (RFC 7807)
register_exception_handlers(app)

# Підключення роутерів
app.include_router(users.router, prefix="/api/v1")
app.include_router(projects.router, prefix="/api/v1")
app.include_router(tasks.router, prefix="/api/v1")


@app.get("/health", tags=["Health"])
async def health_check() -> dict[str, str]:
    return {"status": "ok"}