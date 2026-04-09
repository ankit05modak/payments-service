from fastapi import APIRouter
from gateways.factories import PaymentGatewayFactory
from schema.models import CreatePaymentRequest
from gateways.services import PaymentService

payment_router = APIRouter()

@payment_router.post("/payments")
def create_payment(payload: CreatePaymentRequest):
    gateway = PaymentGatewayFactory.get(payload.provider)
    service = PaymentService(gateway)
    return service.create_order(payload.amount, payload.currency)
