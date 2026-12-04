from datetime import datetime, timezone
from typing import List, Optional

from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from backend.models import Issue
from backend.schemas import IssueCreate, IssueUpdate


def create_issue(db: Session, issue_in: IssueCreate) -> Issue:
    db_issue = Issue(
        title=issue_in.title,
        description=issue_in.description or "",
        priority=issue_in.priority,
        status=issue_in.status,
    )
    try:
        db.add(db_issue)
        db.commit()
        db.refresh(db_issue)
        return db_issue
    except SQLAlchemyError:
        db.rollback()
        raise


def list_issues(
    db: Session,
    status: Optional[str] = None,
    priority: Optional[str] = None,
    search: Optional[str] = None,
) -> List[Issue]:
    query = db.query(Issue)

    if status:
        query = query.filter(Issue.status == status)
    if priority:
        query = query.filter(Issue.priority == priority)
    if search and search.strip():
        pattern = f"%{search.strip()}%"
        query = query.filter(
            (Issue.title.ilike(pattern)) | (Issue.description.ilike(pattern))
        )

    return query.order_by(Issue.id.asc()).all()


def get_issue(db: Session, issue_id: int) -> Optional[Issue]:
    return db.query(Issue).filter(Issue.id == issue_id).first()


def update_issue(db: Session, issue_id: int, issue_in: IssueUpdate) -> Optional[Issue]:
    db_issue = get_issue(db, issue_id)
    if not db_issue:
        return None

    update_data = issue_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_issue, field, value)

    db_issue.updated_at = datetime.now(timezone.utc)

    try:
        db.commit()
        db.refresh(db_issue)
        return db_issue
    except SQLAlchemyError:
        db.rollback()
        raise


def delete_issue(db: Session, issue_id: int) -> bool:
    db_issue = get_issue(db, issue_id)
    if not db_issue:
        return False

    try:
        db.delete(db_issue)
        db.commit()
        return True
    except SQLAlchemyError:
        db.rollback()
        raise