
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter(
    prefix="/products",
    tags=["Products"]
)

products = [
    {
        "id": 1,
        "name": "Vivo X100 Ultra",
        "price": 15000000
    },
    {
        "id": 2,
        "name": "Xiaomi 15 Ultra",
        "price": 20000000
    },
    {
        "id": 3,
        "name": "Samsung S25 Ultra",
        "price": 25000000
    }
]


class ProductCreate(BaseModel):
    name: str
    price: int


@router.get("")
def get_products(
    min_price: int | None = None,
    max_price: int | None = None
):
    result = []

    for product in products:
        if min_price is not None:
            if product["price"] < min_price:
                continue

        if max_price is not None:
            if product["price"] > max_price:
                continue

        result.append(product)

    return result


@router.get("/{product_id}")
def get_product(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product

    raise HTTPException(
        status_code=404,
        detail="Product not found"
    )


@router.post("", status_code=201)
def create_product(product: ProductCreate):
    new_product = {
        "id": max(
            (p["id"] for p in products),
            default=0
        ) + 1,
        "name": product.name,
        "price": product.price
    }

    products.append(new_product)

    return new_product
