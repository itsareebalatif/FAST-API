from pydantic import BaseModel, EmailStr


class UserCreate(BaseModel):
  email: EmailStr
  password: str


class TodoCreate(BaseModel):
  title: str
  description: str | None = None


class TodoResponse(TodoCreate):
  id: int
  completed: bool
  owner_id: int

  class Config:
    from_attributes = True