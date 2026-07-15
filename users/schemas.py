from ninja import Schema
from pydantic import EmailStr


class RegisterSchema(Schema):
    username: str
    email: EmailStr
    password: str
    role: str = "STUDENT"


class LoginSchema(Schema):
    username: str
    password: str


class UserSchema(Schema):
    id: int
    username: str
    email: str
    role: str