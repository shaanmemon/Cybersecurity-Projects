import subprocess
import os

# Create scans folder if it doesn't exist
os.makedirs("scans", exist_ok=True)


def run_command(command, output_file):

    try:
        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True
        )

        # Save output
        with open(f"scans/{output_file}", "w") as file:
            file.write(result.stdout)

        return result.stdout

    except Exception as e:
        return f"Error: {e}"

def run_nuclei(target):

    print("\n======================================")
    print(" STEP 4 : NUCLEI VULNERABILITY SCAN")
    print("======================================\n")

    print("[+] Running Nuclei...\n")

    run_command(
        f"nuclei -u http://{target} -severity high,critical -nc -silent -o scans/nuclei_scan.txt",
        "nuclei_scan.txt"
    )

    with open("scans/nuclei_scan.txt", "r") as file:
        nuclei_output = file.read()

    print("[✓] Nuclei Completed")
    print("[✓] Results saved to scans/nuclei_scan.txt\n")

    return nuclei_output


def quick_scan(target):

    results = {}

    print("\n======================================")
    print("        QUICK ENUMERATION")
    print("======================================\n")

    print("[+] Running Nmap...\n")

    nmap_output = run_command(
        f"nmap -T4 -sV {target}",
        "nmap_scan.txt"
    )

    print(nmap_output)

    print("[✓] Nmap Completed\n")

    results["nmap"] = nmap_output

    return results


def full_scan(target):

    results = {}

    print("\n======================================")
    print(" STEP 1 : ENUMERATION")
    print("======================================\n")

    print("[+] Running Nmap...\n")

    nmap_output = run_command(
        f"nmap -T4 -sV {target}",
        "nmap_scan.txt"
    )

    print(nmap_output)

    print("[✓] Nmap Completed\n")

    results["nmap"] = nmap_output

    print("\n======================================")
    print(" STEP 2 : TECHNOLOGY DETECTION")
    print("======================================\n")

    print("[+] Running WhatWeb...\n")

    whatweb_output = run_command(
        f"whatweb {target}",
        "whatweb_scan.txt"
    )

    print(whatweb_output)

    print("[✓] WhatWeb Completed\n")

    results["whatweb"] = whatweb_output

    print("\n======================================")
    print(" STEP 3 : WEB VULNERABILITY SCAN")
    print("======================================\n")

    print("[+] Running Nikto...\n")

    nikto_output = run_command(
        f"nikto -h {target} -maxtime 60",
        "nikto_scan.txt"
    )

    print(nikto_output)

    print("[✓] Nikto Completed\n")

    results["nikto"] = nikto_output

    nuclei_output = run_nuclei(target)

    results["nuclei"] = nuclei_output

    print("\n======================================")
    print(" Assessment Completed Successfully!")
    print("======================================\n")

    return results
