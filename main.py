from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Smart-API")


class Item(BaseModel):
    name: str
    description: str | None = None


@app.get("/")
def read_root():
    return {"status": "ok", "message": "Smart-API is running"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/items")
def create_item(item: Item):
    return {"created": True, "item": item}
