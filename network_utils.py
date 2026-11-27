
import ipaddress


def get_network(network_range):
    try:
        network = ipaddress.ip_network(
            network_range,
            strict=False
        )

        if not network.is_private:
            raise ValueError("Only private networks are allowed.")

        if network.num_addresses > 256:
            raise ValueError("Please use a network with at most 256 addresses.")

        return network

    except ValueError as error:
        print("Invalid network:", error)
        return None


def get_ip_addresses(network):
    return list(network.hosts())
