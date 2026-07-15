from ninja import Schema


class CourseIn(Schema):
    title: str
    description: str
    category_id: int
    instructor_id: int
    level: str = "BEGINNER"
    is_published: bool = False


class CourseOut(Schema):
    id: int
    title: str
    description: str
    level: str
    is_published: bool