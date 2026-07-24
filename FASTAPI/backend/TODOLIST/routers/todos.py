from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import Todo
from ..schemas import TodoCreate, TodoResponse

router = APIRouter(prefix="/todos", tags=["Todos"])


@router.post("/", response_model=TodoResponse)
def create_todo(todo: TodoCreate, db: Session = Depends(get_db)):
  # Hardcoded owner_id 1 for simplicity right now
  db_todo = Todo(**todo.dict(), owner_id=1)
  db.add(db_todo)
  db.commit()
  db.refresh(db_todo)
  return db_todo


@router.get("/", response_model=list[TodoResponse])
def get_todos(db: Session = Depends(get_db)):
  return db.query(Todo).all()