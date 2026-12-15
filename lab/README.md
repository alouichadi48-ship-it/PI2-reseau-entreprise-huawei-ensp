# Comprendre et reproduire la maquette

## Contenu

| Élément | Fichier | Remarque |
|---|---|---|
| Topologie eNSP | [`ensp/projet-l3.topo`](ensp/projet-l3.topo) | Fichier du projet. Les identifiants des cartes réseau de l'hôte (`adapterUid`) ont été vidés. |
| Configurations | [`../configs/huawei/`](../configs/huawei) | Une par équipement, secrets masqués |
| Plan d'adressage | [`../docs/plan-adressage.md`](../docs/plan-adressage.md) | — |

**Non fournis**, car non publiables ou absents des sources : les images système Huawei (USG6000V, AC, AP), les disques des VM Rocky Linux, les fichiers `flash.efz` et les configurations Apache et DNS.

## Prérequis et versions

Les versions indiquées sont celles relevées dans le rapport, les configurations et les captures. « Non relevée » signifie que la version n'apparaît dans aucune source.

| Composant | Version | Rôle |
|---|---|---|
| Huawei eNSP | V100R003C00SPC100 (installeur du projet) | Simulation des équipements |
| VirtualBox | non relevée (requise par eNSP) | Exécution des images USG, AC et AP |
| USG6000V | VRP V500R005C10SPC300 | Pare-feu de cœur FW1 |
| AC6005 | V200R007C10SPC300 | Contrôleur WLAN AC1 |
| AP6050DN ×1, AP7050DE ×3 | V200R007C10SPC300 | Points d'accès FIT |
| AR2220 ×2 | V200R003C00 | Routeurs ISP et ISP-ONG |
| S5700 ×6 | non relevée | SW-CORE, SW-ACC1/2/3, SW-ONG, SW-PRODUCTION |
| VMware Workstation | non relevée | Réseaux hôte VMnet2, VMnet11, VMnet12 |
| Rocky Linux ×2 | non relevée ; Apache 2.4.62, Samba 4.22 | SERVEUR-INTRANET, SERVEUR-DMZ |
| Windows 11 (PC réel) | PowerShell 5.1 | Poste IT, internaute, client VPN |
| Wireshark | non relevée | Diagnostic (erreur 809) |

## Procédure

1. **Installer eNSP** et ses dépendances. Importer les images de base de l'USG6000V et de l'AC/AP depuis une source Huawei officielle (elles ne sont pas fournies ici).
2. **Ouvrir `lab/ensp/projet-l3.topo`.** Il contient 33 nœuds et 29 liaisons. Les objets **Cloud** (`SERVEUR-INTRANET`, `SERVEUR-DMZ`, `CLIENT IT`, `CLIENT-EXTERNE-VPN`) ne sont plus rattachés à une carte : il faut les relier aux cartes VMware de la machine locale.
   - `SERVEUR-INTRANET` → réseau VMware de la VM Intranet, raccordé à SW-CORE GE0/0/10 (VLAN 100) ;
   - `SERVEUR-DMZ` → réseau VMware de la VM DMZ, raccordé à FW1 GE1/0/1 ;
   - `CLIENT IT` → carte du PC Windows en 172.16.1.10/26, raccordée à SW-ACC1 GE0/0/4 (VLAN 30) ;
   - `CLIENT-EXTERNE-VPN` → carte du PC Windows en 192.168.50.10/24, raccordée à ISP GE0/0/1.

   Le rapport mentionne VMnet2, 11 et 12 sans détailler la correspondance carte par carte ; il faut donc la refaire selon l'hôte.
3. **Charger les configurations.** Pour chaque équipement, remplacer d'abord chaque `<SECRET-MASQUE>` par une valeur choisie localement, puis coller la configuration en CLI (ou la placer comme fichier de démarrage). Le compte VPN `employe_vpn` doit être recréé sur l'USG, car il ne figure pas dans `vrpcfg.cfg`.
4. **Préparer les serveurs Rocky Linux** :
   - adresses 172.16.1.70/26 (passerelle 172.16.1.65) et 172.16.3.130/27 (passerelle 172.16.3.129) ;
   - Apache sur les deux, hôte virtuel `www.entreprise2026.org` sur le serveur DMZ ;
   - compte `adminweb` (groupe wheel), ssh ouvert dans firewalld ;
   - Samba sur l'Intranet, selon [`../configs/servers/samba/smb.conf.testparm.txt`](../configs/servers/samba/smb.conf.testparm.txt) : groupes `grp_*`, comptes `user_*`, contexte SELinux `samba_share_t`.
5. **Configurer le DNS du FAI** sur `SERVER-DNS-FAI` (198.51.100.10) : `entreprise2026.org` et `www.entreprise2026.org` → 10.0.0.1.
6. **Créer la connexion VPN Windows** « VPN-Entreprise » : type L2TP/IPsec avec clé pré-partagée, serveur 10.0.0.1, authentification CHAP, chiffrement personnalisé, compte `employe_vpn` (paramètres du tableau 8.1 du rapport).
7. **Vérifier** avec les commandes de [`../scripts/commandes-verification.md`](../scripts/commandes-verification.md), en comparant aux captures de [`../evidence/`](../evidence).

## Points d'attention

- Sur l'USG, le trafic L2TP déchiffré (UDP 1701) est destiné à la zone **local** : sans la règle untrust → local UDP 1701, Windows renvoie l'erreur 809.
- Sur l'USG, le trafic intra-zone (trust → trust) n'est pas filtré par la règle par défaut : les isolements internes demandent des règles explicites.
- Le DHCP de l'USG n'a jamais délivré de bail dans cette maquette ; c'est pourquoi le service est porté par SW-CORE et l'AC.
- Les deux VM clonées doivent recevoir de nouvelles clés d'hôte SSH (`ssh-keygen -A`).
