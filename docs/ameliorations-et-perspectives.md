# Améliorations et perspectives

Les fonctions de la maquette sont démontrées par les captures de [`evidence/`](../evidence). Cette page rassemble les deux réserves qui restent sur le Wi-Fi et le VPN, puis les améliorations proposées dans le rapport (tableau 9.2 et perspectives).

## Réserves ciblées

| Domaine | Ce qui est démontré | Ce qui reste à démontrer |
|---|---|---|
| **Wi-Fi centralisé** | 4 AP enregistrés à l'état *normal*, avec adresse DHCP dans le VLAN 888 ([`display ap all`](../evidence/03-wifi-centralise/display-ap-all-4-ap-normal.png), 14/12/2026) ; 4 SSID ; 4 stations associées ; liaison CAPWAP établie | La **découverte du contrôleur par l'option DHCP 43** : `option 43 sub-option 2 ip-address 172.16.0.100` est configurée dans le pool `AP-MANAGEMENT`, mais sur AP1 l'adresse de l'AC avait été saisie une fois avant le passage en DHCP. |
| **VPN L2TP/IPsec** | Tunnel établi depuis le PC Windows externe : IKE SA *READY*, ESP AES-256 / SHA2-256 avec trafic chiffré et déchiffré, TCP 80/445 et SMB depuis 172.18.1.26 (captures 20261212-220747, -220730, -221043) | Le **test négatif du L2TP non chiffré**. L'ACL 3096 est appliquée en sortie sur ISP GE0/0/0 et l'historique CLI montre qu'elle est active, mais ses 21 correspondances relevées concernent la règle 10 `permit ip`, aucune la règle 5 `deny udp … 1701`. |

## Améliorations proposées (rapport, tableau 9.2)

| Domaine | Amélioration |
|---|---|
| Sécurité | Ouvrir la DMZ publique aux VLAN internes (règle trust → 172.16.3.130 en http/https, conformément au sujet). Retirer les règles de test et de l'ancien SSL-VPN (1, 11, 14, 15, 16), en particulier la règle 11 qui expose l'administration HTTPS du pare-feu. |
| Stockage | Ouvrir SMB aux VLAN internes autorisés ; ajouter les captures des comptes `user_finance` et `user_it`. |
| DNS | Ajouter une zone inverse sur le serveur du FAI pour supprimer le délai et obtenir une réponse faisant autorité ; distribuer le DNS par DHCP (`dns-list`). |
| Serveurs | Régénérer les clés d'hôte SSH de l'une des deux VM clonées (`ssh-keygen -A`). |
| Recette | Capturer trois refus déjà assurés par la politique : SSH depuis un poste non IT, LAN → ONG, HTTP depuis le poste ouvrier. |

## Perspectives

- **Haute disponibilité :** paire de pare-feu (HRP/VRRP), double cœur, contrôleur de secours, double accès Internet. L'agrégation LACP actuelle protège déjà les liens.
- **Identités centralisées :** annuaire LDAP/RADIUS pour unifier les comptes VPN, Wi-Fi 802.1X et Samba.
- **VPN :** IKEv2 avec certificats ou EAP, profils par groupe, journalisation des sessions.
- **Exploitation :** NTP, Syslog et SNMP centralisés, supervision, sauvegarde automatique des configurations.
- **Services :** HTTPS avec certificats pour les deux sites, DNS interne, NAS dédié.

## Notes sur les sources publiées

- **Configurations.** Ce sont les dernières versions sauvegardées dans le projet eNSP. Pour SW-ACC2 et SW-ACC3, la sauvegarde date du 20/11/2026 ; pour SW-ONG, du 12/12/2026 (dans ce fichier, le port GE0/0/6 de CLIENT-ONG n'a pas encore de VLAN). L'état en cours lors des tests finaux est celui que montrent les captures.
- **Compte VPN.** `employe_vpn` est stocké dans la base utilisateurs de l'USG, qui n'est pas exportée dans `vrpcfg.cfg`. Sa présence est prouvée par `display l2tp session`.
- **Éléments configurés en plus**, absents du rapport : la politique `PROTECT-CORE` sur SW-CORE (DHCP permis, IP vers la MAC du cœur refusée dans les VLAN utilisateurs).
- **Rapport.** Il est publié en PDF, sa forme finale. Les schémas sont publiés en PNG, tels qu'ils figurent dans le rapport.
