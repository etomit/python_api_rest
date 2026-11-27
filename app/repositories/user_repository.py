from app.db import get_connection

# Le mot de passe (haché) n'est jamais renvoyé par l'API.
PUBLIC_COLUMNS = "id, login, name"


def get_all_users():
    with get_connection() as conn:
        return [dict(row) for row in conn.execute(f"SELECT {PUBLIC_COLUMNS} FROM user")]


def get_user_by_id(user_id):
    with get_connection() as conn:
        row = conn.execute(f"SELECT {PUBLIC_COLUMNS} FROM user WHERE id = ?", (user_id,)).fetchone()
    return dict(row) if row else None


def create_user(login, password_hash, name):
    with get_connection() as conn:
        cursor = conn.execute(
            "INSERT INTO user (login, password, name) VALUES (?, ?, ?)",
            (login, password_hash, name),
        )
    return cursor.lastrowid


def update_user(user_id, login, password_hash, name):
    with get_connection() as conn:
        cursor = conn.execute(
            "UPDATE user SET login = ?, password = ?, name = ? WHERE id = ?",
            (login, password_hash, name, user_id),
        )
    return cursor.rowcount > 0


def delete_user(user_id):
    with get_connection() as conn:
        cursor = conn.execute("DELETE FROM user WHERE id = ?", (user_id,))
    return cursor.rowcount > 0
