from pydantic import BaseModel

class ErrorResponse(BaseModel):
    detail: str

# MathAPI - Version 1.0