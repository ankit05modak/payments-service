from abc import ABC, abstractmethod

class PaymentGateway(ABC):

    @abstractmethod
    def create_order(self, amount: int, currency: str):
        pass

    @abstractmethod
    def initiate_payment(self, payment_id: str):
        pass

    @abstractmethod
    def refund(self, payment_id: str, amount: int):
        pass

    @abstractmethod
    def verify_webhook(self, payload, signature):
        pass
    