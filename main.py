
import csv
from pathlib import Path

from network_utils import get_network, get_ip_addresses
from scanner import scan_network


REPORT_DIR = Path(__file__).resolve().parent / "reports"
REPORT_FILE = REPORT_DIR / "scan_results.csv"


def save_results(results):
    REPORT_DIR.mkdir(exist_ok=True)

    with open(REPORT_FILE, "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["ip_address", "status", "open_ports"]
        )

        writer.writeheader()

        for result in results:
            result = result.copy()
            result["open_ports"] = ", ".join(
                map(str, result["open_ports"])
            )
            writer.writerow(result)

    print(f"\nReport saved: {REPORT_FILE}")


def main():
    print("=" * 45)
    print("       PYTHON NETWORK SCANNER")
    print("=" * 45)

    network_range = input(
        "\nEnter your authorized private network (example 192.168.1.0/24): "
    ).strip()

    network = get_network(network_range)

    if network is None:
        return

    print(f"\nScanning network: {network}")
    print("Please wait...\n")

    ip_addresses = get_ip_addresses(network)

    results = scan_network(ip_addresses)

    print("\n========== SCAN RESULTS ==========")

    for device in results:
        print(f"\nIP Address: {device['ip_address']}")
        print(f"Status: {device['status']}")
        print(f"Open Ports: {device['open_ports']}")

    print("\n========== SUMMARY ==========")
    print(f"Devices discovered: {len(results)}")

    save_results(results)


if __name__ == "__main__":
    main()
