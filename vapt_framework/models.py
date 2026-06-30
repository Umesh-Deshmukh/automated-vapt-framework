from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass(frozen=True)
class Finding:
    title: str
    severity: str
    target: str
    evidence: str
    recommendation: str
    check_id: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class ScanResult:
    project_name: str
    started_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    completed_at: str | None = None
    findings: list[Finding] = field(default_factory=list)

    def complete(self) -> None:
        self.completed_at = datetime.now(timezone.utc).isoformat()

    def to_dict(self) -> dict[str, Any]:
        return {
            "project_name": self.project_name,
            "started_at": self.started_at,
            "completed_at": self.completed_at,
            "findings": [finding.to_dict() for finding in self.findings],
            "summary": summarize_findings(self.findings),
        }


def summarize_findings(findings: list[Finding]) -> dict[str, int]:
    summary = {"critical": 0, "high": 0, "medium": 0, "low": 0, "info": 0}
    for finding in findings:
        key = finding.severity.lower()
        if key in summary:
            summary[key] += 1
    return summary

