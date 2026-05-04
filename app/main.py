from fastapi import FastAPI
from app.database import Base, engine
from app.routers import auth, tasks

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Task Tracker API",
    description="A clean REST API for managing tasks with JWT authentication.",
    version="1.0.0",
)

app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(tasks.router, prefix="/tasks", tags=["tasks"])


@app.get("/", tags=["root"])
def root():
    return {"message": "Task Tracker API", "docs": "/docs"}
