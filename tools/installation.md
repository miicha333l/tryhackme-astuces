# Outils Essentiels pour TryHackMe

## Installation sur Windows

### 1. Windows Subsystem for Linux (WSL)
```powershell
# Installer WSL2
wsl --install

# Installer Kali Linux
wsl --install -d kali-linux
```

### 2. Outils Windows natifs

#### Nmap
- Télécharger depuis: https://nmap.org/download.html
- Version Windows avec interface graphique Zenmap

#### Burp Suite Community
- Télécharger depuis: https://portswigger.net/burp/communitydownload
- Version gratuite suffisante pour TryHackMe

#### Wireshark
- Télécharger depuis: https://www.wireshark.org/download.html

#### Python
- Télécharger depuis: https://www.python.org/downloads/
- Installer pip, requests, beautifulsoup4

### 3. Extensions navigateur

#### Firefox
- FoxyProxy (gestion proxy pour Burp)
- User-Agent Switcher
- Cookie Editor

#### Chrome
- ModHeader
- Proxy SwitchyOmega

## Installation sur Linux/WSL

### Mettre à jour le système
```bash
sudo apt update && sudo apt upgrade -y
```

### Outils de reconnaissance
```bash
# Nmap
sudo apt install nmap -y

# Gobuster
sudo apt install gobuster -y

# Dirb
sudo apt install dirb -y

# Nikto
sudo apt install nikto -y

# Enum4linux
sudo apt install enum4linux -y
```

### Outils d'exploitation
```bash
# Metasploit
sudo apt install metasploit-framework -y

# John the Ripper
sudo apt install john -y

# Hashcat
sudo apt install hashcat -y

# Hydra
sudo apt install hydra -y

# SQLmap
sudo apt install sqlmap -y
```

### Outils de post-exploitation
```bash
# LinPEAS
wget https://github.com/carlospolop/PEASS-ng/releases/latest/download/linpeas.sh

# Pspy
wget https://github.com/DominicBreuker/pspy/releases/download/v1.2.0/pspy64

# Linux Smart Enumeration
wget https://github.com/diego-treitos/linux-smart-enumeration/raw/master/lse.sh
```

### Reverse shells
```bash
# Netcat
sudo apt install netcat -y

# Socat
sudo apt install socat -y

# Rlwrap (pour shells interactifs)
sudo apt install rlwrap -y
```

## Configuration

### Configurer Burp Suite
1. Ouvrir Burp Suite
2. Proxy > Options
3. Configurer l'interface 127.0.0.1:8080
4. Configurer le navigateur pour utiliser ce proxy

### Configurer les alias utiles
```bash
# Ajouter au .bashrc ou .zshrc
echo 'alias ll="ls -la"' >> ~/.bashrc
echo 'alias la="ls -la"' >> ~/.bashrc
echo 'alias ..="cd .."' >> ~/.bashrc
echo 'alias python="python3"' >> ~/.bashrc
echo 'alias nse="ls /usr/share/nmap/scripts/ | grep"' >> ~/.bashrc
source ~/.bashrc
```

### Variables d'environnement utiles
```bash
# Ajouter au .bashrc
export WORDLISTS="/usr/share/wordlists"
export SECLISTS="/usr/share/seclists"
export THM_IP=""  # Pour stocker l'IP de la machine TryHackMe
```

## Scripts utiles

### Créer un répertoire de travail rapide
```bash
#!/bin/bash
# save as: ~/bin/thm-setup
mkdir -p ~/thm/$(date +%Y%m%d)_$1
cd ~/thm/$(date +%Y%m%d)_$1
echo "Room: $1" > notes.md
echo "Date: $(date)" >> notes.md
echo "IP: " >> notes.md
```

### Scan automatique
```bash
#!/bin/bash
# save as: ~/bin/thm-scan
TARGET=$1
nmap -sS -sV -sC -oN nmap_full.txt $TARGET
nmap -p- -oN nmap_all_ports.txt $TARGET
```

## Vérification de l'installation

```bash
# Tester les outils principaux
which nmap && echo "✓ Nmap installé"
which gobuster && echo "✓ Gobuster installé"
which john && echo "✓ John installé"
which hydra && echo "✓ Hydra installé"
which metasploit && echo "✓ Metasploit installé"
```
