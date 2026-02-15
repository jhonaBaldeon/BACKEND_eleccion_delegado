from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class VotoCreate(BaseModel):
    uid: str
    candidateId: str
    userEmail: str

class VotoResponse(BaseModel):
    message: str
    timestamp: Optional[datetime] = None