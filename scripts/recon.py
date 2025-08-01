#!/usr/bin/env python3
"""
Script de reconnaissance automatique pour TryHackMe
Usage: python3 recon.py <target_ip>
"""

import sys
import subprocess
import os
from datetime import datetime

def run_command(command, output_file=None):
    """Exécute une commande et sauvegarde optionnellement le résultat"""
    print(f"[+] Exécution: {command}")
    try:
        if output_file:
            with open(output_file, 'w') as f:
                result = subprocess.run(command, shell=True, capture_output=True, text=True)
                f.write(result.stdout)
                if result.stderr:
                    f.write(f"\n--- STDERR ---\n{result.stderr}")
            print(f"[+] Résultat sauvegardé dans: {output_file}")
        else:
            subprocess.run(command, shell=True)
        return True
    except Exception as e:
        print(f"[-] Erreur: {e}")
        return False

def create_room_folder(target_ip):
    """Crée un dossier pour la room avec l'IP target"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    folder_name = f"room_{target_ip}_{timestamp}"
    room_path = os.path.join("rooms", folder_name)
    
    if not os.path.exists(room_path):
        os.makedirs(room_path)
        print(f"[+] Dossier créé: {room_path}")
    
    return room_path

def nmap_scan(target_ip, room_path):
    """Effectue différents scans nmap"""
    print("\n=== NMAP RECONNAISSANCE ===")
    
    # Scan rapide des ports ouverts
    quick_scan = f"nmap -T4 -F {target_ip}"
    run_command(quick_scan, os.path.join(room_path, "nmap_quick.txt"))
    
    # Scan complet avec version et scripts
    full_scan = f"nmap -sS -sV -sC -O {target_ip}"
    run_command(full_scan, os.path.join(room_path, "nmap_full.txt"))
    
    # Scan de tous les ports
    all_ports = f"nmap -p- {target_ip}"
    run_command(all_ports, os.path.join(room_path, "nmap_all_ports.txt"))

def web_enum(target_ip, room_path):
    """Énumération web si port 80/443 ouvert"""
    print("\n=== WEB ENUMERATION ===")
    
    # Vérifier si les ports web sont ouverts
    web_ports = ["80", "443", "8080", "8000"]
    
    for port in web_ports:
        # Test simple de connectivité
        test_cmd = f"curl -s -o /dev/null -w '%{{http_code}}' http://{target_ip}:{port}"
        result = subprocess.run(test_cmd, shell=True, capture_output=True, text=True)
        
        if result.stdout and result.stdout != "000":
            print(f"[+] Port {port} semble ouvert")
            
            # Gobuster directory enumeration
            gobuster_cmd = f"gobuster dir -u http://{target_ip}:{port} -w /usr/share/wordlists/dirb/common.txt -o {os.path.join(room_path, f'gobuster_{port}.txt')}"
            print(f"[+] Lancement Gobuster sur port {port}")
            print(f"[!] Commande: {gobuster_cmd}")

def create_notes_template(target_ip, room_path):
    """Crée un template de notes pour la room"""
    notes_content = f"""# TryHackMe Room - {target_ip}

## Informations générales
- **IP Target**: {target_ip}
- **Date**: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
- **OS**: 
- **Difficultés**: 

## Énumération

### Nmap
- Ports ouverts:
- Services identifiés:
- Vulnérabilités potentielles:

### Web Enumeration
- Directories trouvés:
- Technologies identifiées:
- Points d'entrée potentiels:

## Exploitation

### Initial Access
- Méthode utilisée:
- Payload:
- Shell obtenu:

### Privilege Escalation
- Méthode utilisée:
- Commandes:
- Root flag:

## Flags
- **User flag**: 
- **Root flag**: 

## Lessons Learned
- 
- 
- 

## Ressources utilisées
- 
- 
"""
    
    notes_file = os.path.join(room_path, "notes.md")
    with open(notes_file, 'w') as f:
        f.write(notes_content)
    
    print(f"[+] Template de notes créé: {notes_file}")

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 recon.py <target_ip>")
        sys.exit(1)
    
    target_ip = sys.argv[1]
    print(f"[+] Début de la reconnaissance pour: {target_ip}")
    
    # Créer le dossier de la room
    room_path = create_room_folder(target_ip)
    
    # Créer le template de notes
    create_notes_template(target_ip, room_path)
    
    # Lancer les scans
    nmap_scan(target_ip, room_path)
    web_enum(target_ip, room_path)
    
    print(f"\n[+] Reconnaissance terminée!")
    print(f"[+] Résultats dans: {room_path}")
    print(f"[+] Ouvrez le fichier notes.md pour documenter vos findings")

if __name__ == "__main__":
    main()
