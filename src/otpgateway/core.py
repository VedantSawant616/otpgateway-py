from .registry import ProviderRegistry
from .ratelimiter import RateLimiter
from .abuse import AbuseProtector
from .audit import AuditLogger


class OTPGateway:
    """
    OTP Gateway with rate limiting, abuse protection, audit logging,
    and provider fallback support.
    """

    def __init__(
        self,
        rate_limit_per_sec: float = None,
        burst: int = None,
        abuse_rate: float = None,
        abuse_burst: int = None,
        audit_log: str = None
    ):
        self.registry = ProviderRegistry()
        self.rate_limiter = None
        self.abuse_protector = None
        self.audit = None

        if rate_limit_per_sec is not None and burst is not None:
            self.rate_limiter = RateLimiter(rate_limit_per_sec, burst)

        if abuse_rate is not None and abuse_burst is not None:
            self.abuse_protector = AbuseProtector(
                rate=abuse_rate,
                burst=abuse_burst
            )

        if audit_log:
            self.audit = AuditLogger(audit_log)

    def register_provider(self, name: str, provider):
        self.registry.register(name, provider)

    def send(self, provider_name, to: str, message: str) -> bool:
        # Normalize provider(s) to list
        providers = (
            provider_name if isinstance(provider_name, list)
            else [provider_name]
        )

        # Global rate limit
        if self.rate_limiter and not self.rate_limiter.allow():
            if self.audit:
                self.audit.log(
                    event="blocked",
                    reason="global_rate_limit",
                    to=to
                )
            return False

        # Abuse protection
        if self.abuse_protector and not self.abuse_protector.allow(to):
            if self.audit:
                self.audit.log(
                    event="blocked",
                    reason="abuse_limit",
                    to=to
                )
            return False

        # Provider fallback loop
        for name in providers:
            provider = self.registry.get(name)
            success = provider.send(to, message)

            if self.audit:
                self.audit.log(
                    event="attempt",
                    provider=name,
                    to=to,
                    result="success" if success else "failure"
                )

            if success:
                return True

        return False
