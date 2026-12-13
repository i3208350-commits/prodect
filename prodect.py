import BaseModel
from fastapi import FastAPI
import data
app= FastAPI()

    
@app.get("/products")
def all_products():
    return data.all_products()
    

@app.get("/products/{id}")
def product_id(id):
    return data.product_id(id)

@app.post("/products")
def add_product(prodect:BaseModel.Product):
    return data.add_product(prodect)
   
    

@app.put("/products/{id}")
def update(id:int,prodect:BaseModel.Product):
    return data.update(id,prodect)

@app.delete("/products/{id}")
def delete(id:int):
    data.delete(id)
# p=Product(name="ssss",description="ffffff", price=3.6,quantity=8,category="tttt"  ) 
# add_product(p)