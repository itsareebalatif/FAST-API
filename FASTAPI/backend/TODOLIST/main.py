from TODOLIST.database import Base, engine
from TODOLIST.routers import auth, todos
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

# 1. Initialize the FastAPI app first!
app = FastAPI(title="Todo FastAPI App")

# 2. Create database tables automatically on startup
Base.metadata.create_all(bind=engine)

'''
# Middleware 
#we are right now just testing with swagger so no need for it..
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], #this allow all ->you can put specific 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
'''

# 4. Custom Error Handler Example
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
  return JSONResponse(
      status_code=500, content={"message": "An unexpected error occurred."}
  )


# 5. Include your Routers (now that 'app' exists)
app.include_router(auth.router)
app.include_router(todos.router)


# 6. Root endpoint
@app.get("/")
def root():
  return {"message": "Welcome to the Todo API! Go to /docs for Swagger UI."}