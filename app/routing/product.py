from fastapi import APIRouter

router = APIRouter(tags=["product"])

#запросы к бд
@router.get('/product/{product_id}')
def product(product_id: int, q: str | None = None):
    print(product_id)
    return {"data": product_id}

@router.get('/products/search')
def product_search(keyword, category, limit = 10 ):
    return keyword
