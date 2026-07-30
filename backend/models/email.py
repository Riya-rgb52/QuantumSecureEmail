from pydantic import BaseModel, EmailStr

class Email(BaseModel):
    sender: EmailStr
    receiver: EmailStr
    subject: str
    message: str