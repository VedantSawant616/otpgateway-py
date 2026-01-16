from abc import ABC, abstractmethod


class OTPProvider(ABC):
    """
    Interface every OTP provider must implement.
    """

    @abstractmethod
    def send(self, to: str, message: str) -> bool:
        pass
