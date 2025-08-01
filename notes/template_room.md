# Template de Notes pour Room TryHackMe

## Informations générales
- **Nom de la room**: 
- **IP Target**: 
- **Date**: 
- **Difficulté**: 
- **OS**: 

## Énumération

### 1. Nmap
```bash
# Commandes utilisées
nmap -sS -sV -sC -O <target_ip>
```

**Ports ouverts:**
- Port XX/tcp - Service
- Port XX/tcp - Service

**Services identifiés:**
- Service 1: Version X.X
- Service 2: Version X.X

**Vulnérabilités potentielles:**
- 
- 

### 2. Web Enumeration (si applicable)
```bash
# Commandes utilisées
gobuster dir -u http://<target_ip> -w /path/to/wordlist.txt
```

**Directories trouvés:**
- /admin
- /backup
- /config

**Technologies identifiées:**
- Framework: 
- Language: 
- Server: 

### 3. Autres énumérations
- SMB:
- SSH:
- FTP:

## Exploitation

### Initial Access
**Vulnérabilité exploitée:**


**Méthode utilisée:**


**Payload/Commandes:**
```bash

```

**Shell obtenu:**
- Type: 
- Utilisateur: 
- Privilèges: 

### Privilege Escalation
**Vulnérabilité exploitée:**


**Méthode utilisée:**


**Commandes:**
```bash

```

**Résultat:**
- Root access: 
- Méthode: 

## Flags
- **User flag**: 
- **Root flag**: 

## Post-Exploitation
**Persistance:**


**Données intéressantes trouvées:**
- 
- 

## Lessons Learned
1. 
2. 
3. 

## Outils utilisés
- [ ] Nmap
- [ ] Gobuster
- [ ] Burp Suite
- [ ] Metasploit
- [ ] LinPEAS
- [ ] Autres: 

## Ressources utilisées
- 
- 
- 

## Screenshots
*Ajouter captures d'écran importantes ici*

---
**Notes supplémentaires:**
