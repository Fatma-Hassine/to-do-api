"""API To-Do List : ajouter et afficher des tâches."""

from itertools import count

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="To-Do API", version="0.1.0")


class TaskIn(BaseModel):
    """Données envoyées par le client."""

    title: str = Field(min_length=1, max_length=100)
    done: bool = False


class Task(TaskIn):
    """Tâche enregistrée, avec son identifiant."""

    id: int


# Stockage en mémoire : les tâches sont perdues au redémarrage.
tasks: dict[int, Task] = {}
next_id = count(1)


def find_task(task_id: int) -> Task:
    """Renvoie la tâche demandée, ou une erreur 404 si elle n'existe pas."""
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    return tasks[task_id]


@app.post("/tasks", status_code=201)
async def create_task(data: TaskIn) -> Task:
    """Ajoute une tâche et la renvoie avec son identifiant."""
    task = Task(id=next(next_id), **data.model_dump())
    tasks[task.id] = task
    return task


@app.get("/tasks")
async def list_tasks() -> list[Task]:
    """Renvoie toutes les tâches."""
    return list(tasks.values())


@app.get("/tasks/{task_id}")
async def get_task(task_id: int) -> Task:
    """Renvoie une seule tâche."""
    return find_task(task_id)
