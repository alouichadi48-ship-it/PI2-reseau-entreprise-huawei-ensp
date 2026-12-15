# Commandes de vérification

Commandes utilisées pendant la recette (annexe A du rapport). Ce sont des commandes saisies à la main, pas un script.

## Pare-feu USG6000V

```text
display ip interface brief
display zone
display eth-trunk 1
display security-policy rule all
display nat-policy rule all
display nat server
display policy-based-route rule all
display ip routing-table
display ike sa
display ipsec sa
display l2tp session
display firewall session table
```

## SW-CORE et AC6005

```text
display ip pool
display vlan
display port vlan
display ap all
display station all
display vap all
display ssid-profile name WIFI-INVITES
```

## Rocky Linux

```bash
ip -br a ; ip route ; systemctl status httpd sshd smb
testparm -s ; pdbedit -L ; smbclient //172.16.1.70/Direction -U user_direction -c 'ls'
curl -I -H "Host: www.entreprise2026.org" http://127.0.0.1
```

## Windows (PowerShell), client externe 192.168.50.10

```powershell
Test-NetConnection 172.16.1.70 -Port 445 ; Test-NetConnection 172.16.1.70 -Port 80
net use \\172.16.1.70\Direction /user:user_direction *
Get-ChildItem "\\172.16.1.70\Direction" ; Get-Content "\\172.16.1.70\Direction\Test_VPN.txt"
nslookup www.entreprise2026.org 198.51.100.10
```
