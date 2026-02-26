from pydantic import BaseModel
from decimal import Decimal

class CreateCurrencyRequest(BaseModel):
    name: str

class IssueCurrencyRequest(BaseModel):
    user_id: str
    currency_id: str
    amount: Decimal

class TransferRequest(BaseModel):
    recipient_id: str
    currency_id: str
    amount: Decimal

class BalanceResponse(BaseModel):
    currency_id: str
    balance: Decimal