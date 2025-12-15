"""from pydantic import BaseModel


class Product(BaseModel):
    id: int
    name: str
    desc: str
    price: int
    qty: int

    desc= description
    qty = quantity
"""
from pydantic import BaseModel, Field

class Product(BaseModel):
    id: int
    name: str
    desc: str = Field(serialization_alias="Description")
    price: int
    qty: int = Field(serialization_alias="Quantity")

    model_config = {
        "populate_by_name": True
    }



   