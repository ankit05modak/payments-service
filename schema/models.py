from pydantic import BaseModel

class CreatePaymentRequest(BaseModel):
    amount: int
    currency: str
    provider: str = "mock"