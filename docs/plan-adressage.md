# Plan d'adressage

Sources : rapport, tableaux 3.1 et 3.2. Chaque passerelle a été recoupée avec [`configs/huawei/FW1_USG6000V.cfg`](../configs/huawei/FW1_USG6000V.cfg) (sous-interfaces `Eth-Trunk1.x`) et chaque pool avec SW-CORE et AC1.

## Démarche VLSM

L'entreprise utilise 172.16.0.0/16 et l'ONG 172.17.0.0/16. Un seul préfixe par organisation garde les règles de séparation simples. Pour chaque besoin, on retient le plus petit préfixe qui suffit, passerelle comprise. La capacité utile d'un /n vaut 2^(32−n) − 2 :

- /27 → 30 hôtes (Direction, 20 postes) ;
- /26 → 62 hôtes (Finance, IT, serveurs : 50 postes chacun) ;
- /25 → 126 hôtes (70 techniciens).

![Plan logique](../diagrams/03-plan-logique-vlan.png)

## Segments

| Segment | Réseau | Masque | Hôtes | Passerelle (FW1) | Zone USG | Interface FW1 | DHCP |
|---|---|---|---|---|---|---|---|
| VLAN 10 Direction | 172.16.0.64/27 | 255.255.255.224 | 30 | 172.16.0.65 | trust | Eth-Trunk1.10 | SW-CORE `dhcp-vlan10` |
| VLAN 20 Finance | 172.16.0.192/26 | 255.255.255.192 | 62 | 172.16.0.193 | trust | Eth-Trunk1.20 | SW-CORE `dhcp-vlan20` |
| VLAN 30 IT | 172.16.1.0/26 | 255.255.255.192 | 62 | 172.16.1.1 | trust | Eth-Trunk1.30 | SW-CORE `dhcp-vlan30` |
| VLAN 50 Wi-Fi Direction | 172.16.0.128/26 | 255.255.255.192 | 62 | 172.16.0.129 | trust | Eth-Trunk1.50 | AC1 `WIFI-DIRECTION` |
| VLAN 60 Wi-Fi IT | 172.16.2.128/25 | 255.255.255.128 | 126 | 172.16.2.129 | trust | Eth-Trunk1.60 | AC1 `WIFI-IT` |
| VLAN 70 ONG dépt 1 | 172.17.0.0/24 | 255.255.255.0 | 254 | 172.17.0.1 | trust | Eth-Trunk1.70 | SW-CORE `ong-dept1` |
| VLAN 71 ONG dépt 2 | 172.17.1.0/27 | 255.255.255.224 | 30 | 172.17.1.1 | trust | Eth-Trunk1.71 | SW-CORE `ong-dept2` |
| VLAN 72 ONG dépt 3 | 172.17.2.0/27 | 255.255.255.224 | 30 | 172.17.2.1 | trust | Eth-Trunk1.72 | SW-CORE `ong-dept3` |
| VLAN 80 Techniciens | 172.16.2.0/25 | 255.255.255.128 | 126 | 172.16.2.1 | trust | Eth-Trunk1.80 | SW-CORE `dhcp-vlan80` |
| VLAN 90 Ouvriers | 172.16.3.192/26 | 255.255.255.192 | 62 | 172.16.3.193 | trust | Eth-Trunk1.90 | SW-CORE `dhcp-vlan90` |
| VLAN 100 Serveurs | 172.16.1.64/26 | 255.255.255.192 | 62 | 172.16.1.65 | dmz | Eth-Trunk1.100 | statique |
| VLAN 160 Invités | 172.16.1.128/25 | 255.255.255.128 | 126 (50 baux) | 172.16.1.129 | trust | Eth-Trunk1.160 | AC1 `WIFI-INVITES` |
| VLAN 888 Gestion AP | 172.16.3.0/25 | 255.255.255.128 | 126 | 172.16.3.1 | trust | Eth-Trunk1.888 | AC1 `AP-MANAGEMENT` |
| VLAN 999 Gestion | 172.16.0.96/27 | 255.255.255.224 | 30 | 172.16.0.97 | trust | Eth-Trunk1.999 | statique |
| DMZ publique | 172.16.3.128/27 | 255.255.255.224 | 30 | 172.16.3.129 | dmz | GE1/0/1 | statique |
| Pool VPN L2TP | 172.18.1.0/24 (plage .10–.50) | 255.255.255.0 | 41 attribuables | 172.18.1.1 (Virtual-Template1) | untrust | Virtual-Template1 | pool `VPN_L2TP` |
| WAN principal | 10.0.0.0/30 | 255.255.255.252 | 2 | — | untrust | GE1/0/0 ↔ ISP | — |
| WAN ONG | 10.0.0.4/30 | 255.255.255.252 | 2 | — | untrust | GE1/0/4 ↔ ISP-ONG | — |
| Réseau de l'internaute | 192.168.50.0/24 | 255.255.255.0 | 254 | 192.168.50.1 (ISP) | — | — | — |
| Hébergement FAI | 198.51.100.0/24 | 255.255.255.0 | 254 | 198.51.100.1 (ISP) | — | — | — |
| Cloud ONG | 203.0.113.0/24 | 255.255.255.0 | 254 | 203.0.113.1 (ISP-ONG) | — | — | — |

Notes :

- Les trois départements de l'ONG disposent de 314 adresses pour 60 personnes.
- Le pool des invités ne laisse que 50 baux sur les 126 adresses du VLAN 160 : la plage 172.16.1.181–.254 est exclue, comme l'adresse de l'AC (.130). Le bail dure 2 heures.
- SW-CORE possède aussi une adresse dans chaque VLAN où il sert le DHCP (.94, .254, .62, .126, .254, .254, .30, .30). Ces adresses ne servent **pas** de passerelle aux postes : chaque pool annonce le pare-feu par `gateway-list`.
- Le VLAN 100 (serveurs privés) et la DMZ publique sont deux segments distincts placés dans la même zone `dmz`.
- Le réseau 203.0.113.0/24 n'apparaît pas dans le tableau 3.1 du rapport ; il est relevé dans `ISP-ONG_AR2220.cfg` (GE0/0/1 203.0.113.1/24).

## Affectation des adresses

| Équipement / interface | Adresse | Mode |
|---|---|---|
| FW1 GE0/0/0 (gestion) | 192.168.0.1/24 | statique |
| FW1 GE1/0/0 ↔ ISP GE0/0/0 | 10.0.0.1 ↔ 10.0.0.2 /30 | statique |
| FW1 GE1/0/4 ↔ ISP-ONG GE0/0/0 | 10.0.0.5 ↔ 10.0.0.6 /30 | statique |
| FW1 GE1/0/1 (DMZ publique) | 172.16.3.129/27 | statique |
| FW1 Virtual-Template1 (VPN) | 172.18.1.1/24 | statique |
| ISP GE0/0/1 / GE0/0/2 | 192.168.50.1/24 / 198.51.100.1/24 | statique |
| SW-CORE VLANIF 999 | 172.16.0.98/27 | statique |
| AC1 VLANIF 999 / 50 / 60 / 160 / 888 | 172.16.0.100 / 172.16.0.130 / 172.16.2.130 / 172.16.1.130 / 172.16.3.2 | statique |
| AP1 / AP2 / AP3 / AP4 | 172.16.3.18 / .83 / .75 / .71 | DHCP (AC) |
| SERVEUR-INTRANET | 172.16.1.70/26 | statique |
| SERVEUR-DMZ | 172.16.3.130/27 | statique |
| SERVER-DNS-FAI | 198.51.100.10/24 | statique |
| SERVER-CLOUD-ONG | 203.0.113.10 | statique |
| CLIENT IT (PC Windows) | 172.16.1.10/26 | statique |
| Internaute / client VPN (PC Windows) | 192.168.50.10/24 | statique |
| CLIENT-ONG | 172.17.0.200/24 | statique |
| PC1 / PC2 / PC3 | 172.16.0.93 / 172.16.0.253 / 172.16.1.61 | DHCP |
| PC4 / PC8 / PC9 | 172.17.0.253 / 172.17.1.29 / 172.17.2.29 | DHCP |
| PC-TECH / PC-OUVRIER | 172.16.2.125 / 172.16.3.253 | DHCP |
| STA invités / Direction / IT / ONG | 172.16.1.178 / 172.16.0.131 / 172.16.2.221 / 172.17.0.252 | DHCP |
| Client VPN `employe_vpn` | 172.18.1.26 | pool VPN |

Les adresses dynamiques sont celles relevées pendant les tests. Ce ne sont pas des réservations.
