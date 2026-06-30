from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
app = FastAPI()
products = [
    {"id": 1, "name": "Keyboard", "price": 500000},
    {"id": 2, "name": "Mouse", "price": 300000}
]

class Product(BaseModel):
    id: int
    name: str = Field(..., min_length= 1)
    price: float = Field(...,gt= 0)

@app.post("/products",status_code=201)
def create_product(product: Product):
    new_product = {
        "id": product.id,
        "name": product.name,
        "price": product.price
    }
    products.append(new_product)
    return {
        "message": "Thêm sản phẩm thành công"
    }
@app.get("/products")
def read_products():
    return {
        "message": "Danh sách sản phẩm",
        "data": products
    }
@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    for value in products:
        if product_id == value["id"]:
            products.remove(value)
            return {
                "message": "Xóa sản phẩm thành công"
            }
    raise HTTPException (
        status_code=404,
        detail= "Product not found"
    )
