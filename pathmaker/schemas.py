from pydantic import BaseModel

class StudentProfile(BaseModel):
    field_of_study: str | None = None
    interests: list[str] = []
    hours_available: float | None = None
    intents: list[str] = []