# Matrice des flux et politique de sécurité

Sources : rapport, tableau 7.1 et figures 7.2 à 7.4, recoupés avec le bloc `security-policy` de [`configs/huawei/FW1_USG6000V.cfg`](../configs/huawei/FW1_USG6000V.cfg) (sauvegarde du 14/12/2026).

## Zones du pare-feu USG6000V

| Zone | Priorité | Interfaces |
|---|---|---|
| local | 100 | le pare-feu lui-même |
| trust | 85 | Eth-Trunk1.10, .20, .30, .50, .60, .70, .71, .72, .80, .90, .160, .888, .999, GE0/0/0 |
| dmz | 50 | Eth-Trunk1.100 (serveurs privés), GE1/0/1 (DMZ publique) |
| untrust | 5 | GE1/0/0 (WAN principal), GE1/0/4 (WAN ONG), Virtual-Template1 (VPN) |

Les zones LAN, DMZ et WAN demandées par le sujet correspondent à trust, dmz et untrust.

**Point important :** sur l'USG, le trafic entre deux interfaces d'une même zone n'est pas soumis à la règle par défaut. L'isolement des invités et de l'ONG à l'intérieur de la zone trust passe donc par des règles **trust → trust explicites** (règles 2, 5 et 8).

## Règles (ordre d'évaluation : la première qui correspond s'applique)

| # | Règle | Zones | Source → destination (service) | Action |
|---|---|---|---|---|
| 1 | TEST-PC1-GATEWAY | trust → local | 172.16.0.64/27 → 172.16.0.65 (icmp) | permit |
| 2 | BLOCK-INVITES-LAN | trust → trust | 172.16.1.128/25 → tout | deny |
| 3 | BLOCK-INVITES-DMZ | trust → dmz | 172.16.1.128/25 → tout | deny |
| 4 | BLOCK-OUVRIERS-INTRANET | trust → toute zone | 172.16.3.192/26 → 172.16.1.64/26 (VLAN serveurs, dont 172.16.1.70) | deny |
| 5 | BLOCK-ONG-LAN | trust → trust | 172.17.0.0/24, 172.17.1.0/27, 172.17.2.0/27 → 172.16.0.0/16 | deny |
| 6 | ONG-TO-WEB-PUBLIC | trust → dmz | ONG → 172.16.3.130 (http, https, icmp) | permit |
| 7 | BLOCK-ONG-DMZ | trust → dmz | ONG → 172.16.0.0/16 | deny |
| 8 | BLOCK-LAN-ONG | trust → trust | 172.16.0.0/16 → réseaux ONG | deny |
| 9 | ACCES-INTRANET | trust → dmz | Direction, Finance, IT, Wi-Fi Direction, Wi-Fi IT, techniciens → 172.16.1.70 (http, https, icmp) | permit |
| 10 | LAN-TO-INTERNET | trust → untrust | tout → tout (avec NAT Easy-IP) | permit |
| 11 | TEST-PC-WEB-FW1 | untrust → local | 192.168.50.10 → 10.0.0.1 (icmp, https) | permit |
| 12 | INTERNET-TO-WEB | untrust → dmz | tout → 172.16.3.130 (http) | permit |
| 13 | IT-TO-SSH | trust → dmz | 172.16.1.0/26 → 172.16.1.70, 172.16.3.130 (ssh) | permit |
| 14 | FW-TO-ISP-ONG | local → untrust | 10.0.0.5 → 10.0.0.6 (icmp) | permit |
| 15 | INTERNET-TO-SSLVPN | untrust → local | 192.168.50.10 → 10.0.0.1 (TCP 4433) | permit |
| 16 | SSLVPN-TO-INTRANET | toute zone → dmz | 172.18.0.0/24 → 172.16.1.70 (TCP 445, http, https) | permit |
| 17 | INTERNET-TO-IPSEC | untrust → local | 192.168.50.10 → 10.0.0.1 (UDP 500, UDP 4500, ESP) | permit |
| 18 | L2TP-TO-INTRANET | untrust → dmz | 172.18.1.0/24 → 172.16.1.70 (TCP 445, http, https) | permit |
| 19 | TEST-L2TP-1701 | untrust → local | 192.168.50.10 → 10.0.0.1 (UDP 1701) | permit |
| 20 | default | toutes | tout → tout | **deny** |

Les règles 1, 11, 14, 15 et 16 servent aux tests ou viennent de l'ancien essai SSL-VPN. Le rapport recommande de les retirer, en particulier la règle 11, qui expose l'administration HTTPS du pare-feu au réseau externe.

## Matrice : configuré ou testé

Transcription de la figure 7.3 du rapport ([diagrams/08-matrice-securite.png](../diagrams/08-matrice-securite.png)).

- **testé** : une capture montre le résultat d'un essai (ping, HTTP, TCP ou SMB) ;
- **config.** : résultat déduit de l'ordre des 20 règles, sans test.

Un test ICMP ne valide pas tous les ports applicatifs.

| Source ↓ / Destination → | Intranet 172.16.1.70 | Web public 172.16.3.130 | SSH serveurs | Internet | LAN entreprise | ONG |
|---|---|---|---|---|---|---|
| Direction 10 / Wi-Fi 50 | autorisé · config. | refusé · config. | refusé · config. | autorisé · config. | autorisé · config. | refusé · config. |
| Finance 20 | autorisé · config. | refusé · config. | refusé · config. | autorisé · config. | autorisé · config. | refusé · config. |
| IT 30 / Wi-Fi IT 60 | **autorisé · testé** | refusé · config. | **autorisé · testé** | autorisé · config. | autorisé · config. | refusé · config. |
| Techniciens 80 | **autorisé · testé** | refusé · config. | refusé · config. | **autorisé · testé** | autorisé · config. | refusé · config. |
| Ouvriers 90 | **refusé · testé** | refusé · config. | refusé · config. | **autorisé · testé** | autorisé · config. | refusé · config. |
| Invités 160 | **refusé · testé** | refusé · config. | refusé · config. | **autorisé · testé** | **refusé · testé** | refusé · config. |
| ONG 70/71/72 | **refusé · testé** | autorisé · config. | refusé · config. | **autorisé · testé** | **refusé · testé** | — |
| Internet (untrust) | refusé · config. | **autorisé · testé** | refusé · config. | — | refusé · config. | refusé · config. |
| VPN 172.18.1.0/24 | **autorisé · testé** | refusé · config. | refusé · config. | — | refusé · config. | refusé · config. |

Preuves associées : [evidence/07-firewall/tests-acces-intranet.png](../evidence/07-firewall/tests-acces-intranet.png) (technicien autorisé ; ouvrier, invité et ONG refusés), [evidence/06-ong](../evidence/06-ong), [evidence/04-web-ssh](../evidence/04-web-ssh), [evidence/09-vpn-l2tp-ipsec](../evidence/09-vpn-l2tp-ipsec).

## Écart avec le sujet

Le sujet demande une DMZ publique « accessible sans restrictions depuis les autres zones ». Dans la configuration sauvegardée, seuls l'externe (règle 12) et l'ONG (règle 6) y accèdent : le LAN interne tombe sur la règle par défaut. Le rapport recommande une règle trust → 172.16.3.130 (http, https) placée avant `default`.
