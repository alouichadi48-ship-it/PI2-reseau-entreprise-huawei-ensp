# Preuves classées par fonctionnalité

Chaque capture a été relue avant publication : aucune clé pré-partagée, aucune phrase WPA2 et aucun mot de passe n'y apparaît, et l'empreinte de la clé SSH est masquée. La plupart sont les figures du rapport final ; la capture `display ap all` du 14/12/2026 s'y ajoute. Les captures du VPN sont les originaux horodatés du 12/12/2026, identiques aux figures 8.9 à 8.11 du rapport.

## 01 — Architecture

| Fichier | Fig. | Démontre |
|---|---|---|
| `topologie-ensp.png` | 2.2 | Topologie réelle en fonctionnement sous eNSP : siège, production, ONG, deux FAI, serveurs (les étiquettes de ports autour de FW1 sont des annotations du dessin ; la CLI fait foi : WAN ONG = GE1/0/4) |
| `eth-trunk1-lacp.png` | 2.3 | Eth-Trunk1 LACP statique, GE1/0/2 et GE1/0/3 *Selected*, partenaire SW-CORE |
| `fw1-interfaces-passerelles.png` | 3.2 | Une sous-interface par VLAN, avec la passerelle attendue, en *up/up* |

## 02 — DHCP

| Fichier | Fig. | Démontre |
|---|---|---|
| `sw-core-pools-siege.png` | 4.2 | Pools VLAN 10, 20, 30, 80 et 90 sur SW-CORE, passerelle = pare-feu |
| `sw-core-pools-ong-statistiques.png` | 4.3 | Pools ONG ; 648 adresses, 8 utilisées, 0 conflit |
| `baux-pc1-pc8.png` | 4.4 | PC1 (VLAN 10) et PC8 (VLAN 71) ont un bail et joignent leur passerelle |
| `ac-pool-invites-50.png` | 4.5 | Pool invités : 50 adresses disponibles, bail de 2 h |

## 03 — Wi-Fi centralisé

| Fichier | Fig. | Démontre |
|---|---|---|
| `display-ap-all-4-ap-normal.png` | capture 20261214-163252 | `display ap all` sur l'AC6005 : **4 AP à l'état *normal***, groupes SIEGE (AP6050DN, 2 × AP7050DE) et ONG (AP7050DE), adresses DHCP du VLAN 888 |
| `ac-4-ap-normal.png` | 4.7 | Les mêmes 4 AP *normal* dans l'interface Web du contrôleur |
| `ap-groupes-ssid.png` | 4.8 | Groupes d'AP et profils VAP ; 4 SSID diffusés |
| `stations-associees.png` | 4.9 | 4 stations associées, une par SSID, chacune dans son VLAN |
| `ssid-invites-max-50.png` | 4.10 | `Max STA number 50` sur le profil SSID invités |
| `ap1-dhcp-capwap-up.png` | 4.11 | AP1 en `ap-address mode dhcp`, « CAPWAP LINK IS UP » (l'adresse de l'AC avait été saisie avant : la découverte par l'option 43 reste à démontrer) |

## 04 — Web et SSH

| Fichier | Fig. | Démontre |
|---|---|---|
| `portails-intranet-public.png` | 5.1 | Intranet 172.16.1.70 et portail public par le nom `entreprise2026.org`, avec le marqueur de mise à jour SSH |
| `apache-vhost-200.png` | 5.2 | `HTTP/1.1 200 OK` d'Apache 2.4.62 pour l'hôte `www.entreprise2026.org` |
| `ssh-adminweb-mise-a-jour.png` | 5.3 | Session SSH `adminweb` depuis le poste IT et mise à jour de la page |

## 05 — NAT et DNS

| Fichier | Fig. | Démontre |
|---|---|---|
| `nat-easy-ip.png` | 6.2 | Règle `NAT-INTERNET` trust → untrust en `source-nat easy-ip` |
| `nat-server-web-public.png` | 6.3 | NAT Server `WEB-PUBLIC` : 10.0.0.1:80 → 172.16.3.130:80 |
| `nslookup-dns-fai.png` | 6.5 | Le serveur DNS du FAI 198.51.100.10 résout `www.entreprise2026.org` en 10.0.0.1 |

## 06 — ONG

| Fichier | Fig. | Démontre |
|---|---|---|
| `pbr-ong.png` | 6.6 | PBR `ONG-LOCAL` (no-pbr) et `ONG-INTERNET` (next-hop 10.0.0.6) |
| `client-ong-http-200.png` | 6.7 | CLIENT-ONG obtient HTTP 200 du Cloud 203.0.113.10 par la sortie dédiée |

## 07 — Pare-feu

| Fichier | Fig. | Démontre |
|---|---|---|
| `zones-securite.png` | 7.1 | Interfaces affectées aux zones trust, untrust et dmz |
| `regles-securite-web.png` | 7.2 | 19 règles + `default` (deny) dans l'interface Web |
| `tests-acces-intranet.png` | 7.4 | Accès à 172.16.1.70 : technicien autorisé ; ouvrier, invité (STA3) et ONG (PC4) refusés |

## 08 — Samba

| Fichier | Fig. | Démontre |
|---|---|---|
| `testparm-partages.png` | 8.2 | Paramètres globaux (SMB2 minimum, `security = USER`) et 4 partages restreints par groupe |
| `smbclient-tests.png` | 8.3 | `user_direction` : Direction et Commun accessibles, Finance `NT_STATUS_ACCESS_DENIED` |

## 09 — VPN L2TP/IPsec depuis le PC Windows externe

Ces captures sont classées dans l'ordre chronologique de la mise au point, le 12/12/2026.

| Fichier | Source | Démontre |
|---|---|---|
| `01-sslvpn-reponse-invalide.png` | fig. 8.7 | Le portail SSL-VPN 10.0.0.1:4433 renvoie `ERR_INVALID_HTTP_RESPONSE` → passage à L2TP/IPsec |
| `02-wireshark-ike-esp-erreur-809.png` | fig. 8.8 | Pendant l'erreur 809, le PC 192.168.50.10 émet déjà de l'ISAKMP et de l'ESP vers 10.0.0.1 |
| `03-parametres-ike-ipsec.png` | fig. 8.5 | IKE AES-256 / SHA2-256 / DH 14 / 86 400 s ; IPsec ESP en mode Transport, AES-256 |
| `04-ppp-ipcp-up-l2tp-ike-ready.png` | **capture 20261212-220747** (fig. 8.9) | PPP et IPCP *UP* sur Virtual-Template1 ; session L2TP `employe_vpn` ; 2 IKE SA *RD* (READY) avec 192.168.50.10 |
| `05-ipsec-sa-aes256-sha256.png` | **capture 20261212-220730** (fig. 8.10) | `POL_VPN_NOMADE`, ACL 3095, mode Transport, AES-256 / SHA2-256-128 ; 15 paquets chiffrés / 85 déchiffrés |
| `06-test-netconnection-80-445.png` | **capture 20261212-221043** (fig. 8.11) | TCP 445 et 80 de 172.16.1.70 joints par `VPN-Entreprise`, source 172.18.1.26, `TcpTestSucceeded True` |
| `07-samba-ecriture-lecture-vpn.png` | fig. 8.12 | `net use` avec `user_direction`, écriture puis lecture de `Test_VPN.txt` |
| `08-refus-finance-it-commun-ok.png` | fig. 8.13 | Finance et IT « Accès refusé » ; Commun consultable, à travers le VPN |
| `09-net-use-relecture.png` | fig. 8.14 | Partage remonté après reconnexion et fichier relu |
