import ipaddress


def analyze_ip(ip_input):
    """
    Analyse une adresse IPv4 avec son préfixe CIDR.
    """

    network = ipaddress.ip_network(ip_input, strict=False)
    ip = ipaddress.ip_interface(ip_input).ip

    return {
        "ip_address": str(ip),
        "network": str(network.network_address),
        "broadcast": str(network.broadcast_address),
        "netmask": str(network.netmask),
        "prefix_length": network.prefixlen,
        "total_addresses": network.num_addresses,
        "usable_hosts": max(network.num_addresses - 2, 0),
        "is_private": ip.is_private,
        "is_loopback": ip.is_loopback,
        "is_multicast": ip.is_multicast,
    }
