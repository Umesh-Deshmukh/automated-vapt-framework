import argparse
from pathlib import Path

from .config import ScanConfig, write_example_config
from .reporting import write_html_report, write_json_report
from .scanner import Scanner


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="vapt-framework",
        description="Automated VAPT Framework for authorized assessments.",
    )
    subcommands = parser.add_subparsers(dest="command", required=True)

    init_config = subcommands.add_parser("init-config", help="Write an example config.")
    init_config.add_argument("path", help="Where to write the config JSON.")

    scan = subcommands.add_parser("scan", help="Run an authorized assessment.")
    scan.add_argument("--config", required=True, help="Path to scan config JSON.")
    scan.add_argument("--out", default="reports", help="Directory for generated reports.")

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "init-config":
        write_example_config(Path(args.path))
        print(f"Wrote example config to {args.path}")
        return 0

    if args.command == "scan":
        config = ScanConfig.from_file(Path(args.config))
        result = Scanner(config).run()

        out_dir = Path(args.out)
        json_path = write_json_report(result, out_dir)
        html_path = write_html_report(result, out_dir)

        print(f"Scan complete: {len(result.findings)} finding(s)")
        print(f"JSON report: {json_path}")
        print(f"HTML report: {html_path}")
        return 0

    parser.print_help()
    return 1


if __name__ == "__main__":
    raise SystemExit(main())

