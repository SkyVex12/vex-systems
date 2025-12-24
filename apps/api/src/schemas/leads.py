from pydantic import BaseModel, EmailStr, Field
from typing import Any, Dict, Optional

class LeadUpsertIn(BaseModel):
    email: EmailStr
    name: Optional[str] = None
    company: Optional[str] = None
    source: Optional[str] = None
    meta: Dict[str, Any] = Field(default_factory=dict)

class LeadOut(BaseModel):
    id: int
    email: EmailStr
    name: Optional[str] = None
    company: Optional[str] = None
    source: Optional[str] = None
    status: str
