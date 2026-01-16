#!/bin/bash
#
# Detta script samlar in systeminformation - RECON
#
# Kan användas för följande attacker:
# - Privilege escalation (t.ex. hitta svaga rättigheter, sudo-misconfig)
# - Local enumeration innan exploitation
# - Kartlägga nätverk och aktiva tjänster
# - Identifiering av potentiella svagheter i filsystemet
#
# Author: Frans Schartau
# Last Update: 2025-01-01


echo "Välkommen till RECON script för att kontrollera en Linux-miljö"

echo
echo "=== SYSTEMINFO ==="
uname -a

echo
echo "=== OS-RELEASE ==="
cat /etc/os-release

echo
echo "=== AKTUELL ANVÄNDARE ==="
echo "$USER"
id

echo
echo "=== ANVÄNDARE MED SHELL ==="
grep "sh$" /etc/passwd

echo
echo "=== GRUPPER ==="
cat /etc/group

echo
echo "=== SUDO-RÄTTIGHETER ==="
sudo -l 2>/dev/null

echo
echo "=== NÄTVERK ==="
ip a | grep inet
ip r
ss -tulnp

echo
echo "=== AKTIVA PROCESSER ==="
ps aux --sort=-%cpu | head -n 10

echo
echo "=== FILSYSTEM & RÄTTIGHETER ==="
find / -perm -4000 2>/dev/null
echo "--- Writable directories ---"
find / -type d -writable 2>/dev/null | head

echo
echo "=== INSTALLERADE PAKET (kort lista) ==="
dpkg -l | head -n 20

echo
echo "=== CRONJOBBS ==="
ls -lha /etc/cron* 2>/dev/null

echo
echo "=== LOKALA NÄTVERKSNAMN & DNS ==="
cat /etc/hosts
cat /etc/resolv.conf

echo
echo "=== SLUT PÅ RECON ==="
