import ipaddress
from itertools import combinations

# liste de tous mes réseaux
mes_reseaux = [
    ipaddress.ip_network("172.16.0.0/22"),
    ipaddress.ip_network("172.16.4.0/22"),
    ipaddress.ip_network("172.16.8.0/24"),
    ipaddress.ip_network("172.16.9.0/25"),
    ipaddress.ip_network("172.16.9.128/28"),   # admin lan3
    ipaddress.ip_network("172.16.64.0/23"),
    ipaddress.ip_network("172.16.66.0/23"),
    ipaddress.ip_network("172.16.68.0/26"),
    ipaddress.ip_network("172.16.68.64/27"),
    ipaddress.ip_network("172.16.68.96/28"),   # admin lan2
    ipaddress.ip_network("172.16.96.0/22"),
    ipaddress.ip_network("172.16.100.0/23"),
    ipaddress.ip_network("172.16.102.0/26"),
    ipaddress.ip_network("172.16.102.64/26"),
    ipaddress.ip_network("172.16.102.128/27"),  # admin lan4
    ipaddress.ip_network("172.16.104.0/25"),
    ipaddress.ip_network("172.16.104.128/25"),
    ipaddress.ip_network("172.16.105.0/26"),
    ipaddress.ip_network("172.16.105.64/27"),
    ipaddress.ip_network("172.16.105.96/29"),   # admin lan1
]

# on teste toutes les combinaisons de réseaux 2 par 2
for r1, r2 in combinations(mes_reseaux, 2):
    if r1.overlaps(r2):
        print(f"Conflit : {r1} et {r2} se chevauchent !")
    else:
        print(f"Tout est bon : {r1} et {r2} sont séparés.")
