from sqlalchemy.orm import Session

from app.models import Task
from app.schemas import TaskCreate, TaskUpdate


def create_task(db: Session, task_data: TaskCreate) -> Task:
    """Create and save a new task in the database."""
    task = Task(
        title=task_data.title,
        description=task_data.description,
        status=task_data.status.value,
    )
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


def get_tasks(db: Session) -> list[Task]:
    """Return all tasks ordered by ID."""
    return db.query(Task).order_by(Task.id).all()


def get_task_by_id(db: Session, task_id: int) -> Task | None:
    """Return a single task by ID, or None if it does not exist."""
    return db.query(Task).filter(Task.id == task_id).first()


def update_task(db: Session, task: Task, task_data: TaskUpdate) -> Task:
    """Update an existing task with the provided fields."""
    updates = task_data.model_dump(exclude_unset=True)
    for field, value in updates.items():
        if field == "status" and value is not None:
            setattr(task, field, value.value)
        else:
            setattr(task, field, value)

    db.commit()
    db.refresh(task)
    return task


def delete_task(db: Session, task: Task) -> None:
    """Delete an existing task from the database."""
    db.delete(task)
    db.commit()
