import http.client
import urllib.parse
import ssl

from otpgateway.provider import OTPProvider


class SolSMSProvider(OTPProvider):
    """
    Solutions Infini SMS provider.
    Stdlib-only, production-safe.
    """

    def __init__(self, api_key: str, sender_id: str):
        self.api_key = api_key
        self.sender_id = sender_id
        self.host = "api.solutionsinfini.com"
        self.endpoint = "/v1/sms"
        self.ssl_context = ssl.create_default_context()

    def send(self, to: str, message: str) -> bool:
        payload = urllib.parse.urlencode({
            "api_key": self.api_key,
            "method": "sms",
            "message": message,
            "to": to,
            "sender": self.sender_id
        })

        headers = {
            "Content-Type": "application/x-www-form-urlencoded",
            "Content-Length": str(len(payload))
        }

        try:
            conn = http.client.HTTPSConnection(
                self.host,
                timeout=5,
                context=self.ssl_context
            )

            conn.request("POST", self.endpoint, payload, headers)
            response = conn.getresponse()
            response.read()
            conn.close()

            return response.status == 200

        except Exception:
            return False
