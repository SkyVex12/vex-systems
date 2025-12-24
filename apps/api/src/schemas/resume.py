from pydantic import BaseModel
from typing import Any, Dict

class TrialRequest(BaseModel):
    person: Dict[str, Any]
    positionData: Dict[str, Any]

class TrialResponse(BaseModel):
    resume_html: str
    resume_text: str
