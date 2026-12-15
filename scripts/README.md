# Scripts

## Maquette

**La maquette finale n'utilise aucun script d'automatisation.** Les équipements Huawei ont été configurés en CLI (et par l'interface Web pour l'USG et l'AC). Les serveurs Rocky Linux et le client Windows ont été configurés à la main.

Les commandes de vérification réellement utilisées sont listées dans l'annexe A du rapport et dans [`commandes-verification.md`](commandes-verification.md).

Un script PHP (`create_vlans.php`) figure dans les notes historiques du projet. Il visait pfSense, pendant le premier prototype sous EVE-NG, et son plan de VLAN (par exemple un VLAN 170 « SITE2 ») ne correspond pas à la maquette finale. Rien ne prouve qu'il ait été exécuté : il n'est donc pas publié.

## `outils/` — préparation de ce dépôt

| Script | Rôle |
|---|---|
| [`outils/sanitize_huawei_cfg.py`](outils/sanitize_huawei_cfg.py) | Masque les secrets d'une configuration Huawei VRP avant publication : clé IKE, phrases WPA2, mots de passe `cipher`, `simple` et `irreversible-cipher`. Il vérifie ensuite qu'aucun marqueur de chiffrement ne subsiste. Il a servi à produire `configs/huawei/`. |

```powershell
python scripts/outils/sanitize_huawei_cfg.py vrpcfg.cfg > FW1_publie.cfg
```
