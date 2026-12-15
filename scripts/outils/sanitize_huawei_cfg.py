#!/usr/bin/env python3
"""Masque les secrets d'une configuration Huawei VRP avant publication.

Utilise pour preparer ce depot : chaque fichier de configs/huawei/ est passe
par sanitize(). Le script remplace les valeurs (chiffrees ou en clair) des
mots de passe, cles pre-partagees IKE et phrases WPA2 par <SECRET-MASQUE>, puis
verifie qu'aucun marqueur de chiffrement Huawei (%^%#, @%@%, %$%$, $1a$) ne
subsiste.

Usage : python sanitize_huawei_cfg.py entree.cfg > sortie.cfg
"""
import re
import sys

MASK = "<SECRET-MASQUE>"

RULES = [
    # IKE pre-shared key (USG / AR)
    (re.compile(r"^(\s*pre-shared-key\s+(?:cipher\s+|simple\s+)?)\S.*$", re.M), r"\g<1>" + MASK),
    # WLAN WPA2 PSK : "security wpa2 psk pass-phrase <secret> aes"
    (re.compile(r"(pass-phrase\s+)\S+", re.M), r"\g<1>" + MASK),
    # local-user / manager-user passwords (cipher, simple, irreversible-cipher)
    (re.compile(r"(password\s+(?:cipher|simple|irreversible-cipher)\s+)\S+", re.M), r"\g<1>" + MASK),
    # RADIUS / HWTACACS shared keys
    (re.compile(r"((?:shared-key|key)\s+(?:cipher|simple)\s+)\S+", re.M), r"\g<1>" + MASK),
    # SNMP communities
    (re.compile(r"(community\s+(?:read|write)\s+(?:cipher\s+)?)\S+", re.M), r"\g<1>" + MASK),
]

LEFTOVER = re.compile(r"%\^%#|@%@%|%\$%\$|\$1a\$")


def sanitize(text: str):
    count = 0
    for pattern, repl in RULES:
        text, n = pattern.subn(repl, text)
        count += n
    if LEFTOVER.search(text):
        raise ValueError("marqueur de secret Huawei encore present apres masquage")
    return text, count


if __name__ == "__main__":
    with open(sys.argv[1], encoding="latin-1") as fh:
        out, n = sanitize(fh.read())
    sys.stdout.write(out)
    sys.stderr.write(f"{n} secret(s) masque(s)\n")
