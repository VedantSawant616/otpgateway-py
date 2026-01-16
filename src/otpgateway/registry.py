from typing import Dict
from .provider import OTPProvider


class ProviderRegistry:
    """
    Explicit provider registry (Go-style).
    """

    def __init__(self):
        self._providers: Dict[str, OTPProvider] = {}

    def register(self, name: str, provider: OTPProvider):
        if name in self._providers:
            raise ValueError(f"provider already registered: {name}")
        self._providers[name] = provider

    def get(self, name: str) -> OTPProvider:
        if name not in self._providers:
            raise KeyError(f"unknown provider: {name}")
        return self._providers[name]

    def list(self):
        return list(self._providers.keys())
