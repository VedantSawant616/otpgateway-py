import time
from otpgateway.provider import OTPProvider


class MockProvider(OTPProvider):
    def send(self, to: str, message: str) -> bool:
        time.sleep(0.01)  # simulate network delay
        return True
