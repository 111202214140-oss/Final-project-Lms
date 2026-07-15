from ninja import Schema


class EnrollmentIn(Schema):
    student_id: int
    course_id: int


class EnrollmentOut(Schema):
    id: int
    student_id: int
    course_id: int
    enrolled_at: str