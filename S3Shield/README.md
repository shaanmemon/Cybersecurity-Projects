# S3Shield – AWS Cloud Storage Security Assessment

S3Shield is a cloud security assessment project focused on identifying and improving security misconfigurations in Amazon S3 buckets using **AWS and ScoutSuite**.

The project involved creating AWS S3 buckets, auditing their security configurations, identifying potential risks, implementing corrective measures, and performing a final security assessment.

## 🎯 Project Objectives

- Understand Amazon S3 security and cloud storage risks.
- Identify common S3 security misconfigurations.
- Perform automated cloud security auditing using ScoutSuite.
- Improve bucket security through appropriate configurations.
- Verify security improvements through a final assessment.

## 🛠️ Tools & Technologies

- **Amazon Web Services (AWS)**
- **Amazon S3**
- **ScoutSuite 5.14.0**
- **AWS CLI v2**
- **Python 3.11.9**
- **Windows 11**

## 🔍 Assessment Workflow

1. **AWS Environment Setup** – Configured the AWS environment and created an IAM audit user with the SecurityAudit policy.
2. **S3 Bucket Creation** – Created a main storage bucket and a separate logging bucket.
3. **Initial Security Assessment** – Used ScoutSuite to scan the AWS environment and identify potential security misconfigurations.
4. **Finding Analysis** – Reviewed the identified warnings and assessed their security impact.
5. **Security Remediation** – Applied corrective configurations wherever possible.
6. **Final Verification** – Ran ScoutSuite again to review the updated security configuration.

## ⚠️ Initial Findings

The initial ScoutSuite assessment identified four warning categories:

| Finding | Initial Status |
|---|---|
| Server Access Logging Disabled | Warning |
| Clear-Text HTTP Communication Allowed | Warning |
| MFA Delete Not Enabled | Warning |
| Bucket Versioning Not Enabled | Warning |

## 🔧 Remediation & Results

| Security Issue | Action Taken | Final Status |
|---|---|---|
| HTTP Communication | Configured HTTPS-only bucket policy using `aws:SecureTransport` | Improved |
| Server Access Logging | Enabled logging on the main bucket and configured a separate destination bucket | Configured |
| Bucket Versioning | Enabled S3 bucket versioning | Enabled |
| MFA Delete | Could not complete required root-user authentication and MFA configuration | Pending |

**Additional security verification:**
- Block Public Access settings were checked.
- SSE-S3 server-side encryption was verified.
- A final ScoutSuite scan was performed to review the updated configuration.

*Note: The destination logging bucket retained a logging-related warning because it was intentionally not configured to log its own access activity.*

## 📂 Project Structure

```text
S3Shield/
├── Documentation/
│   └── S3Shield-Documentation.pdf
├── Presentation/
│   └── S3Shield-Presentation.pptx
└── README.md
```

## 📚 Key Learning Outcomes

- Understanding AWS S3 storage and security configurations.
- Working with IAM users and permissions.
- Performing cloud security assessments using ScoutSuite.
- Identifying and analysing cloud storage misconfigurations.
- Implementing HTTPS-only access policies.
- Configuring server access logging and bucket versioning.
- Understanding the importance of MFA Delete and cloud security auditing.

## 🚀 Future Improvements

- Enable MFA Delete with the required root-user authentication and MFA setup.
- Implement scheduled cloud security assessments.
- Extend security assessments to additional AWS services such as EC2, IAM and VPC.
- Configure alerts for suspicious access and configuration changes.
- Explore automated remediation for common misconfigurations.

---

*This project was completed as part of the LabMentix Cybersecurity Training Program.*
