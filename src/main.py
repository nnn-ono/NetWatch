from ip_analyzer import analyze_ip
from subnet_calculator import calculate_subnets, subnet_details


def display_results(result):

    print("\n==============================")
    print("        NETSCOPE v1.2")
    print("==============================\n")

    print(f"Adresse IP       : {result['ip_address']}")

    if result["is_private"]:
        ip_type = "Privée"
    elif result["is_loopback"]:
        ip_type = "Loopback"
    elif result["is_multicast"]:
        ip_type = "Multicast"
    else:
        ip_type = "Publique"

    print(f"Type             : {ip_type}")
    print(f"Masque           : {result['netmask']}")
    print(f"CIDR             : /{result['prefix_length']}")

    print("\n--- Réseau ---")
    print(f"Adresse réseau   : {result['network']}")
    print(f"Broadcast        : {result['broadcast']}")

    print("\n--- Capacité ---")
    print(f"Adresses totales : {result['total_addresses']}")
    print(f"Hôtes utilisables: {result['usable_hosts']}")

    print("\n==============================\n")


def analyze_mode():

    user_ip = input("\nEntrez une adresse IPv4 avec CIDR : ")

    try:
        result = analyze_ip(user_ip)
        display_results(result)

    except ValueError:
        print("\n❌ Adresse IP invalide.")
        print("Exemple : 192.168.1.10/24")


def subnet_mode():

    network = input("\nEntrez un réseau (ex: 192.168.1.0/24) : ")

    try:
        number = int(input("Nombre de sous-réseaux souhaités : "))

        subnets = calculate_subnets(network, number)

        print("\n==============================")
        print("     SOUS-RÉSEAUX CRÉÉS")
        print("==============================")

        for index, subnet in enumerate(subnets, start=1):

            details = subnet_details(subnet)

            print("\n------------------------------")
            print(f"Sous-réseau {index}")
            print("------------------------------")

            print(f"Réseau              : {details['network']}/{details['prefix']}")
            print(f"Première IP         : {details['first_host']}")
            print(f"Dernière IP         : {details['last_host']}")
            print(f"Broadcast           : {details['broadcast']}")
            print(f"Adresses totales    : {details['total_addresses']}")
            print(f"Hôtes utilisables   : {details['usable_hosts']}")

        print("\n==============================\n")

    except ValueError:
        print("\n❌ Valeur invalide.")


def main():

    while True:

        print("""
==============================
        NETSCOPE v1.2
==============================

1. Analyser une adresse IP
2. Découper un réseau en sous-réseaux
3. Quitter

==============================
""")

        choice = input("Choix : ")

        if choice == "1":
            analyze_mode()

        elif choice == "2":
            subnet_mode()

        elif choice == "3":
            print("Fermeture de NetScope...")
            break

        else:
            print("Choix invalide.")


if __name__ == "__main__":
    main()
