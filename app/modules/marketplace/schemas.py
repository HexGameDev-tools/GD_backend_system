from pydantic import BaseModel
from decimal import Decimal

class CreateListingRequest(BaseModel):
    item_name: str
    price: Decimal
    currency_id: str

class ListingResponse(BaseModel):
    id: str
    seller_id: str
    item_name: str
    price: Decimal
    currency_id: str
    active: bool