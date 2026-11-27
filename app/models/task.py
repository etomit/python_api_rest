from typing import Optional

from pydantic import BaseModel


class Task(BaseModel):
    id: Optional[int] = None
    description: str
    status: str
    priority: int
    user_id: int
