from pydantic import BaseModel

class GroupCreate(BaseModel):
    name: str

    class Config:
        orm_mode = True

class GroupOut(BaseModel):
    id: int
    name: str
    owner_id: int

    class Config:
        orm_mode = True
