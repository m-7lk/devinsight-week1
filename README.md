# DevInsight AI Lite

## Student Info
- **Name:** Malak Ahmad Taleb Ahmad
- **GitHub:** `m-7lk`

## Week 1: Issue Processing Utility
- Validating, searching, sorting, and summarizing issue records (`app.py`).
- Run:
  `python app.py`

## Week 2: System Design
- Architecture and design documentation (`WEEK2_DESIGN.md`).

## Week 3: FastAPI & SQLite Backend
- Implemented backend modules (`backend/config.py`, `backend/database.py`, `backend/models.py`, `backend/schemas.py`, `backend/crud.py`, `backend/main.py`).
- Verified CRUD operations (`POST` 201, `GET` 200, `PATCH` 200, `DELETE` 204) and error handling (`404`, `422`).
- Verified data persistence in `devinsight.db` across server restarts.
- Run server:
  `python -m uvicorn backend.main:app --reload`