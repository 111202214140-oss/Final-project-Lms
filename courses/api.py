from ninja import Router
from django.shortcuts import get_object_or_404

from .models import Course
from .schemas import CourseIn, CourseOut
from categories.models import Category
from users.models import User

router = Router(tags=["Courses"])


@router.get("/", response=list[CourseOut])
def list_courses(request):
    return Course.objects.all()


@router.post("/", response=CourseOut)
def create_course(request, data: CourseIn):

    category = get_object_or_404(Category, id=data.category_id)
    instructor = get_object_or_404(User, id=data.instructor_id)

    course = Course.objects.create(
        title=data.title,
        description=data.description,
        category=category,
        instructor=instructor,
        level=data.level,
        is_published=data.is_published
    )

    return course


@router.get("/{course_id}", response=CourseOut)
def get_course(request, course_id: int):
    return get_object_or_404(Course, id=course_id)


@router.put("/{course_id}", response=CourseOut)
def update_course(request, course_id: int, data: CourseIn):

    course = get_object_or_404(Course, id=course_id)

    course.title = data.title
    course.description = data.description
    course.category = get_object_or_404(Category, id=data.category_id)
    course.instructor = get_object_or_404(User, id=data.instructor_id)
    course.level = data.level
    course.is_published = data.is_published

    course.save()

    return course


@router.delete("/{course_id}")
def delete_course(request, course_id: int):

    Course.objects.filter(id=course_id).delete()

    return {"success": True}