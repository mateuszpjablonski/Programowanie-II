import os
from typing import List, Optional
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from models import Base, Task

class Database:
    def __init__(self, db_url: Optional[str]=None):
        self.db_url = db_url or "sqlite:///data.db"
        self.engine = create_engine(self.db_url, connect_args={'check_same_thread': False})
        self.SessionLocal = sessionmaker(bind=self.engine)
        Base.metadata.create_all(self.engine)

    def _session(self) -> Session:
        return self.SessionLocal()

    def add_task(self, title: str, description: str='') -> Task:
        session = self._session()
        task = Task(title=title, description=description)
        session.add(task)
        session.commit()
        session.refresh(task)
        session.close()
        return task

    def list_tasks(self, include_completed: bool=True) -> List[Task]:
        session = self._session()
        if include_completed:
            tasks = session.query(Task).order_by(Task.created_at.desc()).all()
        else:
            tasks = session.query(Task).filter_by(completed=False).order_by(Task.created_at.desc()).all()
        session.close()
        return tasks

    def set_completed(self, task_id: int, completed: bool=True) -> bool:
        session = self._session()
        task = session.get(Task, task_id)
        if not task:
            session.close()
            return False
        task.completed = completed
        session.commit()
        session.close()
        return True

    def delete_task(self, task_id: int) -> bool:
        session = self._session()
        task = session.get(Task, task_id)
        if not task:
            session.close()
            return False
        session.delete(task)
        session.commit()
        session.close()
        return True
