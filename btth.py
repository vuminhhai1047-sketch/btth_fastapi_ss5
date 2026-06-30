from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field
from typing import List

app = FastAPI()

products = [
    {"id": 1, "name": "Keyboard", "price": 500000.0},
    {"id": 2, "name": "Mouse", "price": 300000.0}
]

class ProductCreate(BaseModel):
    # name không được rỗng (tối thiểu 1 ký tự)
    name: str = Field(..., min_length=1, description="Tên sản phẩm không được để trống")
    # price phải lớn hơn 0
    price: float = Field(..., gt=0, description="Giá sản phẩm phải lớn hơn 0")

# API 1: Thêm sản phẩm
@app.post("/products", status_code=status.HTTP_201_CREATED)
def create_product(product_in: ProductCreate):
    new_id = max([p["id"] for p in products], default=0) + 1
    
    new_product = {
        "id": new_id,
        "name": product_in.name,
        "price": product_in.price
    }
    
    products.append(new_product)
    return new_product

# API 2: Lấy danh sách sản phẩm
@app.get("/products")
def get_all_products():
    return products

# API 3: Xóa sản phẩm theo ID
@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    for index, product in enumerate(products):
        if product["id"] == product_id:
            products.pop(index)
            return {"message": f"Đã xóa sản phẩm ID {product_id} thành công"}
        
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND, 
        detail="Product not found"
    )