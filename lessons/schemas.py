from ninja import Schema


class LessonIn(Schema):
    title: str
    content: str
    order: int
    course_id: int


class LessonOut(Schema):
    id: int
    title: str
    content: str
    order: int