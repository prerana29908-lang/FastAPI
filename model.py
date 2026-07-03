from sqlalchemy.orm import declarative_base
from sqlalchemy import Column,Integer,String,Float
from database import engine

Base=declarative_base()

class Product(Base):
    __tablename__="products"

    id=Column(Integer,primary_key=True,index=True)
    name=Column(String)
    price=Column(Float)
    quantity=Column(Integer)

Base.metadata.create_all(bind=engine)