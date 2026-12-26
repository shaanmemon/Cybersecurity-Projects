import socket
import time

priority_ports = [
    21, 22, 23,
    25, 53, 80,
    110, 143, 443,
    445, 993, 995,
    1433, 3306, 3389
]

priority_descriptions = {
    21: "Used for transferring files between systems.",
    22: "Used for secure remote access and administration.",
    23: "Used for remote terminal access without encryption.",
    25: "Used for sending email between mail servers.",
    53: "Used for domain name resolution on networks.",
    80: "Used for standard web traffic and websites.",
    110: "Used for retrieving emails from a mail server.",
    143: "Used for accessing and managing emails remotely.",
    443: "Used for secure encrypted web traffic.",
    445: "Used for Windows file and printer sharing.",
    993: "Used for secure IMAP email access.",
    995: "Used for secure POP3 email retrieval.",
    1433: "Used by Microsoft SQL Server databases.",
    3306: "Used by MySQL database servers.",
    3389: "Used for Windows Remote Desktop connections."
}


def priority_scan(target):

    open_ports = []

    start_time = time.time()

    for port in priority_ports:

        scanner = socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        )

        scanner.settimeout(0.1)

        result = scanner.connect_ex(
            (target, port)
        )

        if result == 0:

            try:
                service = socket.getservbyport(port)

            except OSError:
                service = "Unknown"

            open_ports.append(
                (port, service)
            )

        scanner.close()

    scan_time = round(
        time.time() - start_time,
        2
    )

    total_ports = len(priority_ports)

    closed_ports =(
        total_ports -
        len(open_ports)
    )

    return (
        open_ports,
        scan_time,
        total_ports,
        closed_ports
    )


def detailed_scan(target):

    import concurrent.futures

    open_ports = []

    start_time = time.time()

    def scan_port(port):

        scanner = socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        )

        scanner.settimeout(0.1)

        result = scanner.connect_ex(
            (target, port)
        )

        scanner.close()

        if result == 0:

            try:
                service = socket.getservbyport(port)

            except OSError:
                service = "Unknown"

            return (port, service)

        return None

    with concurrent.futures.ThreadPoolExecutor(
        max_workers=100
    ) as executor:

        results = executor.map(
            scan_port,
            range(1, 1024)
        )

    for result in results:

        if result is not None:

            open_ports.append(result)

    scan_time = round(
        time.time() - start_time,
        2
    )

    total_ports = 1024

    closed_ports = (
        total_ports -
        len(open_ports)
    )

    return (
        open_ports,
        scan_time,
        total_ports,
        closed_ports
    )
