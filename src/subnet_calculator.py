import ipaddress


def calculate_subnets(network_input, number_of_subnets):

    network = ipaddress.ip_network(network_input, strict=False)

    new_prefix = network.prefixlen

    while (2 ** (new_prefix - network.prefixlen)) < number_of_subnets:
        new_prefix += 1

    subnets = list(network.subnets(new_prefix=new_prefix))

    return subnets[:number_of_subnets]


def subnet_details(subnet):

    hosts = list(subnet.hosts())

    if hosts:
        first_host = hosts[0]
        last_host = hosts[-1]
    else:
        first_host = None
        last_host = None

    return {
        "network": str(subnet.network_address),
        "prefix": subnet.prefixlen,
        "first_host": str(first_host),
        "last_host": str(last_host),
        "broadcast": str(subnet.broadcast_address),
        "total_addresses": subnet.num_addresses,
        "usable_hosts": len(hosts)
    }
