#!/usr/bin/env python3

import platform
import time
import os

# Kontrollera operativsystem
system = platform.system()

if system == "Windows":
    print("[+] Windows upptäckt. Scriptet fortsätter...\n")
elif system == "Linux":
    print("[-] Linux upptäckt. Detta script är avsett för Windows.")
    exit(1)
elif system == "Darwin":
    print("[-] macOS upptäckt. Detta script är avsett för Windows.")
    exit(1)
else:
    print(f"[-] Okänt operativsystem ({system}). Avbryter körning.")
    exit(1)

# EICAR test-sträng (EXAKT korrekt)
eicar_str = "X5O!P%@AP[4\\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*"

# Filplats (Skrivbordet)
desktop_path = os.path.join(os.environ["USERPROFILE"], "Desktop")
file_name = "AV-TEST-NOT-DANGEROUS.txt"
file_path = os.path.join(desktop_path, file_name)

print(f"[+] Skapar testfil: {file_path}")

# Skapa filen
try:
    with open(file_path, "w") as f:
        f.write(eicar_str)
    print("[+] EICAR-testfil skapad.")
except Exception as e:
    print("[!!!] Kunde inte skapa filen.")
    print(e)
    exit(1)

# Vänta på AV/EDR
print("[*] Väntar på antivirus/EDR-respons...\n")
time.sleep(3)

# Kontrollera om filen finns kvar
try:
    if os.path.exists(file_path):
        print("[!] Filen finns fortfarande kvar. Försöker läsa innehållet...")

        with open(file_path, "r") as f:
            content = f.read()

        if content == eicar_str:
            print("[!!!] VARNING: Filen finns kvar och innehållet är intakt.")
            print("[!!!] Antivirus verkar INTE ha reagerat.")
        else:
            print("[?] Filen finns kvar men innehållet har ändrats.")
    else:
        print("[+] Filen finns inte kvar.")
        print("[+] Antivirus/EDR har troligen tagit bort eller karantänsatt filen.")
except Exception:
    print("[!!!] Filen kunde inte läsas.")
    print("[!!!] Antivirus/EDR har troligen tagit bort eller låst filen.")
    print("[---] Ditt säkerhetsskydd fungerar korrekt.")
