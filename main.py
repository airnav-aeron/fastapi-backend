from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Product(BaseModel):
    id:int
    name:str
    description:str
    aesthetics:str

@app.get("/")
def read_root():
    return {"status": "Success", "message": "Fast Api is running"}

@app.get("/products/featured", response_model=Product)
def get_featured_product():
    return Product(
        id=1,
        name="Botonical Hydrotion Serum",
        description="15-second cinematic feature product",
        aesthetics="Minimalist,calming, and high end"
    )

