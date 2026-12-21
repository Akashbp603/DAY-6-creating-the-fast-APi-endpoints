from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

#Temporary mobile inventory
mobiles = []

#mobile data structures
class Mobile(BaseModel):
    name: str
    brand: str
    price: float = Field(gt=0,) 
    quantity: int = Field(ge=0)

    #create an endpoint
@app.post("/mobiles")
def add_mobile(mobile: Mobile):
    new_mobile = mobile.model_dump()
    new_mobile["id"] = len(mobiles) + 1
    mobiles.append(new_mobile)
    return {"message": "Mobile added successfully", "mobile": new_mobile}

#REad endpoint
@app.get("/mobiles")
def view_mobiles(brand: str = None):
    if brand:
        result = [mobile for mobile in mobiles if mobile["brand"].lower() == brand.lower()]
    else:
        return result
    return mobiles