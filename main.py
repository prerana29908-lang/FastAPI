from fastapi import FastAPI,Depends,HTTPException
from sqlalchemy.orm import Session

from database import get_db
from model import Product
from schemas import Product as ProductSchema
from schemas import ProductUpdate,ProductPatch

app=FastAPI()
@app.post("/products")
def create_product(product: ProductSchema, db: Session = Depends(get_db)):
    new_product = Product(
        name=product.name,
        price=product.price,
        quantity=product.quantity
    )

    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return new_product