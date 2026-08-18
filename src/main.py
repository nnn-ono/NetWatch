import socket

from ip_analyzer import analyze_ip
from subnet_calculator import (
    calculate_subnets,
    subnet_details
)
from network_scanner import scan_network
from port_scanner import (
    scan_ports,
    get_scan_ports
)
from local_network import get_local_ip


def display_results(result):

    print("\n==============================")
    print("        NETWATCH v1.6")
    print("==============================\n")

    print(
        f"Adresse IP       : "
        f"{result['ip_address']}"
    )

    if result["is_private"]:

        ip_type = "Privée"

    elif result["is_loopback"]:

        ip_type = "Loopback"

    elif result["is_multicast"]:

        ip_type = "Multicast"

    else:

        ip_type = "Publique"

    print(
        f"Type             : "
        f"{ip_type}"
    )

    print(
        f"Masque           : "
        f"{result['netmask']}"
    )

    print(
        f"CIDR             : "
        f"/{result['prefix_length']}"
    )

    print("\n--- Réseau ---")

    print(
        f"Adresse réseau   : "
        f"{result['network']}"
    )

    print(
        f"Broadcast        : "
        f"{result['broadcast']}"
    )

    print("\n--- Capacité ---")

    print(
        f"Adresses totales : "
        f"{result['total_addresses']}"
    )

    print(
        f"Hôtes utilisables: "
        f"{result['usable_hosts']}"
    )

    print("\n==============================\n")


def analyze_mode():

    user_ip = input(
        "\nEntrez une adresse IPv4 "
        "avec CIDR : "
    )

    try:

        result = analyze_ip(
            user_ip
        )

        display_results(
            result
        )

    except ValueError:

        print(
            "\n❌ Adresse IP invalide."
        )


def subnet_mode():

    network = input(
        "\nEntrez un réseau "
        "(ex: 192.168.1.0/24) : "
    )

    try:

        number = int(
            input(
                "Nombre de sous-réseaux : "
            )
        )

        subnets = calculate_subnets(
            network,
            number
        )

        print(
            "\n=============================="
        )

        print(
            "     SOUS-RÉSEAUX CRÉÉS"
        )

        print(
            "=============================="
        )

        for index, subnet in enumerate(
            subnets,
            start=1
        ):

            details = subnet_details(
                subnet
            )

            print(
                "\n------------------------------"
            )

            print(
                f"Sous-réseau {index}"
            )

            print(
                "------------------------------"
            )

            print(
                f"Réseau              : "
                f"{details['network']}/"
                f"{details['prefix']}"
            )

            print(
                f"Première IP         : "
                f"{details['first_host']}"
            )

            print(
                f"Dernière IP         : "
                f"{details['last_host']}"
            )

            print(
                f"Broadcast           : "
                f"{details['broadcast']}"
            )

            print(
                f"Adresses totales    : "
                f"{details['total_addresses']}"
            )

            print(
                f"Hôtes utilisables   : "
                f"{details['usable_hosts']}"
            )

        print(
            "\n==============================\n"
        )

    except ValueError:

        print(
            "\n❌ Valeur invalide."
        )


def scan_mode():

    network = input(
        "\nRéseau à scanner "
        "(ex: 192.168.1.0/24) : "
    )

    try:

        hosts = scan_network(
            network
        )

        print(
            "\n=============================="
        )

        print(
            "     RÉSULTAT DU SCAN"
        )

        print(
            "==============================\n"
        )

        if hosts:

            print(
                f"{len(hosts)} machine(s) "
                "détectée(s) :\n"
            )

            for host in hosts:

                print(
                    f"✓ {host}"
                )

        else:

            print(
                "Aucune machine détectée."
            )

        print(
            "\n==============================\n"
        )

    except ValueError:

        print(
            "\n❌ Réseau invalide."
        )


def port_scan_mode():

    target = input(
        "\nAdresse IP cible "
        "(ex: 127.0.0.1) : "
    )

    try:

        socket.inet_aton(
            target
        )

    except OSError:

        print(
            "\n❌ Adresse IPv4 invalide."
        )

        return

    print("""
==============================
      TYPE DE SCAN TCP
==============================

1. Scan rapide
   Ports principaux

2. Scan courant
   Ports les plus utilisés

3. Scan complet
   Ports 1 à 65535

4. Plage personnalisée

==============================
""")

    scan_choice = input(
        "Choix : "
    )

    try:

        if scan_choice == "1":

            ports = get_scan_ports(
                "quick"
            )

            scan_name = (
                "SCAN RAPIDE"
            )

        elif scan_choice == "2":

            ports = get_scan_ports(
                "common"
            )

            scan_name = (
                "SCAN COURANT"
            )

        elif scan_choice == "3":

            print(
                "\n⚠️ Scan complet : "
                "65535 ports."
            )

            confirm = input(
                "Continuer ? (oui/non) : "
            ).lower()

            if confirm != "oui":

                print(
                    "\nScan annulé."
                )

                return

            ports = get_scan_ports(
                "full"
            )

            scan_name = (
                "SCAN COMPLET"
            )

        elif scan_choice == "4":

            start_port = int(
                input(
                    "Port de début : "
                )
            )

            end_port = int(
                input(
                    "Port de fin : "
                )
            )

            ports = get_scan_ports(
                "custom",
                start_port,
                end_port
            )

            scan_name = (
                "SCAN PERSONNALISÉ"
            )

        else:

            print(
                "\n❌ Choix invalide."
            )

            return

        print(
            f"\n{scan_name} "
            f"sur {target}"
        )

        print(
            f"Ports testés : "
            f"{len(ports)}\n"
        )

        open_ports, duration = (
            scan_ports(
                target,
                ports
            )
        )

        print(
            "\n\n=============================="
        )

        print(
            "      RÉSULTAT DU SCAN"
        )

        print(
            "==============================\n"
        )

        if open_ports:

            print(
                "PORT     ÉTAT      SERVICE"
            )

            print(
                "------------------------------"
            )

            for item in open_ports:

                print(
                    f"{item['port']:<8}"
                    f"OPEN      "
                    f"{item['service']}"
                )

        else:

            print(
                "Aucun port ouvert "
                "détecté."
            )

        print(
            f"\nPorts ouverts : "
            f"{len(open_ports)}"
        )

        print(
            f"Durée : "
            f"{duration:.2f} seconde(s)"
        )

        print(
            "\n==============================\n"
        )

    except ValueError as error:

        print(
            f"\n❌ Erreur : {error}"
        )


def local_scan_mode():

    local_ip = get_local_ip()

    print(
        "\n=============================="
    )

    print(
        "      MACHINE LOCALE"
    )

    print(
        "==============================\n"
    )

    print(
        f"Adresse IP détectée : "
        f"{local_ip}"
    )

    print(
        "\nChoisissez le type de scan :"
    )

    print(
        "1. Scan rapide"
    )

    print(
        "2. Scan courant"
    )

    print(
        "3. Scan complet"
    )

    choice = input(
        "\nChoix : "
    )

    try:

        if choice == "1":

            ports = get_scan_ports(
                "quick"
            )

        elif choice == "2":

            ports = get_scan_ports(
                "common"
            )

        elif choice == "3":

            confirm = input(
                "\nScanner les 65535 ports ? "
                "(oui/non) : "
            ).lower()

            if confirm != "oui":

                print(
                    "\nScan annulé."
                )

                return

            ports = get_scan_ports(
                "full"
            )

        else:

            print(
                "\n❌ Choix invalide."
            )

            return

        print(
            f"\nScan de {local_ip}..."
        )

        print(
            f"Ports testés : "
            f"{len(ports)}\n"
        )

        open_ports, duration = (
            scan_ports(
                local_ip,
                ports
            )
        )

        print(
            "\n\n=============================="
        )

        print(
            "      RÉSULTAT LOCAL"
        )

        print(
            "==============================\n"
        )

        if open_ports:

            print(
                "PORT     ÉTAT      SERVICE"
            )

            print(
                "------------------------------"
            )

            for item in open_ports:

                print(
                    f"{item['port']:<8}"
                    f"OPEN      "
                    f"{item['service']}"
                )

        else:

            print(
                "Aucun port ouvert détecté."
            )

        print(
            f"\nPorts ouverts : "
            f"{len(open_ports)}"
        )

        print(
            f"Durée : "
            f"{duration:.2f} seconde(s)"
        )

        print(
            "\n==============================\n"
        )

    except ValueError as error:

        print(
            f"\n❌ Erreur : {error}"
        )


def main():

    while True:

        print("""
==============================
        NETSWATCH v1.6
==============================

1. Analyser une adresse IP
2. Découper un réseau
3. Découvrir les machines du réseau
4. Scanner les ports TCP d'une cible
5. Scanner ma machine locale
6. Quitter

==============================
""")

        choice = input(
            "Choix : "
        )

        if choice == "1":

            analyze_mode()

        elif choice == "2":

            subnet_mode()

        elif choice == "3":

            scan_mode()

        elif choice == "4":

            port_scan_mode()

        elif choice == "5":

            local_scan_mode()

        elif choice == "6":

            print(
                "\nFermeture de NetWatch..."
            )

            break

        else:

            print(
                "\n❌ Choix invalide."
            )


if __name__ == "__main__":

    main()

