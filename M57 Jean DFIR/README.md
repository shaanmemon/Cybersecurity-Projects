# M57-Jean – Digital Forensics & Incident Response

## Overview

M57-Jean is a digital forensics investigation project completed as part of the LabMentix Cybersecurity Training Program.

The project involved examining a provided Windows XP forensic disk image using Autopsy to identify artifacts related to suspicious communication and possible disclosure of confidential information.

The investigation focused on email activity, file access, user activity, USB device connections and timeline correlation.

## Tools Used

| Tool / Component | Purpose |
|---|---|
| Autopsy 4.23.1 | Digital forensic examination |
| E01 Forensic Image | Source evidence |
| Autopsy Ingest Modules | Artifact extraction and analysis |
| Autopsy Timeline | Event correlation |

## Investigation Performed

- Created a forensic case in Autopsy.
- Added and processed the provided E01 forensic image.
- Examined email and communication artifacts.
- Investigated activity associated with the confidential `m57biz.xls` spreadsheet.
- Examined recent-document and application activity.
- Identified connected USB and removable-media devices.
- Correlated relevant events using the forensic timeline.
- Reviewed deleted and unallocated artifacts.
- Tagged and documented relevant findings.

## Key Findings

1. **Suspicious Email:** Identified an email requesting sensitive information with the subject "Please send me the information now".

2. **Confidential File Activity:** Identified `m57biz.xls` in Jean's user profile and associated recent-document activity.

3. **USB Device Activity:** Identified an iCreate Technologies Corp. 256 MB flash-storage device connected during the relevant timeframe.

4. **Application Activity:** Identified related Microsoft Excel, Outlook and user activity.

5. **Timeline Correlation:** Correlated USB activity, temporary-directory activity and spreadsheet-related artifacts occurring within a short timeframe.

6. **Deleted and Unallocated Data:** Examined deleted and unallocated artifacts identified during forensic processing.

## Investigation Conclusion

The examination identified multiple artifacts relevant to the suspected disclosure of confidential information.

The suspicious email, spreadsheet-related activity, application artifacts and USB device activity provided useful investigative context.

However, the available evidence did not independently establish that the spreadsheet was transferred to the USB device.

## Repository Contents

- `Documentation/` – Detailed project report, presentation and Autopsy-generated report.
- 
## Note

The original E01 forensic evidence image files are not included in this repository due to their large size. The repository contains the project documentation and reports for reference.

