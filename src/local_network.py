import socket


def get_local_ip():

    try:

        with socket.socket(
            socket.AF_INET,
            socket.SOCK_DGRAM
        ) as connection:

            connection.connect(
                ("8.8.8.8", 80)
            )

            local_ip = (
                connection.getsockname()[0]
            )

            return local_ip

    except OSError:

        return "127.0.0.1"
