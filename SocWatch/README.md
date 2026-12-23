# SOCWatch – Real-Time Security Event Monitoring & Investigation

## Project Overview

SOCWatch is a security monitoring and investigation project implemented using Wazuh SIEM to demonstrate a basic Security Operations Centre (SOC) environment.

The project involved configuring a Wazuh Manager, connecting a Windows endpoint through the Wazuh Agent, and collecting and analysing security events through the Wazuh Dashboard and Threat Hunting interface.

It focused on authentication monitoring, SSH activity, source IP identification, File Integrity Monitoring, and the investigation of security events.

## Objectives

- Set up a centralised security monitoring environment using Wazuh.
- Connect a Windows endpoint using the Wazuh Agent.
- Collect and analyse endpoint security logs.
- Monitor successful and failed authentication attempts.
- Investigate SSH authentication activity and identify source IP addresses.
- Configure and test File Integrity Monitoring.
- Analyse security events using Wazuh rules and MITRE ATT&CK mappings.

## Tools & Technologies

- **Wazuh Manager** – Centralised security monitoring and log analysis.
- **Wazuh Agent** – Endpoint log collection and forwarding.
- **Wazuh Dashboard** – Security event visualisation and investigation.
- **Windows OS** – Monitored endpoint.
- **SSH / SSHD** – Authentication activity monitoring.
- **PowerShell** – Generating file activities for FIM testing.
- **MITRE ATT&CK** – Classification of detected adversary techniques.

## Key Features

- Centralised security log collection and normalisation.
- Real-time security event monitoring.
- Successful and failed authentication detection.
- SSH authentication monitoring.
- Source IP identification through event details.
- File Integrity Monitoring (FIM).
- Detection of file creation, modification and deletion.
- Security event analysis using Wazuh rules and severity levels.
- MITRE ATT&CK technique mapping.

## Monitoring & Investigation

The project involved several practical monitoring and investigation activities:

- **Authentication Monitoring:** Generated and analysed successful and failed login attempts.
- **SSH Monitoring:** Observed authentication attempts involving existing and non-existent users.
- **Source IP Tracking:** Examined the `data.srcip` field to identify the source associated with SSH activity.
- **File Integrity Monitoring:** Tested file creation, modification and deletion in a monitored directory.
- **MITRE ATT&CK Mapping:** Examined the T1110.001 – Password Guessing technique associated with an authentication failure detection.
- **Event Investigation:** Used the Wazuh Events interface and Threat Hunting dashboard to review timestamps, rule descriptions, severity levels and event activity.

## Results & Observations

- Successfully connected a Windows endpoint to the Wazuh Manager.
- Collected and displayed structured security events.
- Observed successful and failed authentication events.
- Detected SSH authentication attempts involving non-existent users.
- Identified source IP information from authentication events.
- Verified File Integrity Monitoring through file creation, modification and deletion.
- Analysed security events with associated MITRE ATT&CK information.
- Used the Wazuh dashboard to review collected security activity.

## Key Learnings

- Understanding SIEM architecture and basic SOC operations.
- Configuring Wazuh Manager and Agents.
- Centralised log collection and event normalisation.
- Authentication and SSH event monitoring.
- Source IP identification and security event investigation.
- Configuring and testing File Integrity Monitoring.
- Analysing Wazuh alerts and MITRE ATT&CK mappings.

## Project Resources

The project repository is organised into the following directory:

- **Documentations/** – Contains the detailed project documentation, project presentation, and Wazuh-generated report.

## Future Scope

The project can be expanded by integrating additional endpoints and log sources, developing customised detection rules, implementing automated alerting and response, and exploring more advanced threat-hunting techniques.

---

*Developed as part of the LabMentix Cybersecurity Training Program.*\
