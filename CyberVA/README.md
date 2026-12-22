# CyberVA - Vulnerability Assessment Framework

## Project Overview

CyberVA is a Python-based automated vulnerability assessment framework designed to simplify and streamline the process of identifying security weaknesses in networked systems.

The framework integrates multiple security tools into a unified workflow, automating reconnaissance, service enumeration, technology detection, vulnerability identification, and report generation.

## Objectives

- Automate the vulnerability assessment process.
- Integrate multiple security tools into a single workflow.
- Identify exposed services, outdated software, and potential vulnerabilities.
- Consolidate scan results into a structured format.
- Generate an HTML report with severity levels and remediation recommendations.

## Tools & Technologies

- **Python** – Workflow automation and result processing.
- **Nmap** – Network scanning and service enumeration.
- **WhatWeb** – Web technology identification.
- **Nikto** – Web server security assessment.
- **Nuclei** – Vulnerability detection.

## Key Features

- Automated execution of multiple security tools.
- Centralised scanning workflow.
- Result parsing and consolidation.
- Duplicate finding filtering.
- Severity-based vulnerability categorisation.
- Automated HTML report generation with security recommendations.

## Testing Environment

The framework was tested against **Metasploitable 2**, an intentionally vulnerable virtual machine designed for cybersecurity training and security assessments.

The assessment identified multiple security weaknesses, including known CVEs, default credentials, outdated software, and insecure configurations.

## Key Learnings

- Understanding the vulnerability assessment lifecycle.
- Integrating security tools through Python automation.
- Network reconnaissance and service enumeration.
- Vulnerability identification and analysis.
- Processing scan results and generating structured reports.

## Project Documentation

The detailed project report covers the methodology, implementation, testing, findings, challenges, and learning outcomes.

[View Detailed Project Documentation](CyberVa-Documentation.pdf)

## Future Scope

Potential improvements include authenticated scanning, additional security tool integrations, PDF and Excel report generation, and a real-time monitoring dashboard.

---

*Developed as part of the LabMentix Cybersecurity Training Program.*
