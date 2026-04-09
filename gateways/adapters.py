from gateways.ports import PaymentGateway


class MockGateway(PaymentGateway):

    def create_order(self, amount, currency):
        return {
            "order_id": str("123"),
            "amount": amount,
            "currency": currency
        }
    
    def initiate_payment(self, payment_id):
        return {
            "payment_id": payment_id
        }
    
    def verify_webhook(self, payload, signature):
        return super().verify_webhook(payload, signature)
    
    def refund(self, payment_id, amount):
        return super().refund(payment_id, amount)