class OTPGatewayError(Exception):
    pass


class ProviderNotFound(OTPGatewayError):
    pass


class SendFailed(OTPGatewayError):
    pass
