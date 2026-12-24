# DVWA – Web Application Vulnerability Assessment & Exploitation

A hands-on web application security assessment conducted using **Damn Vulnerable Web Application (DVWA)** in an isolated laboratory environment.

The project focused on identifying, testing and demonstrating common web application vulnerabilities while understanding their potential security impact and remediation techniques.

## 🎯 Project Objectives

- Identify common web application vulnerabilities.
- Perform practical vulnerability testing and exploitation.
- Understand how insecure input handling affects application security.
- Inspect and modify HTTP requests using Burp Suite.
- Analyze exploitation results and their potential impact.
- Document findings and recommend appropriate security controls.

## 🛠️ Tools & Technologies

- **Kali Linux** – Penetration testing environment
- **DVWA** – Deliberately vulnerable web application
- **Burp Suite Community Edition** – HTTP request interception and analysis
- **Nmap** – Network and service reconnaissance
- **Firefox / Chromium** – Web application testing
- **Virtualization Platform** – Isolated laboratory environment

## 🔍 Vulnerabilities Tested

The project involved practical demonstrations of seven common web application vulnerabilities.

| Vulnerability | Testing Performed | Result |
|---|---|---|
| SQL Injection | Tested user-controlled input for SQL query manipulation | Successful |
| Command Injection | Tested whether application input could execute system commands | Successful |
| File Upload | Examined file validation and upload restrictions | Successful |
| Local File Inclusion (LFI) | Tested local file access through a vulnerable parameter | Successful |
| Blind SQL Injection | Compared application responses to true and false conditions | Successful |
| Stored Cross-Site Scripting (XSS) | Tested stored input for JavaScript execution in the browser | Successful |
| Brute Force | Tested authentication against repeated credential attempts | Successful |

## ⚙️ Methodology

### 1. Laboratory Setup
Configured DVWA in an isolated local environment and prepared Kali Linux for security testing.

### 2. Reconnaissance
Used Nmap to understand the network and service environment before testing the application.

### 3. Vulnerability Identification
Accessed individual DVWA modules and examined their normal application behaviour.

### 4. Practical Testing
Provided controlled inputs and tested vulnerable functionality, observing how the application processed them.

### 5. HTTP Request Analysis
Used Burp Suite to intercept, inspect and modify HTTP requests where required.

### 6. Result Verification
Compared application responses and verified successful vulnerability demonstrations.

### 7. Impact Analysis & Documentation
Analyzed the potential security impact of each finding, captured screenshots and documented suitable remediation measures.

## 📊 Key Findings & Security Impact

- **SQL Injection:** User-controlled input influenced the application's database query.
- **Command Injection:** Attacker-controlled input was processed as an operating-system command.
- **File Upload:** The application accepted a test file without sufficient restrictions at the tested security level.
- **Local File Inclusion:** Successfully accessed the local `/etc/passwd` file through the vulnerable functionality.
- **Blind SQL Injection:** Different responses were observed for true and false conditions.
- **Stored XSS:** Stored JavaScript executed when the affected content was displayed.
- **Brute Force:** Repeated authentication attempts resulted in successful authentication.

## 🛡️ Recommended Security Measures

1. Use prepared statements and parameterized database queries.
2. Avoid passing user-controlled input directly to operating-system commands.
3. Implement strict file-upload validation and store uploads outside executable directories.
4. Use secure file-handling mechanisms and restrict user-controlled file paths.
5. Apply parameterized queries to prevent Blind SQL Injection.
6. Implement context-aware output encoding and input sanitization to prevent XSS.
7. Enforce strong passwords, rate limiting, account protection and multi-factor authentication.

## 📚 Key Learning Outcomes

- Practical understanding of common web application vulnerabilities.
- Hands-on experience with DVWA vulnerability testing.
- HTTP request interception and analysis using Burp Suite.
- Understanding SQL Injection and Blind SQL Injection.
- Command Injection and Local File Inclusion concepts.
- File-upload security testing.
- Stored Cross-Site Scripting and authentication testing.
- Vulnerability analysis, evidence collection and security documentation.

## 📂 Project Structure

```text
DVWA-Security-Assessment/
├── Documentation/
│   └── DVWA-Project-Report.pdf
    └── (Optional, if uploaded separately)
```

## 🚀 Future Scope

- Perform additional web application security tests.
- Explore deeper file-upload security scenarios in an isolated lab.
- Study reverse-shell concepts and post-exploitation analysis.
- Explore Linux privilege-escalation techniques.
- Extend testing using the OWASP Web Security Testing Guide.

---

*Completed as part of the LabMentix Cybersecurity Training Program – 15-Day Hands-On Project.*
