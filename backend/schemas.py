from pydantic import BaseModel
from typing import List, Optional

class Message(BaseModel):
    role: str
    content: str

class InterviewRequest(BaseModel):
    session_id: str
    interviewer_type: str
    messages: List[Message]
    temperature: Optional[float] = 0.7