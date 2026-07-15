from ninja import Router
from .models import Category
from .schemas import CategoryIn, CategoryOut

router = Router(tags=["Categories"])


@router.get("/", response=list[CategoryOut])
def list_categories(request):
    return Category.objects.all()


@router.post("/", response=CategoryOut)
def create_category(request, data: CategoryIn):
    category = Category.objects.create(
        name=data.name,
        description=data.description
    )
    return category


@router.get("/{category_id}", response=CategoryOut)
def get_category(request, category_id: int):
    return Category.objects.get(id=category_id)


@router.put("/{category_id}", response=CategoryOut)
def update_category(request, category_id: int, data: CategoryIn):

    category = Category.objects.get(id=category_id)

    category.name = data.name
    category.description = data.description

    category.save()

    return category


@router.delete("/{category_id}")
def delete_category(request, category_id: int):

    Category.objects.filter(id=category_id).delete()

    return {
        "success": True
    }