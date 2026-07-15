from django.contrib.auth import get_user_model
from ninja import Router

from .schemas import RegisterSchema

router = Router(tags=["Authentication"])

User = get_user_model()


@router.post("/register")
def register(request, data: RegisterSchema):

    if User.objects.filter(username=data.username).exists():
        return {
            "success": False,
            "message": "Username already exists"
        }

    user = User.objects.create_user(
        username=data.username,
        email=data.email,
        password=data.password,
        role=data.role
    )

    return {
        "success": True,
        "message": "User registered successfully",
        "id": user.id
    }