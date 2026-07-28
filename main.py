from fastapi import FastAPI
from models import Product

app = FastAPI()

@app.get("/")
def greet():
    return "WELCOME !!!"

products=[
    Product(id=1, name="phone", description="samsung phone", price=20, quantity=5),
    Product(id=2, name="laptop", description="dell phone", price=50, quantity=20),
    Product(id=3, name="earphone", description="boat earphone", price=5, quantity=15)
]

@app.get("/products")
def get_all_products():
    return products

@app.get("/products/{id}")
def get_product_by_id(id : int):
       for product in  products:
            if product.id == id:
                 return product
       return "Product not found !!"

@app.post("/product")
def add_product(product : Product):
     products.append(product)
     return product

@app.put("/product")
def update_product(id : int, product : Product):
     for i in range(len(products)):
          if products[i].id == id:
               products[i] = product
               return "Product updated successfully !!"
     return " No product found !!"

@app.delete("/product")
def delete_product(id : int):
     for i in range(len(products)):
          if products[i].id == id:
               del products[i]
               return "Product deleted"
     return "Product not found !!"
