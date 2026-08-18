import ipaddress
import subprocess


def ping_host(ip):

    result = subprocess.run(
        ["ping", "-c", "1", "-W", "1", str(ip)],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )

    return result.returncode == 0



def scan_network(network_input):

    network = ipaddress.ip_network(network_input, strict=False)

    active_hosts = []

    print("\nScan en cours...\n")

    for host in network.hosts():

        if ping_host(host):

            active_hosts.append(str(host))

            print(f"✓ {host} actif")

    return active_hosts
