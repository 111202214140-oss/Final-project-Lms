from django.shortcuts import get_object_or_404
from ninja import Router

from courses.models import Course
from .models import Lesson
from .schemas import LessonIn, LessonOut

router = Router(tags=["Lessons"])


@router.get("/", response=list[LessonOut])
def list_lessons(request):
    return Lesson.objects.all()


@router.post("/", response=LessonOut)
def create_lesson(request, data: LessonIn):

    course = get_object_or_404(Course, id=data.course_id)

    lesson = Lesson.objects.create(
        title=data.title,
        content=data.content,
        order=data.order,
        course=course,
    )

    return lesson


@router.get("/{lesson_id}", response=LessonOut)
def get_lesson(request, lesson_id: int):
    return get_object_or_404(Lesson, id=lesson_id)


@router.put("/{lesson_id}", response=LessonOut)
def update_lesson(request, lesson_id: int, data: LessonIn):

    lesson = get_object_or_404(Lesson, id=lesson_id)

    lesson.title = data.title
    lesson.content = data.content
    lesson.order = data.order
    lesson.course = get_object_or_404(Course, id=data.course_id)

    lesson.save()

    return lesson


@router.delete("/{lesson_id}")
def delete_lesson(request, lesson_id: int):

    Lesson.objects.filter(id=lesson_id).delete()

    return {
        "success": True
    }