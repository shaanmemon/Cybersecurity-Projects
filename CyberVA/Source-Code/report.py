import os
from parser import parse_results


def generate_report(target, results):

    parsed = parse_results(results)
    print("\n========== DEBUG ==========")
    print(parsed["nuclei"])
    print("Total Nuclei Findings:", len(parsed["nuclei"]))
    print("===========================\n")

    os.makedirs("reports", exist_ok=True)

    filename = "reports/CyberVA_Report.txt"

    with open(filename, "w") as report:

        # =====================================================
        # HEADER
        # =====================================================

        report.write("=" * 70 + "\n")
        report.write("        CyberVA Vulnerability Assessment Report\n")
        report.write("=" * 70 + "\n\n")

        report.write(f"Target : {target}\n\n")

        report.write("EXECUTIVE SUMMARY\n")
        report.write("-" * 70 + "\n")
        report.write(
            "This assessment was performed using open-source security tools.\n"
        )
        report.write(
            "The objective was to identify exposed services,\n"
        )
        report.write(
            "technologies and potential security vulnerabilities.\n\n"
        )

        # =====================================================
        # ENUMERATION
        # =====================================================

        report.write("=" * 70 + "\n")
        report.write("1. ENUMERATION\n")
        report.write("=" * 70 + "\n\n")

        if "ports" in parsed:

            if len(parsed["ports"]) == 0:

                report.write("No open ports detected.\n")

            else:

                for port in parsed["ports"]:

                    report.write(f"Port       : {port['port']}\n")
                    report.write(f"Service    : {port['service']}\n")
                    report.write(f"Version    : {port['version']}\n")
                    report.write("-" * 70 + "\n")

        # =====================================================
        # TECHNOLOGY DETECTION
        # =====================================================

        report.write("\n")
        report.write("=" * 70 + "\n")
        report.write("2. TECHNOLOGY DETECTION\n")
        report.write("=" * 70 + "\n\n")

        if "technologies" in parsed:

            if len(parsed["technologies"]) == 0:

                report.write("No technologies detected.\n")

            else:

                for tech in parsed["technologies"]:

                    report.write(f"- {tech}\n")

        # =====================================================
        # WEB SERVER ANALYSIS (NIKTO)
        # =====================================================

        report.write("\n")
        report.write("=" * 70 + "\n")
        report.write("3. WEB SERVER ANALYSIS\n")
        report.write("=" * 70 + "\n\n")

        if "nikto" in parsed:

            if len(parsed["nikto"]) == 0:

                report.write("No significant observations.\n")

            else:

                for finding in parsed["nikto"]:

                    report.write(f"• {finding}\n")

        # =====================================================
        # CONFIRMED VULNERABILITIES (NUCLEI)
        # =====================================================

        report.write("\n")
        report.write("=" * 70 + "\n")
        report.write("4. CONFIRMED VULNERABILITIES\n")
        report.write("=" * 70 + "\n")

        if "nuclei" in parsed:

            if len(parsed["nuclei"]) == 0:

                report.write("\nNo confirmed vulnerabilities detected.\n")

            else:

                count = 1

                for finding in parsed["nuclei"]:

                    report.write("\n")
                    report.write(f"Finding {count}\n")
                    report.write("-" * 70 + "\n")

                    report.write(
                        f"Title          : {finding['title']}\n"
                    )

                    report.write(
                        f"CVE ID         : {finding['cve']}\n"
                    )

                    report.write(
                        f"Severity       : {finding['severity']}\n\n"
                    )

                    report.write("Evidence:\n")

                    for line in finding["description"].split("\n"):

                        report.write(f"  • {line}\n")

                    report.write("\n")

                    report.write(
                        f"Recommendation : {finding['recommendation']}\n"
                    )

                    report.write("-" * 70 + "\n")

                    count += 1
                            # =====================================================
        # GENERAL RECOMMENDATIONS
        # =====================================================

        report.write("\n")
        report.write("=" * 70 + "\n")
        report.write("5. GENERAL RECOMMENDATIONS\n")
        report.write("=" * 70 + "\n\n")

        report.write("- Keep the operating system and installed software updated.\n")
        report.write("- Apply the latest security patches.\n")
        report.write("- Disable unnecessary services and ports.\n")
        report.write("- Remove default credentials.\n")
        report.write("- Enable HTTP security headers.\n")
        report.write("- Restrict access to sensitive files and directories.\n")
        report.write("- Perform regular vulnerability assessments.\n")

        # =====================================================
        # CONCLUSION
        # =====================================================

        report.write("\n")
        report.write("=" * 70 + "\n")
        report.write("6. CONCLUSION\n")
        report.write("=" * 70 + "\n\n")

        report.write(
            "CyberVA successfully performed enumeration, technology "
            "detection, web server analysis and vulnerability assessment "
            "using integrated open-source security tools. "
            "The identified vulnerabilities should be reviewed and "
            "appropriate remediation measures should be implemented to "
            "improve the overall security posture of the target system.\n"
        )

    print("\n==============================================")
    print("Report Generated Successfully!")
    print(f"Saved to : {filename}")
    print("==============================================")
