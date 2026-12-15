# Documentation technique

Pour chaque fonction, on indique **ce qui est configuré** et **ce qui a été testé**, avec la preuve correspondante. Les numéros de figures renvoient au [rapport PDF](Rapport_PI2_Mohamed_Chedi_Aloui.pdf). Les configurations citées se trouvent dans [`configs/huawei/`](../configs/huawei).

---

## 1. Architecture et agrégation LACP (E01)

**Configuré.** Cœur replié : FW1 (USG6000V) porte toutes les passerelles. Il est relié à SW-CORE par `Eth-Trunk1` (`mode lacp-static`), avec GE1/0/2 et GE1/0/3 côté pare-feu et GE0/0/8 et GE0/0/9 côté cœur. Le trunk transporte les VLAN 10, 20, 30, 50, 60, 70–72, 80, 90, 100, 160, 888 et 999. Chaque VLAN aboutit sur une sous-interface `Eth-Trunk1.x` (`vlan-type dot1q x`). L'interface parente n'a pas d'adresse ; elle apparaît donc « protocol down », ce qui est normal.

**Testé.** `display eth-trunk 1` montre les deux membres à l'état *Selected* (figure 2.3). `display ip interface brief` montre toutes les sous-interfaces *up/up* (figure 3.2). → [evidence/01-architecture](../evidence/01-architecture)

**Perspective.** LACP protège les liens ; la redondance des équipements (pare-feu, cœur, contrôleur) relève de l'option O03, traitée en perspective.

**Remarque.** Sur le dessin eNSP ([topologie-ensp.png](../evidence/01-architecture/topologie-ensp.png)), les étiquettes de ports autour de FW1 ne correspondent pas toutes à la CLI. La CLI fait foi : WAN ONG = **GE1/0/4** (10.0.0.5/30), membres LACP = GE1/0/2 et GE1/0/3.

## 2. Segmentation VLAN et plan d'adressage (E02, E03)

**Configuré.** 14 VLAN dimensionnés par VLSM plus la DMZ publique, le pool VPN et les réseaux FAI. Voir [plan-adressage.md](plan-adressage.md).

**Ports d'accès** (configs des switches) :
- SW-ACC1 : GE0/0/2 VLAN 10 (PC1), GE0/0/4 VLAN 30 (CLIENT IT), GE0/0/3 trunk vers AP1 (PVID 888 ; VLAN 50, 60, 160, 888) ;
- SW-ACC2 : GE0/0/2 VLAN 20 (PC2), GE0/0/3 trunk vers AP2 ;
- SW-ACC3 : GE0/0/2 VLAN 30 (PC3), GE0/0/3 trunk vers AP3 ;
- SW-ONG : GE0/0/1 VLAN 70, GE0/0/4 VLAN 71, GE0/0/5 VLAN 72, GE0/0/2 trunk vers AP4 (VLAN 70–72, 160, 888) ;
- SW-PRODUCTION : GE0/0/2 VLAN 80 (PC-TECH), GE0/0/3 VLAN 90 (PC-OUVRIER), aucun AP ;
- SW-CORE : GE0/0/10 en accès VLAN 100 (SERVEUR-INTRANET), GE0/0/5 trunk vers AC1 (PVID 999).

**Testé.** Huit postes filaires reçoivent une adresse de leur VLAN et joignent leur passerelle (5/5), voir le tableau 4.1 du rapport.

## 3. DHCP (E04)

**Configuré.**
- **SW-CORE** sert les réseaux filaires et ceux de l'ONG : pools `dhcp-vlan10/20/30/80/90` et `ong-dept1/2/3`, en `dhcp select global` sur les VLANIF. Chaque pool annonce le pare-feu comme passerelle (`gateway-list`). Le cœur reçoit directement la diffusion du client, donc **aucun agent relais n'est nécessaire**.
- **AC1** sert le Wi-Fi et les AP : pools `WIFI-DIRECTION`, `WIFI-IT`, `WIFI-INVITES` (50 baux, bail de 2 h) et `AP-MANAGEMENT`. Les clients du SSID WIFI-ONG (VLAN 70) reçoivent leur bail de SW-CORE.

**Historique.** Le DHCP était d'abord configuré sur le pare-feu. Les clients ne recevaient jamais d'ACK (DISCOVER reçus et OFFER émis, mais aucun REQUEST). Le service a été déplacé sur SW-CORE.

**Testé.** `display ip pool` sur SW-CORE : 648 adresses, 8 utilisées, 0 conflit (figures 4.2 et 4.3). Baux de PC1 et PC8 avec ping de la passerelle (figure 4.4). Pool invités : 50 adresses disponibles (figure 4.5). → [evidence/02-dhcp](../evidence/02-dhcp)

**Amélioration.** Ajouter `dns-list` aux pools pour distribuer le serveur DNS.

**Configuré en plus, hors rapport.** SW-CORE applique en entrée des VLAN utilisateurs une politique `PROTECT-CORE`. Elle laisse passer le DHCP (ACL 3071) et refuse l'IP destinée à l'adresse MAC du cœur. Ce mécanisme n'est pas décrit dans le rapport et aucun test n'est documenté.

## 4. Wi-Fi centralisé (E07)

**Configuré** (AC1) :
- `capwap source interface vlanif999` (172.16.0.100) ; AP en `ap auth-mode no-auth` ;
- groupes **SIEGE** (AP1–AP3 : VAP Direction, IT, Invités) et **ONG** (AP4 : VAP Invités, ONG) ;
- VAP en transfert direct : l'AP place le trafic des stations dans leur VLAN de service, puis le pare-feu le route avec la même politique qu'au filaire. C'est ce qui donne au VLAN 50 les droits du VLAN 10, et au VLAN 60 ceux du VLAN 30.

| SSID | VLAN | Sécurité | Groupes | Particularité |
|---|---|---|---|---|
| WIFI-DIRECTION | 50 | WPA2-PSK (AES) | SIEGE (3 AP) | droits du VLAN 10 |
| WIFI-IT | 60 | WPA2-PSK (AES) | SIEGE (3 AP) | droits du VLAN 30 |
| WIFI-INVITES | 160 | ouvert | SIEGE + ONG (4 AP) | `max-sta-number 50` par VAP |
| WIFI-ONG | 70 | WPA2-PSK (AES) | ONG (AP4) | DHCP par SW-CORE |

**Testé.** `display ap all` sur l'AC (14/12/2026, capture 20261214-163252) : **4 AP à l'état *normal*** (1 AP6050DN, 3 AP7050DE), adresses DHCP 172.16.3.18, .83, .75, .71 dans le VLAN 888. 4 SSID diffusés, 4 stations associées simultanément (une par SSID), chacune avec une adresse de son VLAN. AP1 passe en DHCP et affiche « CAPWAP LINK IS UP ». → [evidence/03-wifi-centralise](../evidence/03-wifi-centralise)

**Plafond de 50 invités.** Il repose sur deux mécanismes : `max-sta-number 50` sur le profil SSID (par VAP, SSID masqué une fois le plafond atteint) et le pool `WIFI-INVITES` limité à 50 baux, qui fixe la limite pour l'ensemble des AP.

**Réserve.** La découverte du contrôleur **par l'option DHCP 43** reste à démontrer. `option 43 sub-option 2 ip-address 172.16.0.100` est configurée dans le pool `AP-MANAGEMENT`, mais sur AP1 l'adresse du contrôleur (`ac-list 172.16.0.100`) avait été saisie une fois avant le passage en DHCP.

## 5. Serveurs Web et SSH (E05, E06)

**Configuré.** Deux VM Rocky Linux avec Apache. L'Intranet est sur 172.16.1.70 (VLAN 100). Le site public est sur 172.16.3.130 (DMZ publique, publié sur 10.0.0.1:80) en hôte virtuel nommé `www.entreprise2026.org`. Un compte `adminweb` (groupe wheel) existe sur chaque serveur. Le service ssh est ouvert dans firewalld. La règle `IT-TO-SSH` n'autorise TCP 22 que depuis 172.16.1.0/26.

**Testé.** Les deux portails s'affichent avec le marqueur « Mise à jour distante via SSH réussie ». `curl -I -H "Host: www.entreprise2026.org"` renvoie `HTTP/1.1 200 OK` (Apache 2.4.62). Une session SSH `adminweb` depuis le poste IT 172.16.1.10 met la page à jour. → [evidence/04-web-ssh](../evidence/04-web-ssh)

**Amélioration.** Les deux VM ont été clonées : régénérer les clés d'hôte de l'une d'elles (`ssh-keygen -A`) pour que chaque serveur ait sa propre identité SSH.

## 6. Internet simulé, NAT et DNS (E08, E09)

**Configuré.**
- Route par défaut de FW1 vers 10.0.0.2.
- **NAT source Easy-IP (PAT)** : règle `NAT-INTERNET` (trust → untrust, `source-nat easy-ip`), associée à la règle de sécurité `LAN-TO-INTERNET`.
- **NAT Server** : `nat server WEB-PUBLIC protocol tcp global 10.0.0.1 www inside 172.16.3.130 www`, autorisé par `INTERNET-TO-WEB`.
- **DNS chez le FAI** : serveur `SERVER-DNS-FAI` 198.51.100.10 dans la zone d'hébergement. Le routeur ISP garde aussi l'ancienne solution `dns proxy enable` avec `ip host www.entreprise2026.org 10.0.0.1`.

**Testé.** Depuis le PC Windows externe 192.168.50.10, le portail public s'affiche par l'adresse 10.0.0.1 et par le nom `entreprise2026.org`. `nslookup www.entreprise2026.org 198.51.100.10` renvoie 10.0.0.1. → [evidence/05-nat-dns](../evidence/05-nat-dns)

**Amélioration DNS.** La réponse arrive après un court délai et n'est pas marquée « faisant autorité », très probablement à cause de la recherche préalable du nom inverse du serveur. Une zone inverse sur le serveur du FAI rendrait la résolution immédiate.

## 7. Accès indépendant de l'ONG (E11)

**Configuré.**
- 3 VLAN (70, 71, 72) dans 172.17.0.0/16, le SSID WIFI-ONG sur AP4 et l'accès au SSID invités.
- **PBR** sur FW1 : `ONG-LOCAL` (vers 172.16.0.0/16 et 172.17.0.0/16 : `no-pbr`, routage normal) et `ONG-INTERNET` (toute autre destination : `pbr next-hop 10.0.0.6`).
- L'Easy-IP s'applique sur l'interface de sortie GE1/0/4 : l'ONG sort avec l'adresse 10.0.0.5.
- Isolement par les règles `BLOCK-ONG-LAN`, `BLOCK-ONG-DMZ` et `BLOCK-LAN-ONG`. L'ONG garde l'accès au site public (`ONG-TO-WEB-PUBLIC`).

**Testé.** CLIENT-ONG 172.17.0.200 obtient `HTTP/1.1 200 OK` sur `http://203.0.113.10/index.html`. PC9 (VLAN 72) joint une adresse de test chez ISP-ONG. Une fois `BLOCK-ONG-LAN` créée, l'ONG ne joint plus le LAN, et son accès à l'Intranet est refusé. → [evidence/06-ong](../evidence/06-ong)


## 8. Politique de sécurité (E10)

Voir [matrice-flux.md](matrice-flux.md) : zones, 20 règles, distinction testé / déduit de la configuration.

## 9. Stockage Samba (O01, O04)

**Configuré** (serveur 172.16.1.70) : partages `Direction`, `Finance`, `IT` et `Commun` dans `/srv/samba/<partage>`, groupes `grp_direction`, `grp_finance`, `grp_it` et `grp_commun`, comptes `user_direction`, `user_finance` et `user_it`. Les options suivantes sont actives : `security = USER`, `server min protocol = SMB2`, `bind interfaces only = Yes`, `create mask = 0660` et `directory mask = 02770` (le bit setgid fait hériter le groupe). Côté système, les répertoires portent le contexte SELinux `samba_share_t` et le service samba est autorisé dans firewalld. Extrait : [configs/servers/samba/smb.conf.testparm.txt](../configs/servers/samba/smb.conf.testparm.txt).

**Testé** (compte `user_direction`) :
- localement avec `smbclient` : Direction et Commun accessibles, Finance refusé (`NT_STATUS_ACCESS_DENIED`) ;
- à distance par le VPN : écriture puis lecture de `Test_VPN.txt` dans Direction, Finance et IT « Accès refusé », Commun consultable. → [evidence/08-samba](../evidence/08-samba), [evidence/09-vpn-l2tp-ipsec](../evidence/09-vpn-l2tp-ipsec)

**Amélioration.** SMB est aujourd'hui ouvert au pool VPN (règle 18) ; une règle équivalente pour les VLAN internes autorisés compléterait l'accès depuis le siège.

## 10. VPN nomade L2TP/IPsec depuis un PC Windows externe (O02)

### Configuration

| Élément | Valeur |
|---|---|
| Client | PC Windows réel, 192.168.50.10. Connexion native « VPN-Entreprise » : L2TP/IPsec, clé pré-partagée, CHAP, chiffrement personnalisé |
| Passerelle | FW1, 10.0.0.1, GE1/0/0 (untrust), `ipsec policy POL_VPN_NOMADE` |
| Politique IPsec | `ipsec policy-template VPN_L2TP` (mode template, `scenario point-to-multi-point l2tp-user-access`), `security acl 3095` (UDP source 1701) |
| Phase 1 (IKE) | IKEv1, mode principal, clé pré-partagée, AES-256, SHA2-256, DH groupe 14, 86 400 s (`ike proposal 20`) |
| Phase 2 (IPsec) | ESP, **mode transport**, AES-256, SHA2-256-128, anti-rejeu, 3 600 s |
| L2TP / PPP | `l2tp-group default-lns`, `Virtual-Template1` 172.18.1.1/24, `ppp authentication-mode chap`, `service-scheme VPN_L2TP` → pool `VPN_L2TP` (172.18.1.10–.50) |
| Utilisateur | `employe_vpn` (compte local du pare-feu ; il n'apparaît pas dans `vrpcfg.cfg`, où la base utilisateurs USG n'est pas exportée) |
| Règles | `INTERNET-TO-IPSEC` (UDP 500, UDP 4500, ESP), `TEST-L2TP-1701` (UDP 1701 vers la zone local), `L2TP-TO-INTRANET` (pool VPN → 172.16.1.70 : SMB, HTTP, HTTPS) |
| Côté FAI | ACL 3096 sur ISP GE0/0/0 en sortie : `deny udp destination 10.0.0.1 destination-port eq 1701`, puis `permit ip` |

**Deux identités distinctes.** `employe_vpn` (compte du pare-feu) ouvre le tunnel. `user_direction` (compte Samba) ouvre le partage. Obtenir l'accès au réseau ne donne donc pas accès aux fichiers.

### Démarche et diagnostic

1. **SSL-VPN (port 4433) abandonné** : le navigateur affiche `ERR_INVALID_HTTP_RESPONSE`. Une connexion TLS ouverte ne prouve pas qu'un tunnel fonctionne ; ce service n'est donc pas présenté comme réalisé.
2. **Erreur Windows 809 en L2TP/IPsec** : Wireshark montre des paquets ISAKMP et ESP émis par le PC, et le débogage IKE confirme une phase 2 négociée pour UDP 1701. En mode transport, le paquet L2TP déchiffré est destiné au pare-feu lui-même, donc à la zone **local**. Il manquait une règle untrust → local pour UDP 1701.
3. Après l'ajout de cette règle, PPP puis IPCP passent à *UP* et le tunnel s'établit.

### Preuves (12/12/2026)

| Étape | Ce que montre la capture | Fichier |
|---|---|---|
| Tunnel (capture 20261212-220747) | PPP / PPP IPCP *UP* sur Virtual-Template1:0 ; session L2TP de `employe_vpn` ; 2 IKE SA (v1 phase 1 et 2) en *RD* (READY) avec le pair 192.168.50.10 | `04-ppp-ipcp-up-l2tp-ike-ready.png` |
| Chiffrement (capture 20261212-220730) | `POL_VPN_NOMADE`, ACL 3095, mode Transport, ESP-ENCRYPT-AES-256 / ESP-AUTH-SHA2-256-128, **15 paquets chiffrés / 85 déchiffrés** | `05-ipsec-sa-aes256-sha256.png` |
| Réseau (capture 20261212-221043) | `Test-NetConnection 172.16.1.70 -Port 445` puis `-Port 80` : `InterfaceAlias VPN-Entreprise`, `SourceAddress 172.18.1.26`, `TcpTestSucceeded True` | `06-test-netconnection-80-445.png` |
| Fichiers | `net use \\172.16.1.70\Direction /user:user_direction`, écriture puis lecture de `Test_VPN.txt` | `07-samba-ecriture-lecture-vpn.png` |
| Contrôle d'accès | Finance et IT : « Accès refusé » ; Commun : consultable | `08-refus-finance-it-commun-ok.png` |
| Reconnexion | Partage remonté, fichier relu | `09-net-use-relecture.png` |

### Bilan

Le VPN nomade est **fonctionnel de bout en bout** : tunnel IPsec négocié et chiffré, session PPP authentifiée, adresse interne attribuée, puis accès HTTP et SMB au serveur interne avec un contrôle d'accès par groupe qui s'applique aussi à distance. Le client est un vrai PC Windows placé dans le réseau externe simulé de la maquette.

**Réserve.** Le **test négatif du L2TP non chiffré** reste à faire. L'ACL 3096 est appliquée en sortie sur ISP GE0/0/0, et l'historique CLI montre qu'elle est active. Ses 21 correspondances relevées concernent toutefois la règle 10 `permit ip`, aucune la règle 5 `deny udp … 1701`.

**Évolution.** En production, IKEv2 avec certificats remplacerait la clé pré-partagée et CHAP.
