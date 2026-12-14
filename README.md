# Інформаційна система керування проєктами та задачами

Вебзастосунок для організації командної роботи за канбан-дошками: створення проєктів, розподіл задач за статусами (`todo`, `in_progress`, `done`), призначення виконавців, контроль термінів, коментування та робота із вкладеннями.

## Технологічний стек
* **Мова та фреймворк:** Python 3.12, FastAPI
* **ORM та міграції:** SQLAlchemy 2.0 (Async), Alembic
* **База даних:** SQLite (`aiosqlite`) / PostgreSQL (`asyncpg`)
* **Якість коду:** Ruff (лінтер та форматер), Mypy (статична типізація)

## Архітектура проєкту
Застосунок побудовано за багатошаровою архітектурою з чітким розподілом відповідальностей:
* `app/api/` — контролери (маршрутизація HTTP-запитів та валідація вхідних даних).
* `app/services/` — сервісний шар (бізнес-логіка та перевірка прав доступу за ролями).
* `app/repositories/` — шар доступу до даних (ізольовані запити до БД через ORM).
* `app/models/` — опис сутностей предметної області (SQLAlchemy ORM).

## ER-діаграма моделі даних

```mermaid
erDiagram
    USER ||--o{ PROJECT : "owns"
    PROJECT ||--o{ TASK : "contains"
    USER ||--o{ TASK : "assigned_to"
    TASK ||--o{ COMMENT : "has"
    USER ||--o{ COMMENT : "writes"
    TASK ||--o{ ATTACHMENT : "has"
    USER ||--o{ ATTACHMENT : "uploads"

    USER {
        uuid id PK
        string email UK
        string password_hash
        string full_name
        enum role "admin, project_manager, member"
        timestamp created_at
    }
    PROJECT {
        uuid id PK
        string name
        text description
        uuid owner_id FK
        timestamp created_at
    }
    TASK {
        uuid id PK
        uuid project_id FK
        uuid assignee_id FK
        string title
        text description
        enum status "todo, in_progress, done"
        enum priority "low, medium, high"
        timestamp due_date
        int position
        timestamp created_at
    }
    COMMENT {
        uuid id PK
        uuid task_id FK
        uuid author_id FK
        text content
        timestamp created_at
    }
    ATTACHMENT {
        uuid id PK
        uuid task_id FK
        uuid uploader_id FK
        string file_name
        string storage_key
        int size_bytes
        timestamp uploaded_at
    }
```

## Локальний запуск з нуля

1. **Клонування репозиторію та створення віртуального середовища:**
   ```bash
   python -m venv .venv
   # Windows (PowerShell):
   .venv\Scripts\Activate.ps1
   # Linux / macOS:
   source .venv/bin/activate
   ```

2. **Встановлення залежностей:**
   ```bash
   pip install fastapi "uvicorn[standard]" "sqlalchemy[asyncio]" aiosqlite alembic pydantic-settings ruff mypy
   ```

3. **Налаштування змінних середовища:**
   Скопіюйте `.env.example` у `.env`:
   ```bash
   cp .env.example .env
   ```

4. **Застосування міграцій бази даних:**
   ```bash
   python -m alembic upgrade head
   ```

5. **Запуск сервера:**
   ```bash
   python -m uvicorn app.main:app --reload
   ```
   * Перевірка стану (Healthcheck): `GET http://127.0.0.1:8000/health`
   * Інтерактивна документація API (Swagger): `http://127.0.0.1:8000/docs`

## Перевірка якості коду
```bash
python -m ruff format --check .
python -m ruff check .
python -m mypy app
```