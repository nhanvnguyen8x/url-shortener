from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime


class URL(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    alias: str = Field(index=True, unique=True)
    long_url: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
    expire_at: Optional[datetime] = None
    clicks: int = 0