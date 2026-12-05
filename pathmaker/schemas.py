from pydantic import BaseModel, Field


class TimeWindow(BaseModel):
    start: str = Field(description="Start time in 24-hour HH:MM format, for example 10:00.")
    end: str = Field(description="End time in 24-hour HH:MM format, for example 12:00.")


class StudentProfile(BaseModel):
    field_of_study: str | None = Field(default=None, description="The student's degree or area of study.")
    interests: list[str] = Field(default=[], description="Topics, skills or technologies the student likes.")
    availability: list[TimeWindow] = Field(default=[], description="Time windows when the student is free at the fair. Leave empty if not stated.")
    intents: list[str] = Field(default=[],description="What the student wants from the fair, such as internship, job or networking. Leave empty if not stated.")