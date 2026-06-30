from uuid import UUID, uuid4
from datetime import datetime

from sqlmodel import SQLModel, Field, Column
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.ext.mutable import MutableList

from models.run import Run

class Prompt(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    project_id: UUID = Field(foreign_key="project.id")
    name: str
    parent_id: UUID | None = Field(foreign_key="prompt.id", default=None)
    content: str
    runs: list[UUID] = Field(
        sa_column=Column(MutableList.as_mutable(JSONB)), default_factory=UUID
    )
    created_at: datetime = Field(default_factory=datetime.utcnow)
