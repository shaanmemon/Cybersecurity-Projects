# ApiCore – API Security Analysis Platform

## Project Overview

ApiCore is a Python-based automated API Security Analysis Platform designed to assess the security posture of REST APIs.

The application provides a graphical interface where users can enter an API endpoint and perform multiple security assessments. It analyses API responses, identifies potential security weaknesses, evaluates overall risk, and automatically generates a detailed PDF security assessment report.

The project focuses on identifying common API security issues through automated testing and structured vulnerability analysis.

## Objectives

- Develop an automated API security assessment platform.
- Perform multiple security checks against REST API endpoints.
- Identify common API security weaknesses.
- Analyse authentication mechanisms and API configurations.
- Evaluate security findings based on severity.
- Calculate an overall risk level and estimated CVSS score.
- Generate detailed PDF security assessment reports.

## Tools & Technologies

- **Python** – Core programming language.
- **Tkinter** – Graphical user interface development.
- **Requests** – HTTP communication and API response analysis.
- **ReportLab** – Automated PDF report generation.
- **JSONPlaceholder API** – Public REST API used for testing and validation.
- **Visual Studio Code** – Development and debugging environment.

## Key Features

- User-friendly graphical interface for API assessments.
- Automated API connectivity verification.
- Security headers analysis.
- Authentication and HTTP methods testing.
- Cross-Origin Resource Sharing (CORS) analysis.
- Rate limiting assessment.
- Information disclosure detection.
- Broken Object Level Authorization (BOLA) analysis.
- Mass assignment analysis.
- Severity-based security findings.
- Overall risk assessment and estimated CVSS score.
- Automated PDF security report generation.

## Security Assessment Modules

The platform performs security checks across multiple areas:

- **Security Headers:** Identifies missing recommended HTTP security headers.
- **Authentication:** Examines authentication requirements and unauthenticated API responses.
- **HTTP Methods:** Checks supported methods such as GET, POST, PUT, PATCH and DELETE.
- **CORS:** Analyses cross-origin access configurations.
- **Rate Limiting:** Evaluates request throttling and HTTP 429 responses.
- **Information Disclosure:** Checks for exposed server, technology and version information.
- **BOLA:** Performs basic object-level authorization testing using modified resource identifiers.
- **Mass Assignment:** Checks how APIs handle unexpected parameters.
- **Risk Assessment:** Consolidates findings and estimates the overall security risk.

## Testing Environment

ApiCore was developed and tested locally on a Windows-based environment using Python and Visual Studio Code.

The JSONPlaceholder public REST API was used as the primary testing target to validate the implemented security assessment modules.

## Results & Observations

The assessment identified several security observations, including:

- Missing recommended HTTP security headers.
- Authentication configuration observations.
- Multiple supported HTTP methods.
- CORS configuration observations.
- Rate limiting behaviour.
- Information disclosure checks.
- Potential BOLA-related findings.
- Mass assignment test results.

The application consolidated these findings into a structured security assessment report containing severity levels, observations, recommendations, an overall risk rating and an estimated CVSS score.

## Key Learnings

- Understanding REST API architecture and security.
- Automating API security assessments using Python.
- Working with HTTP requests and API responses.
- Understanding common API security vulnerabilities.
- Developing graphical applications using Tkinter.
- Integrating multiple security assessment modules.
- Evaluating findings using severity levels and risk scoring.
- Generating structured PDF reports using ReportLab.

## Project Resources

The project repository is organised into the following directories:

- **Documentations/** – Contains the detailed project documentation, presentation and ApiCore-generated security assessment report.
- **Source-Code/** – Contains the Python implementation files used for the GUI, API security checks, assessment engine and report generation.

## Future Scope

Potential improvements include authenticated API testing, additional OWASP API Security Top 10 checks, OpenAPI/Swagger analysis, multi-threaded scanning, enhanced result visualisation and integration with tools such as Burp Suite and Postman.

---

*Developed as part of the LabMentix Cybersecurity Training Program.*
