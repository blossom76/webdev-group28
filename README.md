# National Whistleblower Reporting and Case Management System

A FastAPI-based backend for whistleblower report intake, identity protection, case management, investigation tasks, inter-agency referrals, evidence tracking, and audit logging.

## Project Structure

- `app/main.py` — FastAPI application entry point and Alembic migration runner
- `app/database.py` — SQLAlchemy engine and session configuration
- `app/model/` — SQLAlchemy ORM models and enums
- `app/schema/` — Pydantic request/response schemas
- `app/service/` — Business logic layer
- `app/controller/` — Controller layer
- `app/route/` — API route definitions (`api_router`)
- `alembic/` — Database migrations
- `test_models.py`, `test_services_controllers_routes.py` — Test suites

## Setup

1. **Create and activate a virtual environment**
   ```bash
   python -m venv env
   # Windows
   env\Scripts\activate
   # macOS/Linux
   source env/bin/activate
   ```

2. **Install dependencies**
   ```bash
   pip install fastapi uvicorn sqlalchemy alembic python-dotenv pydantic pytest
   ```

3. **Configure environment variables**
   Create a `.env` file in the project root with your database connection string:
   ```env
   DATABASE_URL=sqlite:///./whistleblower.db
   ```

4. **Run the application**
   ```bash
   uvicorn app.main:app --reload
   ```
   Interactive API docs will be available at `http://127.0.0.1:8000/docs`.

## Running Tests

```bash
pytest
```
