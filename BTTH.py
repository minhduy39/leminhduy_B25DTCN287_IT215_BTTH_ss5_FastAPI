from fastapi import FastAPI
from pydantic import BaseModel, Field

class CreateProduct(BaseModel):
    id: int
    name: str
    price: float = Field(gt= 0)

app = FastAPI()

products = [
    {"id": 1, "name": "Keyboard", "price": 500000},
    {"id": 2, "name": "Mouse", "price": 300000}
]

@app.post("/products")
def create_product(new_product: CreateProduct):
    products.append({
        "id": new_product.id,
        "name": new_product.name,
        "price": new_product.price
    })
    return{
        "massage": "Thêm sản phẩm thành công",
        "data": new_product
    }

@app.get("/products")
def get_products():
    return{
        "massage": "Danh sách toàn bộ sản phẩm",
        "data": products
    }

@app.delete("/products/{product_id}")
def delete_products(product_id: int):
    for product in products:
        if product["id"] == product_id:
            products.remove(product)
            return{
                "massage": "Xóa thành công",
                "data": product
            }
    return{
        "massage": "Không tìm thấy sản phẩm",
        "data": []
    }   