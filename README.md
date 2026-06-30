# Automated VAPT Framework

A lightweight, extensible Vulnerability Assessment and Penetration Testing framework for authorized security testing.

This MVP includes:

- Target allowlisting before scanning
- TCP port checks
- HTTP security header checks
- TLS certificate validation checks
- Risk-rated findings
- JSON and HTML reports
- A simple plugin-style check structure

Use this tool only on systems you own or have explicit written permission to test.

## Quick Start

```powershell
python -m vapt_framework --help
python -m vapt_framework init-config config.example.json
python -m vapt_framework scan --config config.example.json --out reports
```

## Example Config

```json
{
  "project_name": "Demo Assessment",
  "targets": ["https://example.com"],
  "allowed_targets": ["example.com"],
  "ports": [80, 443, 8080, 8443],
  "timeout_seconds": 3
}
```

## Project Structure

```text
vapt_framework/
  __main__.py
  config.py
  models.py
  scanner.py
  reporting.py
  checks/
    tcp_ports.py
    http_headers.py
    tls_certificate.py
```

