# Schémas explicatifs

Ces schémas viennent du rapport final. Ce sont des illustrations de conception construites à partir des configurations et des captures, pas des captures d'écran. La topologie réelle sous eNSP se trouve dans [`../evidence/01-architecture/topologie-ensp.png`](../evidence/01-architecture/topologie-ensp.png), et sa source dans [`../lab/ensp/projet-l3.topo`](../lab/ensp/projet-l3.topo).

| Fichier | Fig. | Contenu |
|---|---|---|
| `01-etapes-construction.png` | 1.1 | Étapes de construction de la maquette (prototype EVE-NG, puis eNSP) |
| `02-architecture-generale.png` | 2.1 | Architecture de référence : sites, équipements, zones, deux FAI |
| `03-plan-logique-vlan.png` | 3.1 | VLAN ↔ sous-réseau ↔ passerelle ↔ fonction |
| `04-chemin-dhcp.png` | 4.1 | DHCP filaire (SW-CORE) et Wi-Fi (AC) |
| `05-wifi-centralise.png` | 4.6 | AC, CAPWAP, groupes d'AP, SSID et VLAN |
| `06-nat-publication-pbr-ong.png` | 6.1 | Publication HTTP (NAT Server), sortie Easy-IP et PBR de l'ONG |
| `07-resolution-dns-fai.png` | 6.4 | Résolution du nom public par le DNS du FAI, avec le comportement observé |
| `08-matrice-securite.png` | 7.3 | Flux autorisés et refusés : testés ou déduits de la configuration |
| `09-samba-acces-groupes.png` | 8.1 | Organisation Samba et contrôle d'accès par groupe |
| `10-vpn-l2tp-ipsec-couches.png` | 8.4 | VPN nomade : chemin et rôle de chaque couche (IP, ESP, L2TP, PPP, IP interne) |
| `11-vpn-etapes-mise-au-point.png` | 8.6 | Étapes de la mise au point du VPN (SSL-VPN, erreur 809, règle UDP 1701) |

## Sources modifiables

Les sources modifiables de ces schémas n'ont pas été retrouvées dans les fichiers du projet. Seuls les PNG exportés dans le rapport existent ; aucune source n'est donc reconstituée ici. Un ancien fichier draw.io de plan d'adressage existe, mais il correspond à un plan antérieur (VLAN 170, ONG en 192.168.1.0/24, DMZ en 10.10.10.0/24) qui ne reflète pas la maquette finale. Il n'est pas publié.
