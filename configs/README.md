# Configurations

## `huawei/` — équipements eNSP

Ces fichiers sont les configurations **sauvegardées** dans le projet eNSP `projet-l3`. Elles n'ont pas été réécrites : leur contenu est identique à la sauvegarde, sauf les secrets, qui sont masqués.

| Fichier | Équipement | Origine | Sauvegarde |
|---|---|---|---|
| `FW1_USG6000V.cfg` | Pare-feu de cœur USG6000V (sysname USG6000V1) | `vrpcfg.cfg` | 2026-12-14 21:31 UTC (horodatage interne) |
| `AC1_AC6005.cfg` | Contrôleur WLAN AC6005 | `vrpcfg.zip` | fichier du 14/12/2026 |
| `ISP_AR2220.cfg` | Routeur du FAI principal | `vrpcfg.zip` | fichier du 14/12/2026 |
| `ISP-ONG_AR2220.cfg` | Routeur du FAI de l'ONG | `vrpcfg.zip` | fichier du 14/12/2026 |
| `SW-CORE_S5700.cfg` | Commutateur de cœur | dernier `vrpcfg.cfg` extrait de `flash.efz` | 2026-12-14 22:31 |
| `SW-ACC1_S5700.cfg` | Accès siège 1 | idem | 2026-12-14 22:33 |
| `SW-ACC2_S5700.cfg` | Accès siège 2 (Finance) | idem | 2026-11-20 01:30 |
| `SW-ACC3_S5700.cfg` | Accès siège 3 (IT) | idem | 2026-11-20 01:30 |
| `SW-ONG_S5700.cfg` | Accès ONG | idem | 2026-12-12 00:33 |
| `SW-PRODUCTION_S5700.cfg` | Accès production | idem | 2026-12-14 22:31 |

Pour les switches S5700, eNSP range la configuration dans une image de flash (`flash.efz`) qui contient plusieurs versions compressées de `vrpcfg.cfg`. Seule la plus récente est publiée. Les fichiers `flash.efz` eux-mêmes ne sont pas publiés.

### Secrets masqués

Chaque valeur secrète est remplacée par `<SECRET-MASQUE>`, et chaque fichier commence par un en-tête `!` qui indique le nombre de remplacements.

| Fichier | Secrets masqués |
|---|---|
| FW1 | clé pré-partagée IKE `VPN_L2TP` et mots de passe de 4 comptes d'administration |
| AC1 | 3 phrases WPA2 (Direction, IT, ONG) et mot de passe `admin` |
| ISP, ISP-ONG | mot de passe `admin` |
| 6 switches | mot de passe `admin` |

Le masquage est fait par [`../scripts/outils/sanitize_huawei_cfg.py`](../scripts/outils/sanitize_huawei_cfg.py). Le script échoue s'il reste un marqueur de chiffrement Huawei (`%^%#`, `@%@%`, `%$%$`, `$1a$`). Pour recharger une configuration, il faut d'abord remplacer chaque `<SECRET-MASQUE>` par une valeur choisie localement.

### À savoir

- Le **compte VPN `employe_vpn`** n'apparaît pas dans `FW1_USG6000V.cfg` : l'USG ne l'exporte pas dans ce fichier.
- Ces configurations sont la dernière **sauvegarde**. La configuration en cours lors des derniers tests a pu évoluer sans être sauvegardée (voir [../docs/ameliorations-et-perspectives.md](../docs/ameliorations-et-perspectives.md)).
- Les AP n'ont pas de configuration propre : ils reçoivent tout de l'AC par CAPWAP.

## `servers/` — serveurs Rocky Linux

| Fichier | Contenu |
|---|---|
| `samba/smb.conf.testparm.txt` | Transcription de la sortie `testparm` (figure 8.2 du rapport) |

Les fichiers Apache, SSH, firewalld et les VM elles-mêmes ne sont pas disponibles dans les sources. Ils ne sont donc pas publiés : aucun fichier n'a été reconstitué.
