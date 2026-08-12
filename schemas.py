# what is schemas
# These are the Pydantic models used to validate API data.

"""
create different blueprints(schemmass) like

class createtodo 
class updatetodo
class see todo

"""

from pydantic import BaseModel


class TodoCreate(BaseModel):
    title: str
    description: str | None = None


class TodoUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    completed: bool | None = None


class TodoResponse(BaseModel):
    id: int
    title: str
    description: str | None
    completed: bool

    class Config:
        from_attributes = True