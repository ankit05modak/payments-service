
from gateways.adapters import MockGateway
from gateways.ports import PaymentGateway


class PaymentGatewayFactory:
    _GATEWAYS = {
        "mock": MockGateway
    }

    @staticmethod
    def get(gateway: str) -> PaymentGateway:
        if gateway in PaymentGatewayFactory._GATEWAYS:
            return PaymentGatewayFactory._GATEWAYS[gateway]()

        raise Exception("Provide Correct Payment Gateway")
        