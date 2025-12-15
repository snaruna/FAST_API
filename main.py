from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from models import Product
from database import SessionLocal , engine
import database_models
from sqlalchemy.orm import Session

app= FastAPI()

app.add_middleware(

    CORSMiddleware,
    allow_origins=["http://localhost:3000"]
)

database_models.Base.metadata.create_all(bind=engine)

@app.get("/")
def greet():
    return "Karuna is a good boy"


products = [
    Product(id=1, name="phone", desc="budget_phone", price=100, qty=5),
    Product(id=2, name="laptop", desc="gaminglapi", price=200, qty=5),
    Product(id=3, name="tablet", desc="student_tablet", price=150, qty=10),
    Product(id=4, name="headphones", desc="wireless_headphones", price=50, qty=20),
    Product(id=5, name="smartwatch", desc="fitness_watch", price=120, qty=7)
]

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()



def init_db():
    db = SessionLocal()
    count = db.query(database_models.Product).count

    if count == 0:
        for product in products:
            db.add(database_models.Product(**product.model_dump(by_alias=True)))
        db.commit()
init_db()

@app.get("/products")
def get_all_product(db: Session = Depends(get_db)):
    #db = SessionLocal()
    #query
    #db.query()
    db_products = db.query(database_models.Product).all()
    return db_products

@app.get("/products/{id}")
def get_product(id:int, db: Session = Depends(get_db)):
    #for product in products:
    db_products = db.query(database_models.Product).filter(database_models.Product.id==id).first()
        #if product.id == id:
            #return product
    if db_products:
        return db_products
    return " product not found"

@app.post("/products")
def add_product(product : Product,db: Session = Depends(get_db)):
    #products.append(product)
    db.add(database_models.Product(**product.model_dump(by_alias=True)))
    db.commit()
    return product

@app.put("/products")
def update_product(id:int , product: Product, db: Session = Depends(get_db)):
    """for i in range(len(products)):
        if products[i].id == id:
            products[i] = product
            return "Product added Successfully"
    return "No product found"  
    """
    db_products = db.query(database_models.Product).filter(database_models.Product.id==id).first()
    if db_products:
        db_products.name = product.name
        db_products.desc = product.desc
        db_products.price = product.price
        db_products.qty = product.qty
        db.commit()
        return "Product updated"
    else:
        return "No product found"

@app.delete("/products")
def update_product(id:int ,db: Session = Depends(get_db)):
    """
    for i in range(len(products)):
        if products[i].id == id:
            del products[i]
            return "Product deleted Successfully"
    return "No product found"

    """
    db_products = db.query(database_models.Product).filter(database_models.Product.id==id).first()
    if db_products:
        db.delete(db_products)
        db.commit()
    else:
        return "Product not found"