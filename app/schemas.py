from pydantic import BaseModel, ConfigDict

# Define a Pydantic model for a student
class StudentBase(BaseModel):
    name:str
    age:int
    course:str

class StudentCreate(StudentBase):
    pass

class StudentResponse(StudentBase):
    id:int
    name:str

    model_config = ConfigDict(from_attributes=True)

class UserCreate(BaseModel):
    username:str
    password:str

