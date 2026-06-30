import html
import json
from pathlib import Path

from .models import ScanResult


def write_json_report(result: ScanResult, out_dir: Path) -> Path:
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "vapt-report.json"
    path.write_text(json.dumps(result.to_dict(), indent=2), encoding="utf-8")
    return path


def write_html_report(result: ScanResult, out_dir: Path) -> Path:
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "vapt-report.html"
    data = result.to_dict()
    rows = "\n".join(_finding_row(finding) for finding in data["findings"])
    summary = data["summary"]

    path.write_text(
        f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(result.project_name)} - VAPT Report</title>
  <style>
    body {{ font-family: Arial, sans-serif; margin: 32px; color: #1f2933; }}
    h1 {{ margin-bottom: 4px; }}
    .meta {{ color: #52606d; margin-bottom: 24px; }}
    .summary {{ display: flex; gap: 12px; flex-wrap: wrap; margin-bottom: 24px; }}
    .pill {{ border: 1px solid #d9e2ec; border-radius: 6px; padding: 8px 12px; background: #f8fafc; }}
    table {{ width: 100%; border-collapse: collapse; }}
    th, td {{ text-align: left; vertical-align: top; border-bottom: 1px solid #d9e2ec; padding: 10px; }}
    th {{ background: #f1f5f9; }}
    .critical, .high {{ color: #b42318; font-weight: bold; }}
    .medium {{ color: #b54708; font-weight: bold; }}
    .low {{ color: #175cd3; font-weight: bold; }}
    .info {{ color: #475467; font-weight: bold; }}
  </style>
</head>
<body>
  <h1>{html.escape(result.project_name)}</h1>
  <div class="meta">Started: {html.escape(str(result.started_at))} | Completed: {html.escape(str(result.completed_at))}</div>
  <section class="summary">
    <div class="pill">Critical: {summary["critical"]}</div>
    <div class="pill">High: {summary["high"]}</div>
    <div class="pill">Medium: {summary["medium"]}</div>
    <div class="pill">Low: {summary["low"]}</div>
    <div class="pill">Info: {summary["info"]}</div>
  </section>
  <table>
    <thead>
      <tr>
        <th>Severity</th>
        <th>Finding</th>
        <th>Target</th>
        <th>Evidence</th>
        <th>Recommendation</th>
      </tr>
    </thead>
    <tbody>
      {rows or '<tr><td colspan="5">No findings recorded.</td></tr>'}
    </tbody>
  </table>
</body>
</html>
""",
        encoding="utf-8",
    )
    return path


def _finding_row(finding: dict[str, str]) -> str:
    severity = html.escape(finding["severity"].lower())
    return f"""<tr>
  <td class="{severity}">{html.escape(finding["severity"])}</td>
  <td>{html.escape(finding["title"])}</td>
  <td>{html.escape(finding["target"])}</td>
  <td>{html.escape(finding["evidence"])}</td>
  <td>{html.escape(finding["recommendation"])}</td>
</tr>"""

