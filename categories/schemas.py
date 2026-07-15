from ninja import Schema


class CategoryIn(Schema):
    name: str
    description: str = ""


class CategoryOut(Schema):
    id: int
    name: str
    description: str