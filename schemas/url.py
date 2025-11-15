from pydantic import BaseModel, HttpUrl
from datetime import datetime
from typing import Optional


class ShortenRequest(BaseModel):
    url: HttpUrl
    custom_alias: Optional[str] = None
    expire_at: Optional[datetime] = None


class ShortenResponse(BaseModel):
    short_url: str
    alias: str


class URLInfo(BaseModel):
    alias: str
    long_url: str
    clicks: int
    created_at: datetime
    expire_at: Optional[datetime]