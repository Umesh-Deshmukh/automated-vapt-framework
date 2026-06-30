import socket
import ssl
from datetime import datetime, timezone
from urllib.parse import urlparse

from ..models import Finding


def check_tls_certificate(target: str, timeout_seconds: float) -> list[Finding]:
    parsed = urlparse(target if "://" in target else f"https://{target}")
    if parsed.scheme != "https" or not parsed.hostname:
        return []

    hostname = parsed.hostname
    port = parsed.port or 443
    context = ssl.create_default_context()

    try:
        with socket.create_connection((hostname, port), timeout=timeout_seconds) as raw_socket:
            with context.wrap_socket(raw_socket, server_hostname=hostname) as tls_socket:
                cert = tls_socket.getpeercert()
    except (OSError, ssl.SSLError) as exc:
        return [
            Finding(
                title="TLS certificate validation failed",
                severity="medium",
                target=target,
                evidence=str(exc),
                recommendation="Install a valid certificate from a trusted CA and verify hostname coverage.",
                check_id="tls.validation_failed",
            )
        ]

    findings: list[Finding] = []
    not_after = cert.get("notAfter")
    if not_after:
        expires_at = datetime.strptime(not_after, "%b %d %H:%M:%S %Y %Z").replace(
            tzinfo=timezone.utc
        )
        days_remaining = (expires_at - datetime.now(timezone.utc)).days
        if days_remaining < 0:
            findings.append(
                Finding(
                    title="TLS certificate expired",
                    severity="high",
                    target=target,
                    evidence=f"Certificate expired on {expires_at.isoformat()}.",
                    recommendation="Renew and deploy a valid TLS certificate.",
                    check_id="tls.expired",
                )
            )
        elif days_remaining <= 30:
            findings.append(
                Finding(
                    title="TLS certificate expires soon",
                    severity="medium",
                    target=target,
                    evidence=f"Certificate expires in {days_remaining} day(s).",
                    recommendation="Renew the certificate before expiry.",
                    check_id="tls.expires_soon",
                )
            )

    return findings

