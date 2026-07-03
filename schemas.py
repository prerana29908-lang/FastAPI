from pydantic import BaseModel

class Product(BaseModel):
    name:str
    price:float
    quantity:int

class ProductUpdate(BaseModel):
    name:str
    price:float
    quantity:int

class ProductPatch(BaseModel):
    name:str=None
    price:float=None
    quantity:int=None