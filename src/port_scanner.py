import socket
import time
from concurrent.futures import ThreadPoolExecutor, as_completed


COMMON_SERVICES = {
    20: "FTP Data",
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    111: "RPC",
    135: "MS RPC",
    139: "NetBIOS",
    143: "IMAP",
    161: "SNMP",
    389: "LDAP",
    443: "HTTPS",
    445: "SMB",
    587: "SMTP Submission",
    631: "IPP",
    993: "IMAPS",
    995: "POP3S",
    1433: "Microsoft SQL Server",
    1521: "Oracle",
    3306: "MySQL",
    3389: "RDP",
    5432: "PostgreSQL",
    5900: "VNC",
    6379: "Redis",
    8080: "HTTP Alternate",
    8443: "HTTPS Alternate"
}


QUICK_PORTS = [
    21,
    22,
    23,
    25,
    53,
    80,
    110,
    143,
    443,
    445,
    3389,
    8080
]


COMMON_PORTS = [
    20,
    21,
    22,
    23,
    25,
    53,
    67,
    68,
    69,
    80,
    110,
    111,
    123,
    135,
    137,
    138,
    139,
    143,
    161,
    389,
    443,
    445,
    465,
    587,
    631,
    993,
    995,
    1433,
    1521,
    3306,
    3389,
    5432,
    5900,
    6379,
    8080,
    8443
]


def scan_port(target, port, timeout=0.5):

    try:

        with socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        ) as scanner:

            scanner.settimeout(timeout)

            result = scanner.connect_ex(
                (target, port)
            )

            if result == 0:

                service = COMMON_SERVICES.get(
                    port,
                    "Service inconnu"
                )

                return {
                    "port": port,
                    "state": "OPEN",
                    "service": service
                }

    except OSError:

        return None

    return None


def scan_ports(
    target,
    ports,
    max_workers=100,
    timeout=0.5
):

    open_ports = []

    start_time = time.time()

    with ThreadPoolExecutor(
        max_workers=max_workers
    ) as executor:

        futures = [
            executor.submit(
                scan_port,
                target,
                port,
                timeout
            )
            for port in ports
        ]

        total_ports = len(futures)

        completed = 0

        for future in as_completed(
            futures
        ):

            completed += 1

            result = future.result()

            if result:

                open_ports.append(
                    result
                )

                print(
                    f"\n✓ Port "
                    f"{result['port']} "
                    f"OPEN — "
                    f"{result['service']}"
                )

            if (
                completed % 100 == 0
                or completed == total_ports
            ):

                print(
                    f"\rProgression : "
                    f"{completed}/{total_ports}",
                    end="",
                    flush=True
                )

    duration = (
        time.time() - start_time
    )

    open_ports.sort(
        key=lambda item: item["port"]
    )

    return open_ports, duration


def get_scan_ports(
    scan_type,
    start_port=None,
    end_port=None
):

    if scan_type == "quick":

        return QUICK_PORTS

    if scan_type == "common":

        return COMMON_PORTS

    if scan_type == "full":

        return range(
            1,
            65536
        )

    if scan_type == "custom":

        if (
            start_port is None
            or end_port is None
        ):

            raise ValueError(
                "Plage de ports manquante."
            )

        if (
            start_port < 1
            or end_port > 65535
            or start_port > end_port
        ):

            raise ValueError(
                "Plage de ports invalide."
            )

        return range(
            start_port,
            end_port + 1
        )

    raise ValueError(
        "Type de scan invalide."
    )
