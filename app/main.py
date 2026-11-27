import sqlite3
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException

from app.db import initialize_database
from app.models.task import Task
from app.models.user import UserCreate, UserUpdate
from app.repositories import task_repository, user_repository
from app.services import user_service

USER_NOT_FOUND = "Utilisateur non trouvé"
LOGIN_TAKEN = "Ce login est déjà utilisé"
TASK_NOT_FOUND = "Task not found"


@asynccontextmanager
async def lifespan(app: FastAPI):
    initialize_database()
    yield


app = FastAPI(lifespan=lifespan)


@app.get("/")
def read_root():
    return {"message": "Bienvenue sur l'API Demo"}


@app.get("/user")
def read_users():
    return user_repository.get_all_users()


@app.post("/user")
def create(user: UserCreate):
    try:
        return {"id": user_service.create_user(user)}
    except sqlite3.IntegrityError:
        raise HTTPException(status_code=409, detail=LOGIN_TAKEN)


@app.get("/user/{user_id}")
def read_user(user_id: int):
    user = user_repository.get_user_by_id(user_id)
    if user:
        return user
    raise HTTPException(status_code=404, detail=USER_NOT_FOUND)


@app.put("/user/{user_id}")
def update(user_id: int, user: UserUpdate):
    try:
        updated = user_service.update_user(user_id, user)
    except sqlite3.IntegrityError:
        raise HTTPException(status_code=409, detail=LOGIN_TAKEN)
    if updated:
        return {"message": "Utilisateur mis à jour"}
    raise HTTPException(status_code=404, detail=USER_NOT_FOUND)


@app.delete("/user/{user_id}")
def delete(user_id: int):
    if user_repository.delete_user(user_id):
        return {"message": "Utilisateur supprimé"}
    raise HTTPException(status_code=404, detail=USER_NOT_FOUND)


@app.post("/task")
def create_task(task: Task):
    task_repository.create_task(task.description, task.status, task.priority, task.user_id)
    return {"message": "Task created successfully"}


@app.get("/task")
def read_tasks():
    return task_repository.get_tasks()


@app.get("/task/{task_id}")
def read_task(task_id: int):
    task = task_repository.get_task(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail=TASK_NOT_FOUND)
    return task


@app.put("/task/{task_id}")
def update_task(task_id: int, task: Task):
    if task_repository.update_task(task_id, task.description, task.status, task.priority, task.user_id):
        return {"message": "Task updated successfully"}
    raise HTTPException(status_code=404, detail=TASK_NOT_FOUND)


@app.delete("/task/{task_id}")
def delete_task(task_id: int):
    if task_repository.delete_task(task_id):
        return {"message": "Task deleted successfully"}
    raise HTTPException(status_code=404, detail=TASK_NOT_FOUND)
