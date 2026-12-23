# SuricataShield – Network Intrusion Detection and Prevention System (IDS/IPS)

## Project Overview

SuricataShield is a network security project focused on deploying and configuring Suricata to monitor network traffic, detect suspicious activities, generate security alerts, and block selected unwanted connections.

The project implements both Intrusion Detection System (IDS) and Intrusion Prevention System (IPS) functionalities within an isolated virtual laboratory. Custom Suricata rules are used to detect ICMP and TCP SYN traffic, while NFQUEUE and iptables integration enable packet inspection and traffic blocking.

## Objectives

- Deploy and configure Suricata on Ubuntu Server.
- Establish an isolated virtual network environment.
- Create custom rules for detecting suspicious network traffic.
- Implement IDS functionality and monitor security alerts.
- Configure IPS functionality using NFQUEUE and iptables.
- Test traffic detection and prevention using Kali Linux and Metasploitable 2.

## Tools & Technologies

- **Suricata 7.0.3** – Network intrusion detection and prevention engine.
- **Ubuntu Server 24.04.5 LTS** – Central gateway and Suricata host.
- **Kali Linux** – Testing machine used to generate network traffic.
- **Metasploitable 2** – Vulnerable target system.
- **Oracle VirtualBox** – Virtual laboratory environment.
- **iptables** – Firewall and packet forwarding configuration.
- **NFQUEUE** – Forwards selected packets to Suricata for inspection.
- **Nmap** – Generates TCP SYN scan traffic.
- **Ping** – Generates ICMP traffic for testing.
- **cURL** – Tests HTTP connection behaviour.

## Key Features

- Network traffic monitoring and inspection.
- Custom Suricata IDS rules.
- Custom IPS rules for selected traffic blocking.
- ICMP traffic detection.
- TCP SYN scan detection.
- Real-time security alert generation.
- NFQUEUE and iptables integration.
- ICMP and HTTP traffic blocking.
- Suricata log monitoring and verification.

## Implementation & Testing

The project was implemented using three virtual machines connected through two isolated internal networks.

Ubuntu Server was configured as the central gateway between Kali Linux and Metasploitable 2, allowing network traffic to pass through Suricata for inspection.

The implementation involved two main phases:

**1. Intrusion Detection System (IDS)**

Custom rules were configured to detect ICMP requests and TCP SYN traffic. Ping and Nmap were used to generate test traffic, and Suricata successfully generated corresponding alerts recorded in its `fast.log` file.

**2. Intrusion Prevention System (IPS)**

Suricata was integrated with iptables using NFQUEUE to inspect forwarded packets. Custom drop rules were tested against ICMP and HTTP traffic.

The tests successfully demonstrated ICMP packet blocking and HTTP connection blocking.

## Results & Observations

The following tests were successfully completed:

- **ICMP Detection:** Ping traffic was detected and logged.
- **TCP SYN Detection:** Nmap SYN scan activity was detected.
- **ICMP Blocking:** Ping requests were blocked, resulting in 100% packet loss.
- **HTTP Blocking:** HTTP connection attempts timed out due to traffic being blocked.
- **NFQUEUE Integration:** Matching forwarded packets were successfully passed to Suricata for inspection.

## Key Learnings

- Understanding the differences between IDS and IPS.
- Installing and configuring Suricata on Ubuntu Server.
- Configuring virtual networks, gateways and IPv4 forwarding.
- Creating custom Suricata detection and prevention rules.
- Using AF-PACKET for IDS monitoring.
- Integrating NFQUEUE and iptables for IPS functionality.
- Analysing network traffic and Suricata security alerts.
- Testing traffic detection and blocking using network security tools.

## Project Resources

The project repository is organised into the following directory:

- **Documentations/** – Contains the detailed project documentation and project presentation.

## Future Scope

Potential improvements include integrating Suricata with Wazuh SIEM, developing a real-time monitoring dashboard, adding advanced detection rules, reducing false positives, and automating IPS startup after system reboot.

---

*Developed as part of the LabMentix Cybersecurity Training Program.*
