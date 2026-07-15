from ninja import NinjaAPI

from users.api import router as user_router
from categories.api import router as category_router
from courses.api import router as course_router
from lessons.api import router as lesson_router
from enrollments.api import router as enrollment_router
from progress.api import router as progress_router

api = NinjaAPI(
    title="Simple LMS API",
    version="1.0.0",
)

api.add_router("/auth/", user_router)
api.add_router("/categories/", category_router)
api.add_router("/courses/", course_router)
api.add_router("/lessons/", lesson_router)
api.add_router("/enrollments/", enrollment_router)
api.add_router("/progress/", progress_router)


@api.get("/")
def home(request):
    return {
        "message": "Welcome to Simple LMS API"
    }