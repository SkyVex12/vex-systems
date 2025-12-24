from pydantic import BaseModel, Field
from typing import Any, Dict, Optional

class EventIn(BaseModel):
    id: str = Field(..., description="Unique event id (uuid/ulid). Used for idempotency.")
    type: str
    session_id: Optional[str] = None
    payload: Dict[str, Any] = Field(default_factory=dict)

class EventOut(BaseModel):
    ok: bool = True
    id: str
