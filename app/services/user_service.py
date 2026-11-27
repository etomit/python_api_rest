from app.models.user import UserCreate, UserUpdate
from app.repositories import user_repository
from app.services.hashing import hash_password


def create_user(user: UserCreate) -> int:
    return user_repository.create_user(user.login, hash_password(user.password), user.name)


def update_user(user_id: int, user: UserUpdate) -> bool:
    return user_repository.update_user(user_id, user.login, hash_password(user.password), user.name)
