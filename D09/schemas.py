from pydantic import BaseModel


class BookBase(BaseModel):
    title: str
    author: str
    price: float
    quantity: int = 0


class BookCreate(BookBase):
    pass


class BookUpdate(BaseModel):
    title: str | None = None
    author: str | None = None
    price: float | None = None
    quantity: int | None = None


class BookResponse(BookBase):
    id: int

    model_config = {
        "from_attributes": True
    }