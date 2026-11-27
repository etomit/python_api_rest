from app.db import get_connection

COLUMNS = "id, description, status, priority, user_id"


def create_task(description, status, priority, user_id):
    with get_connection() as conn:
        cursor = conn.execute(
            "INSERT INTO task (description, status, priority, user_id) VALUES (?, ?, ?, ?)",
            (description, status, priority, user_id),
        )
    return cursor.lastrowid


def get_tasks():
    with get_connection() as conn:
        return [dict(row) for row in conn.execute(f"SELECT {COLUMNS} FROM task")]


def get_task(task_id):
    with get_connection() as conn:
        row = conn.execute(f"SELECT {COLUMNS} FROM task WHERE id = ?", (task_id,)).fetchone()
    return dict(row) if row else None


def update_task(task_id, description, status, priority, user_id):
    with get_connection() as conn:
        cursor = conn.execute(
            "UPDATE task SET description = ?, status = ?, priority = ?, user_id = ? WHERE id = ?",
            (description, status, priority, user_id, task_id),
        )
    return cursor.rowcount > 0


def delete_task(task_id):
    with get_connection() as conn:
        cursor = conn.execute("DELETE FROM task WHERE id = ?", (task_id,))
    return cursor.rowcount > 0
