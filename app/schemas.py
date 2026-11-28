
from pydantic import BaseModel, ConfigDict


class EmployeeCreate(BaseModel):
    name: str
    email: str
    department: str
    salary: int


class EmployeeUpdate(BaseModel):
    name: str
    email: str
    department: str
    salary: int

class EmployeeResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    email: str
    department: str
    salary: int