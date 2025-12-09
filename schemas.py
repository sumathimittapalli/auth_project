from pydantic import BaseModel, Field

class UserCreate(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    password: str = Field(..., min_length=6, max_length=72)  # Important: bcrypt max length

class UserOut(BaseModel):
    id: int
    username: str

    model_config = {
        "from_attributes": True  # Works with SQLAlchemy models
    }

class Token(BaseModel):
    access_token: str
    token_type: str
