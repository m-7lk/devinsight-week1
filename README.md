# DevInsight AI Lite

A simple Python issue-processing utility for validating, searching, sorting, and summarizing issue records.

## Student Info
- **Name:** Malak Ahmad Taleb Ahmad
- **GitHub:** `m-7lk`

## How to Run
1. Open the project folder (`devinsight-week1`) in VS Code or terminal.
2. Make sure Python 3 is installed.
3. Run:
   ```bash
   python app.py ```
   ## Week 03: FastAPI & SQLite Backend
- Implemented backend modules (`config.py`, `database.py`, `models.py`, `schemas.py`, `crud.py`, `main.py`).
- Verified CRUD operations (`POST` 201, `GET` 200, `PATCH` 200, `DELETE` 204) and error handling (`404`, `422`).
- Verified data persistence in `devinsight.db` across server restarts.
- Run server: `python -m uvicorn backend.main:app --reload`