from pydantic import BaseModel
from typing import List
from models.components.main import Question

class GetQuestionsResponse(BaseModel):
    success: bool
    message: str
    total_questions: int
    questions: List[Question]

# MathAPI - Version 1.0