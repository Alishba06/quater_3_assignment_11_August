from pydantic import BaseModel

class UserContext(BaseModel):
    name: str
    member_id: int
