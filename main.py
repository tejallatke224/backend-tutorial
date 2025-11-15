from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

app = FastAPI()


@app.get("/")
async def read_root():
    return {"message": "Hello, World!"}


@app.get("/items/{item_id}")
async def read_item(item_id: int, q: Optional[str] = None):
    return {"item_id": item_id, "q": q}


class Item(BaseModel):
    name: str
    price: float
    is_offer: Optional[bool] = None


@app.post("/items/")
async def create_item(item: Item):
    return item


@app.get("/users")
async def get_users():
    return {"users": ["Alice", "Bob", "Charlie"]}
