import bcrypt
from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import User
from ..schemas import UserCreate

router = APIRouter(prefix="/auth", tags=["Authentication"])


def hash_password(password: str):
  # Safely encode and truncate to 72 bytes max for bcrypt compatibility
  pwd_bytes = password.encode("utf-8")[:72]
  salt = bcrypt.gensalt()
  return bcrypt.hashpw(pwd_bytes, salt).decode("utf-8")


def verify_password(plain_password, hashed_password):
  pwd_bytes = plain_password.encode("utf-8")[:72]
  return bcrypt.checkpw(pwd_bytes, hashed_password.encode("utf-8"))


@router.post("/signup")
def signup(user: UserCreate, db: Session = Depends(get_db)):
  hashed_pwd = hash_password(user.password)
  new_user = User(email=user.email, hashed_password=hashed_pwd)
  db.add(new_user)
  db.commit()
  db.refresh(new_user)
  return {"message": "User created successfully"}


@router.post("/login")
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db),
):
  user = db.query(User).filter(User.email == form_data.username).first()
  if not user or not verify_password(form_data.password, user.hashed_password):
    raise HTTPException(status_code=400, detail="Incorrect email or password")

  return {"message": "Login successful", "email": user.email}