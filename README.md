## 📂 Main Structure

```text
FASTAPI/
└── backend/
    ├── TODOLIST/
    │   ├── routers/
    │   │   ├── auth.py       # Authentication routes (Signup/Login)
    │   │   └── todos.py      # Todo item management routes
    │   ├── database.py       # SQLAlchemy engine & session setup
    │   ├── main.py           # FastAPI app entry point
    │   ├── models.py         # SQLAlchemy database models
    │   └── schemas.py        # Pydantic data validation schemas
    ├── .env                  # Environment variables (Ignored in Git)
    ├── requirements.txt      # Project dependencies
    └── todo.db               # SQLite database (Ignored in Git)
    └── some practice & .gitignore files   #you can ignore them
