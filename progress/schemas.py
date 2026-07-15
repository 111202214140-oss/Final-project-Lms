from ninja import Schema


class ProgressIn(Schema):
    enrollment_id: int
    lesson_id: int
    completed: bool


class ProgressOut(Schema):
    id: int
    enrollment_id: int
    lesson_id: int
    completed: bool