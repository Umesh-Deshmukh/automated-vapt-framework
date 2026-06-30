import json
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urlparse


DEFAULT_PORTS = [80, 443, 8080, 8443]


@dataclass(frozen=True)
class ScanConfig:
    project_name: str
    targets: list[str]
    allowed_targets: list[str]
    ports: list[int]
    timeout_seconds: float

    @classmethod
    def from_file(cls, path: Path) -> "ScanConfig":
        data = json.loads(path.read_text(encoding="utf-8"))
        config = cls(
            project_name=data.get("project_name", "Automated VAPT Assessment"),
            targets=list(data.get("targets", [])),
            allowed_targets=list(data.get("allowed_targets", [])),
            ports=[int(port) for port in data.get("ports", DEFAULT_PORTS)],
            timeout_seconds=float(data.get("timeout_seconds", 3)),
        )
        config.validate()
        return config

    def validate(self) -> None:
        if not self.targets:
            raise ValueError("At least one target is required.")
        if not self.allowed_targets:
            raise ValueError("allowed_targets is required as an authorization boundary.")

        allowed_hosts = {normalize_host(host) for host in self.allowed_targets}
        for target in self.targets:
            target_host = normalize_host(target)
            if target_host not in allowed_hosts:
                raise ValueError(
                    f"Target '{target}' is not in allowed_targets. "
                    "Add it only if you are authorized to test it."
                )

        for port in self.ports:
            if port < 1 or port > 65535:
                raise ValueError(f"Invalid TCP port: {port}")


def normalize_host(value: str) -> str:
    parsed = urlparse(value if "://" in value else f"//{value}")
    return (parsed.hostname or value).strip().lower()


def write_example_config(path: Path) -> None:
    path.write_text(
        json.dumps(
            {
                "project_name": "Demo Assessment",
                "targets": ["https://example.com"],
                "allowed_targets": ["example.com"],
                "ports": DEFAULT_PORTS,
                "timeout_seconds": 3,
            },
            indent=2,
        ),
        encoding="utf-8",
    )

