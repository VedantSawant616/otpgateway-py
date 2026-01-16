import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

from otpgateway.core import OTPGateway
from providers.mock import MockProvider


def main():
    gateway = OTPGateway(
        rate_limit_per_sec=50,
        burst=50,
        abuse_rate=0.2,
        abuse_burst=2,
        audit_log="audit.log"
    )

    gateway.register_provider("mock", MockProvider())

    phone = "919999999999"

    for i in range(10):
        ok = gateway.send("mock", phone, f"OTP {i}")
        print(i, ok)


if __name__ == "__main__":
    main()
