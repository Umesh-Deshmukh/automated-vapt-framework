import http.client
from urllib.parse import urlparse

from ..models import Finding


SECURITY_HEADERS = {
    "strict-transport-security": "Enable HSTS for HTTPS sites.",
    "content-security-policy": "Define a Content-Security-Policy to reduce XSS impact.",
    "x-content-type-options": "Set X-Content-Type-Options to nosniff.",
    "x-frame-options": "Set X-Frame-Options or frame-ancestors to reduce clickjacking risk.",
    "referrer-policy": "Set a Referrer-Policy to limit referrer data exposure.",
}


def check_http_headers(target: str, timeout_seconds: float) -> list[Finding]:
    parsed = urlparse(target if "://" in target else f"https://{target}")
    if parsed.scheme not in {"http", "https"} or not parsed.hostname:
        return []

    connection_class = (
        http.client.HTTPSConnection if parsed.scheme == "https" else http.client.HTTPConnection
    )
    connection = connection_class(parsed.hostname, port=parsed.port, timeout=timeout_seconds)

    try:
        connection.request("HEAD", parsed.path or "/")
        response = connection.getresponse()
        headers = {key.lower(): value for key, value in response.getheaders()}
    except OSError as exc:
        return [
            Finding(
                title="HTTP check failed",
                severity="info",
                target=target,
                evidence=str(exc),
                recommendation="Verify the target is reachable over HTTP or HTTPS.",
                check_id="http.unreachable",
            )
        ]
    finally:
        connection.close()

    findings: list[Finding] = []
    for header, recommendation in SECURITY_HEADERS.items():
        if header not in headers:
            findings.append(
                Finding(
                    title=f"Missing HTTP security header: {header}",
                    severity="low",
                    target=target,
                    evidence=f"Response did not include '{header}'.",
                    recommendation=recommendation,
                    check_id=f"http.missing_header.{header}",
                )
            )

    server_header = headers.get("server")
    if server_header:
        findings.append(
            Finding(
                title="Server header discloses technology",
                severity="info",
                target=target,
                evidence=f"Server: {server_header}",
                recommendation="Reduce detailed server version disclosure where feasible.",
                check_id="http.server_header",
            )
        )

    return findings

