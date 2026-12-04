from typing import List, Optional

from fastapi import Depends, FastAPI, HTTPException, Query, status
from sqlalchemy.orm import Session

from backend import crud, models, schemas
from backend.database import Base, engine, get_db


Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="DevInsight AI Lite API",
    description="Persistent issue-management backend using FastAPI, SQLAlchemy, and SQLite.",
    version="0.3.0",
)


@app.get("/")
def root():
    return {
        "service": "DevInsight AI Lite API",
        "status": "running",
        "docs": "/docs",
    }


@app.post(
    "/issues",
    response_model=schemas.IssueResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_issue(issue_in: schemas.IssueCreate, db: Session = Depends(get_db)):
    return crud.create_issue(db=db, issue_in=issue_in)


@app.get("/issues", response_model=List[schemas.IssueResponse])
def list_issues(
    status_filter: Optional[schemas.StatusType] = Query(default=None, alias="status"),
    priority_filter: Optional[schemas.PriorityType] = Query(default=None, alias="priority"),
    search: Optional[str] = Query(default=None),
    db: Session = Depends(get_db),
):
    return crud.list_issues(
        db=db,
        status=status_filter,
        priority=priority_filter,
        search=search,
    )


@app.get("/issues/{issue_id}", response_model=schemas.IssueResponse)
def get_issue(issue_id: int, db: Session = Depends(get_db)):
    db_issue = crud.get_issue(db=db, issue_id=issue_id)
    if not db_issue:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Issue with id {issue_id} not found.",
        )
    return db_issue


@app.patch("/issues/{issue_id}", response_model=schemas.IssueResponse)
def update_issue(
    issue_id: int,
    issue_in: schemas.IssueUpdate,
    db: Session = Depends(get_db),
):
    db_issue = crud.update_issue(db=db, issue_id=issue_id, issue_in=issue_in)
    if not db_issue:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Issue with id {issue_id} not found.",
        )
    return db_issue


@app.delete("/issues/{issue_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_issue(issue_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_issue(db=db, issue_id=issue_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Issue with id {issue_id} not found.",
        )
    return None