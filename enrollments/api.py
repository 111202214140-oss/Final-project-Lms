from django.shortcuts import get_object_or_404
from ninja import Router

from users.models import User
from courses.models import Course
from .models import Enrollment
from .schemas import EnrollmentIn, EnrollmentOut

router = Router(tags=["Enrollments"])


@router.get("/", response=list[EnrollmentOut])
def list_enrollments(request):
    return Enrollment.objects.all()


@router.post("/", response=EnrollmentOut)
def create_enrollment(request, data: EnrollmentIn):

    student = get_object_or_404(User, id=data.student_id)
    course = get_object_or_404(Course, id=data.course_id)

    enrollment, created = Enrollment.objects.get_or_create(
        student=student,
        course=course,
    )

    return enrollment


@router.get("/{enrollment_id}", response=EnrollmentOut)
def get_enrollment(request, enrollment_id: int):
    return get_object_or_404(Enrollment, id=enrollment_id)


@router.delete("/{enrollment_id}")
def delete_enrollment(request, enrollment_id: int):
    Enrollment.objects.filter(id=enrollment_id).delete()
    return {"success": True}