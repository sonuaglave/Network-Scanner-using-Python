
import platform
import subprocess
import socket
from concurrent.futures import ThreadPoolExecutor


# Common TCP ports
COMMON_PORTS = [22, 80, 443, 445, 3389]


def check_host(ip):
    """Check whether a device responds to ping."""

    system = platform.system().lower()

    if system == "windows":
        command = ["ping", "-n", "1", "-w", "700", str(ip)]
    else:
        command = ["ping", "-c", "1", "-W", "1", str(ip)]

    try:
        result = subprocess.run(
            command,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            timeout=2
        )

        return result.returncode == 0

    except (subprocess.TimeoutExpired, OSError):
        return False


def scan_port(ip, port):
    """Check whether a TCP port is open."""

    try:
        with socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        ) as sock:

            sock.settimeout(0.5)
            result = sock.connect_ex((str(ip), port))

            return result == 0

    except OSError:
        return False


def scan_device(ip):
    """Scan one device and its selected ports."""

    if not check_host(ip):
        return None

    open_ports = []

    for port in COMMON_PORTS:
        if scan_port(ip, port):
            open_ports.append(port)

    return {
        "ip_address": str(ip),
        "status": "Reachable",
        "open_ports": open_ports
    }


def scan_network(ip_addresses):
    """Scan multiple IP addresses."""

    results = []

    with ThreadPoolExecutor(max_workers=50) as executor:
        for result in executor.map(scan_device, ip_addresses):
            if result is not None:
                results.append(result)

    return results
    