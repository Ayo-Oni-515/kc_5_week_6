from pydantic import BaseModel


class StudentRegisterModel(BaseModel):
    """create student schema"""
    username: str
    password: str


class StudentLoginModel(BaseModel):
    """student login schema"""
    username: str
    password: str


class StudentGradesModel(BaseModel):
    """student grades model"""
    username: str
    grades: dict[str, int]
