from gateways.ports import PaymentGateway

class PaymentService:

    def __init__(self, gateway: PaymentGateway):
        print(gateway)
        self.gateway = gateway

    def create_order(self, amount: int, currency: str):
        print("Here")
        return self.gateway.create_order(amount, currency)