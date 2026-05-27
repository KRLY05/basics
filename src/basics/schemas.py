from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional


class MessageData(BaseModel):
    user: str
    message: str
    timestamp: Optional[datetime] = Field(default=None)
