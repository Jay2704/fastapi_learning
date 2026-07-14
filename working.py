from fastapi import FastAPI, HTTPException, Path # type: ignore
from typing import Optional
from pydantic import BaseModel


app = FastAPI() #Initialise

inventory = {
    1: {
        "name": "Milk",
        "price": 3.99,
        "brand": "Regular"
    }
}


class Item(BaseModel):
    name: str
    price: float
    brand: Optional[str] = None

class UpdateItem(BaseModel):
    name: Optional[str] = None
    price: Optional[float] = None
    brand: Optional[str] = None

# Path Parameters

@app.get("/get-item/{item_id}")
def get_item(item_id: int = Path(..., description="The ID of the item you would like to view")):
    # This is a type hint if user passes some other information than integer api returns error saying invalid id keeping data validation
    if item_id not in inventory:
        raise HTTPException(status_code=404, detail="Item ID does not exist.")
    
    return inventory[item_id]


# Query Parameters

@app.get("/get-by-name/{item_id}")
def get_item(*, item_id: int, name : Optional[str] = None, test: int): # accept 1 query parameter (by default its query parameter) (by default its required)
    for item_id in inventory:
        if inventory[item_id]["name"] == name:
            return inventory[item_id]
    return {"data" : "name"}


@app.post("/create-item/{item_id}")
def create_item(item: Item, item_id: int):
    if item_id in inventory:
        raise HTTPException(status_code=400, detail="Item ID already exists.")
    
    inventory[item_id] = {
        "name" : item.name,
        "brand": item.brand,
        "price": item.price    
    }
    return inventory[item_id]


@app.put("/update-item/{item_id}")
def update_item(item_id: int, item: UpdateItem):
    if item_id not in inventory:
        raise HTTPException(status_code=404, detail="Item ID does not exist.")
    
    if item.name != None:
        inventory[item_id]["name"] = item.name
    if item.price != None:
        inventory[item_id]["price"] = item.price
    if item.brand != None:
        inventory[item_id]["brand"] = item.brand

    return inventory[item_id]



@app.delete("/delete-item/{item_id}")
def delete_item(item_id: int):
    if item_id not in inventory:
        raise HTTPException(status_code=404, detail="Item ID does not exist.")

    del inventory[item_id]
    return {"Success": "Item deleted."}
