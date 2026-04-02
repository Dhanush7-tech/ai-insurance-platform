from pydantic import BaseModel

class User(BaseModel):
    name: str
    phone: str
    platform: str
    location: str
    weekly_income: int