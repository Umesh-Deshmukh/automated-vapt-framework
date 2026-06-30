# Automated VAPT Framework

A lightweight, extensible **Vulnerability Assessment and Penetration Testing (VAPT) Framework** built in Python for authorized security testing.

This framework automates vulnerability scanning and generates detailed security reports in multiple formats.

---

## Project Overview

The Automated VAPT Framework is designed to simplify and automate common security assessment tasks. It performs vulnerability checks on authorized targets and generates structured reports to help security professionals identify and analyze risks.

This project is useful for:
- Security Researchers
- Penetration Testers
- Cybersecurity Students
- Ethical Hackers

---

## Features

- Target allowlisting before scanning
- TCP Port Scanning
- HTTP Security Header Checks
- TLS Certificate Validation
- Risk Severity Classification
- JSON Report Generation
- HTML Report Generation
- Easy Configuration via JSON

---

## Tech Stack

- Python 3.x
- JSON
- HTML
- VS Code
- Git
- GitHub

---

## Project Structure

```bash
automated-vapt-framework/
│
├── reports/
│   ├── vapt-report.html
│   └── vapt-report.json
│
├── vapt_framework/
│   ├── checks/
│   │   ├── http_headers.py
│   │   ├── tcp_ports.py
│   │   └── tls_certificate.py
│   │
│   ├── __main__.py
│   ├── config.py
│   ├── models.py
│   ├── reporting.py
│   └── scanner.py
│
├── config.example.json
├── config.localhost.json
├── run_vapt.bat
└── README.md
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/Umesh-Deshmukh/automated-vapt-framework.git
```

Move to project folder:

```bash
cd automated-vapt-framework
```

Install required dependencies:

```bash
pip install -r requirements.txt
```

---

## Usage

Run the framework:

```bash
python -m vapt_framework scan --config config.localhost.json
```

Or run using batch file:

```bash
run_vapt.bat
```

---

## Output Reports

After successful scan, reports are generated in:

```bash
reports/
```

Generated reports:
- vapt-report.json
- vapt-report.html

---

## Example Findings

The framework detects:
- Open TCP Ports
- Missing Security Headers
- Weak TLS Configuration
- Certificate Issues

---

## Sample Output

```bash
Scan complete: 3 findings
JSON report: reports/vapt-report.json
HTML report: reports/vapt-report.html
```

---

## Security Checks Included

### TCP Port Scanning
Detects open ports and exposed services.

### HTTP Security Header Checks
Checks for:
- Content-Security-Policy
- X-Frame-Options
- X-Content-Type-Options

### TLS Certificate Validation
Checks:
- Certificate validity
- Expiry
- TLS security issues

---

## Future Enhancements

Planned improvements:
- SQL Injection Detection
- XSS Detection
- Directory Enumeration
- Subdomain Enumeration
- CVE Mapping
- CVSS Scoring
- PDF Report Generation
- OWASP Top 10 Mapping
- AI-based Risk Analysis

---

## Applications

This framework can be used in:
- Web Application Security Testing
- Network Security Assessment
- Internal Security Audits
- Penetration Testing Labs
- Cybersecurity Learning

---

## Learning Outcomes

This project helped improve my skills in:
- Python Development
- Vulnerability Assessment
- Penetration Testing
- Security Reporting
- Cybersecurity Automation

---

## Author

**Umesh Deshmukh**  
B.Tech CSE (Cyber Security & Digital Forensics)  
Sandip University

GitHub: https://github.com/Umesh-Deshmukh

---

## Disclaimer

This tool is developed strictly for **educational purposes and authorized security testing only**.

Unauthorized use against systems without permission is strictly prohibited.

---# Automated VAPT Framework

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

