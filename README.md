# NetWatch

**Network analysis and security toolkit written in Python.**

NetWatch est un projet personnel développé en Python autour de l'analyse réseau et des bases de la cybersécurité.

Tout d'abord, l'objectif était de créer progressivement un outil capable d'analyser une configuration réseau, de travailler avec les adresses IPv4 et les sous-réseaux, d'identifier des machines accessibles sur un réseau et d'effectuer des scans de ports TCP.

Le projet me sert également à mettre en pratique plusieurs notions étudiées dans le domaine des réseaux : adressage IPv4, CIDR, sous-réseaux, sockets TCP, découverte réseau et tests automatisés.

> *Nom inspiré de NetWatch dans l'univers de Cyberpunk 2077.*

---

## Fonctionnalités

### Analyse IPv4

NetWatch permet d'analyser une adresse IPv4 avec son préfixe CIDR et d'obtenir différentes informations sur le réseau.

Exemple :

```text
192.168.1.50/24
```

L'outil peut  déterminer :

* l'adresse IP
* le masque de sous-réseau
* l'adresse réseau
* l'adresse de broadcast
* le nombre d'adresses disponibles
* la plage d'adresses utilisables

---

### Calcul de sous-réseaux

Le projet permet également de diviser un réseau en plusieurs sous-réseaux.

Par exemple, un réseau :

```text
192.168.1.0/24
```

peut être divisé en 4 sous-réseaux :

```text
192.168.1.0/26
192.168.1.64/26
192.168.1.128/26
192.168.1.192/26
```

Cette fonctionnalité permet de travailler concrètement les notions de CIDR et de subnetting.

---

### Découverte de machines

Une fonctionnalité de découverte réseau permet de rechercher les machines accessibles sur un réseau donné.

Le but est de comprendre comment fonctionne la découverte d'hôtes sur un réseau local et de mettre en pratique les communications réseau en Python.

---

### Scan de ports TCP

NetWatch dispose également d'un scanner TCP permettant de tester différents ports sur une adresse IP cible.

Exemple :

```text
Target: 192.168.1.10

PORT       STATUS
22         OPEN
80         OPEN
443        CLOSED
8080       OPEN
```

Le scanner utilise les connexions TCP pour déterminer si un service accepte ou non une connexion sur un port donné.

Cette fonctionnalité est notamment utilisée pour comprendre le fonctionnement des ports, des services réseau et des sockets TCP.

---

## Aperçu

Exemple de lancement :

```text
=================================
          NETWATCH
 Network Analysis Toolkit
=================================

1. Analyze IP
2. Calculate subnets
3. Discover machines
4. Scan TCP ports
5. Scan local machine
6. Quit

Select an option:
```

Le projet est développé progressivement et certaines fonctionnalités sont encore en cours d'amélioration.

---

## Installation

### Prérequis

* Python 3.10 ou supérieur
* Git
* macOS, Linux ou Windows

Vérifier l'installation de Python :

```bash
python3 --version
```

Cloner le projet :

```bash
git clone https://github.com/YOUR_USERNAME/netwatch.git
```

Entrer dans le dossier :

```bash
cd netwatch
```

Installer les dépendances :

```bash
pip install -r requirements.txt
```

---

## Utilisation

Lancer NetWatch depuis la racine du projet :

```bash
python3 src/main.py
```

Le programme affiche ensuite le menu principal.

Chaque fonctionnalité peut être utilisée indépendamment depuis le menu.

---

## Exemple : analyse d'une adresse IP

Entrée :

```text
192.168.1.50/24
```

Résultat attendu :

```text
IP address      : 192.168.1.50
Network         : 192.168.1.0
Broadcast       : 192.168.1.255
Netmask         : 255.255.255.0
Prefix          : /24
Usable hosts    : 254
```

---

## Exemple : création de sous-réseaux

Entrée :

```text
Network: 192.168.1.0/24
Number of subnets: 4
```

Résultat :

```text
Subnet 1: 192.168.1.0/26
Subnet 2: 192.168.1.64/26
Subnet 3: 192.168.1.128/26
Subnet 4: 192.168.1.192/26
```

---

## Exemple : scan TCP

Exemple de résultat :

```text
Scanning 192.168.1.10...

PORT       STATUS
22         OPEN
80         OPEN
443        CLOSED
8080       OPEN
```

Les ports détectés comme ouverts indiquent qu'un service accepte une connexion TCP sur ces ports.

---

## Architecture du projet

```text
netwatch/
│
├── README.md
├── LICENSE
├── .gitignore
├── requirements.txt
│
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── ip_analyzer.py
│   └── subnet_calculator.py
│
└── tests/
    └── test_ip_analyzer.py
```

### `src/main.py`

Point d'entrée principal du programme.

Il gère notamment le menu et l'interaction avec l'utilisateur.

### `src/ip_analyzer.py`

Contient les fonctions utilisées pour analyser les adresses IPv4 et obtenir les informations liées au réseau.

### `src/subnet_calculator.py`

Gère le calcul et la génération des différents sous-réseaux.

### `tests/`

Contient les tests automatisés du projet.

---

## Technologies utilisées

* **Python**
* `ipaddress`
* `socket`
* Git / GitHub
* unittest / tests Python

Le projet utilise principalement les bibliothèques standard de Python afin de comprendre et implémenter les mécanismes réseau directement, plutôt que de dépendre uniquement d'outils externes.

---

## Tests

Les tests peuvent être exécutés avec :

```bash
python3 -m unittest discover
```

Ils permettent notamment de vérifier le comportement des fonctions d'analyse IP.

L'objectif est d'ajouter progressivement davantage de tests au fur et à mesure que de nouvelles fonctionnalités sont développées.

---

## Roadmap

Les prochaines évolutions envisagées sont :

* [x] Analyse IPv4
* [x] Calcul de sous-réseaux
* [x] Scanner TCP basique
* [x] Tests unitaires
* [ ] Amélioration de la découverte des machines
* [ ] Détection plus précise des services
* [ ] Scan configurable des ports
* [ ] Amélioration des performances du scanner
* [ ] Export des résultats
* [ ] Interface plus ergonomique
* [ ] Ajout de davantage de tests
* [ ] Documentation technique plus détaillée

---

## Pourquoi NetWatch ?

Le projet a été créé pour aller plus loin que des exercices théoriques de réseau.

L'idée était de partir de notions relativement simples comme les adresses IPv4 et les sous-réseaux, puis de construire progressivement un véritable outil capable d'interagir avec un réseau.

Le projet continuera d'évoluer avec l'acquisition de nouvelles compétences utiles à son développement.

---

## Auteur

**Nolann Miqueu**

