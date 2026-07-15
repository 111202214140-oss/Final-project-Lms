from django.shortcuts import get_object_or_404
from ninja import Router

from enrollments.models import Enrollment
from lessons.models import Lesson
from .models import Progress
from .schemas import ProgressIn, ProgressOut

router = Router(tags=["Progress"])


@router.get("/", response=list[ProgressOut])
def list_progress(request):
    return Progress.objects.all()


@router.post("/", response=ProgressOut)
def create_progress(request, data: ProgressIn):

    enrollment = get_object_or_404(
        Enrollment,
        id=data.enrollment_id
    )

    lesson = get_object_or_404(
        Lesson,
        id=data.lesson_id
    )

    progress, created = Progress.objects.get_or_create(
        enrollment=enrollment,
        lesson=lesson,
        defaults={
            "completed": data.completed
        }
    )

    if not created:
        progress.completed = data.completed
        progress.save()

    return progress


@router.get("/{progress_id}", response=ProgressOut)
def get_progress(request, progress_id: int):
    return get_object_or_404(
        Progress,
        id=progress_id
    )


@router.delete("/{progress_id}")
def delete_progress(request, progress_id: int):

    Progress.objects.filter(
        id=progress_id
    ).delete()

    return {
        "success": True
    }