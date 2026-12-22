import re


# ==========================
# NMAP PARSER
# ==========================

def parse_nmap(output):

    ports = []

    for line in output.splitlines():

        match = re.match(r"(\d+)/tcp\s+open\s+(\S+)\s+(.*)", line)

        if match:

            ports.append({
                "port": match.group(1),
                "service": match.group(2),
                "version": match.group(3)
            })

    return ports


# ==========================
# WHATWEB PARSER
# ==========================

def parse_whatweb(output):

    technologies = []

    for line in output.splitlines():

        if "[" in line and "]" in line:

            parts = line.split("]")

            if len(parts) > 1:

                technologies.append(parts[1].strip())

    return technologies


# ==========================
# NIKTO PARSER
# (Summary Only)
# ==========================

def parse_nikto(output):

    findings = []

    seen = set()

    keywords = [

        "trace",
        "phpmyadmin",
        "phpinfo",
        "directory",
        "cookie",
        "header",
        "cgi",
        "admin",
        "index",
        "robots",
        "backup",
        "config"

    ]

    for line in output.splitlines():

        line = line.strip()

        if not line.startswith("+"):
            continue

        lower = line.lower()

        for keyword in keywords:

            if keyword in lower:

                if keyword not in seen:

                    findings.append(line)

                    seen.add(keyword)

                break

    return findings


# ==========================
# NUCLEI PARSER
# ==========================

def parse_nuclei(output):

    findings = []
    seen = set()

    for line in output.splitlines():

        line = line.strip()

        if not line.startswith("["):
            continue

        matches = re.findall(r"\[(.*?)\]", line)

        if len(matches) < 3:
            continue

        title = matches[0]
        severity = matches[2].capitalize()

        cve = "N/A"

        if title.upper().startswith("CVE-"):
            cve = title

        # Skip duplicate titles
        if title in seen:
            continue

        seen.add(title)

        recommendation = (
            "Update the affected software "
            "or apply the latest security patches."
        )

        findings.append({
            "title": title,
            "cve": cve,
            "severity": severity,
            "description": line,
            "recommendation": recommendation
        })

    return findings[:8]
    
        # ==========================
# MAIN PARSER
# ==========================

def parse_results(results):

    parsed = {}

    # --------------------------
    # Nmap
    # --------------------------

    if "nmap" in results:
        parsed["ports"] = parse_nmap(results["nmap"])

    # --------------------------
    # WhatWeb
    # --------------------------

    if "whatweb" in results:
        parsed["technologies"] = parse_whatweb(results["whatweb"])

    # --------------------------
    # Nikto Summary
    # --------------------------

    if "nikto" in results:
        parsed["nikto"] = parse_nikto(results["nikto"])

    # --------------------------
    # Nuclei Vulnerabilities
    # --------------------------

    if "nuclei" in results:
        parsed["nuclei"] = parse_nuclei(results["nuclei"])

    return parsed

