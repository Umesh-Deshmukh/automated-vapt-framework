from .checks.http_headers import check_http_headers
from .checks.tcp_ports import check_tcp_ports
from .checks.tls_certificate import check_tls_certificate
from .config import ScanConfig
from .models import ScanResult


class Scanner:
    def __init__(self, config: ScanConfig) -> None:
        self.config = config

    def run(self) -> ScanResult:
        result = ScanResult(project_name=self.config.project_name)

        for target in self.config.targets:
            result.findings.extend(
                check_tcp_ports(target, self.config.ports, self.config.timeout_seconds)
            )
            result.findings.extend(check_http_headers(target, self.config.timeout_seconds))
            result.findings.extend(check_tls_certificate(target, self.config.timeout_seconds))

        result.complete()
        return result

