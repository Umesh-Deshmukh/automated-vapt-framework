import socket

from ..config import normalize_host
from ..models import Finding


def check_tcp_ports(target: str, ports: list[int], timeout_seconds: float) -> list[Finding]:
    host = normalize_host(target)
    findings: list[Finding] = []

    for port in ports:
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
                sock.settimeout(timeout_seconds)
                result = sock.connect_ex((host, port))
        except OSError as exc:
            findings.append(
                Finding(
                    title=f"TCP check failed for port {port}",
                    severity="info",
                    target=target,
                    evidence=str(exc),
                    recommendation="Verify the target host resolves and is reachable from the scanner.",
                    check_id="tcp.check_failed",
                )
            )
            continue

        if result == 0:
            findings.append(
                Finding(
                    title=f"Open TCP port {port}",
                    severity="info",
                    target=target,
                    evidence=f"{host}:{port} accepted a TCP connection.",
                    recommendation="Confirm the service is required and restrict access where possible.",
                    check_id="tcp.open_port",
                )
            )

    return findings
