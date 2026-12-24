# ByteEagle – Linux Penetration Testing & Privilege Escalation

## Project Overview
ByteEagle is a practical Linux penetration-testing lab focused on identifying vulnerabilities, discovering exposed services, obtaining system access, and escalating privileges to the root user.

The assessment was performed against the ByteEagle Linux virtual machine using ethical hacking methodologies and tools available in Kali Linux.

## Objectives
- Identify and verify the target machine.
- Perform network scanning and service enumeration.
- Explore SMB shares and discover sensitive information.
- Identify and decode exposed credentials.
- Establish SSH access to the target system.
- Escalate privileges from a standard user to root.
- Retrieve the final flags and document the assessment.

## Tools & Technologies
- Kali Linux
- Nmap
- Zenmap
- Netdiscover
- Enum4linux
- SMBClient
- CyberChef
- Base64 utility
- SSH

## Methodology & Implementation

### 1. Target Identification
Identified the ByteEagle virtual machine's IP address and verified network connectivity using a ping test.

### 2. Service Enumeration
Performed a full-port Nmap scan with service-version detection and verified the results using Zenmap.

The scan identified SSH, HTTP, and SMB-related services.

### 3. SMB Enumeration
Used Enum4linux to gather information about the target and identify available SMB shares. Further exploration with SMBClient revealed an accessible share containing files and useful information.

### 4. Credential Discovery
Examined the files retrieved from the SMB share and identified Base64-encoded data. Decoded it using CyberChef to discover credentials for SSH access.

### 5. SSH Access
Established an SSH session using the discovered credentials and verified access to the target as the user `wavex`.

### 6. Privilege Escalation
Investigated writable directories and discovered a script containing credentials for another user, `aveng`. Switched to that account and used its sudo privileges to obtain root access.

### 7. Flag Retrieval
Accessed the root directory and retrieved the final flag, completing the lab objective.

## Results & Outcome
- Successfully identified the target machine and its exposed services.
- Discovered an accessible SMB share.
- Retrieved and decoded credentials.
- Established remote access through SSH.
- Escalated privileges from `wavex` to `aveng` and finally to `root`.
- Successfully retrieved the flags and completed the ByteEagle lab.

## Key Learnings
- Linux network reconnaissance and service enumeration.
- SMB share discovery and exploration.
- Identifying and decoding encoded information.
- SSH-based remote system access.
- Linux user and permission investigation.
- Privilege escalation and post-exploitation analysis.

## Project Documentation
The `Documentations/` folder contains the detailed project report, including the step-by-step methodology, terminal outputs, screenshots, and results.

## Project Structure
```text
ByteEagle/
├── Documentations/
│   └── ByteEagle-Documentation.pdf
└── README.md
```

## Disclaimer
This project was performed in a controlled virtual lab environment for educational purposes and cybersecurity skill development. All testing was conducted against the designated lab machine.
