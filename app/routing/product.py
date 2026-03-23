from fastapi import APIRouter
from services.product import ProductService

router = APIRouter(tags=["product"])

@router.get('/prod')
def product():
    product = ProductService.migration_product()
    return {"resalt" : "ok"}

@router.get('/product/{product_id}')
def product(product_id: int):
    product = ProductService.get_product_id(product_id)
    return product

@router.get('/products/search')
def product_search(keyword, category, limit = 10 ):
    products = ProductService.get_product_param(keyword, category, limit)
    return products
