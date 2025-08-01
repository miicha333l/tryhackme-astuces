# Cheatsheet Linux Privilege Escalation

## Énumération système

### Informations système
```bash
uname -a
cat /etc/issue
cat /etc/passwd
cat /etc/group
```

### Utilisateur actuel
```bash
id
whoami
groups
sudo -l
```

### Processus en cours
```bash
ps aux
ps -ef
top
```

## Recherche de fichiers sensibles

### Fichiers SUID/SGID
```bash
find / -perm -u=s -type f 2>/dev/null
find / -perm -g=s -type f 2>/dev/null
find / -perm -4000 -type f 2>/dev/null
```

### Fichiers modifiables
```bash
find / -writable -type f 2>/dev/null
find / -perm -222 -type f 2>/dev/null
find / -perm -o+w -type f 2>/dev/null
```

### Recherche de mots de passe
```bash
grep -r "password" /etc/ 2>/dev/null
grep -r "pass" /var/ 2>/dev/null
find / -name "*.conf" -exec grep -l "password" {} \; 2>/dev/null
```

## Cron jobs et tâches

### Tâches cron
```bash
cat /etc/crontab
ls -la /etc/cron*
crontab -l
```

### Services et démons
```bash
systemctl list-unit-files
service --status-all
```

## Exploitation commune

### GTFOBins
- Vérifier les binaires SUID sur GTFOBins
- Rechercher les capacités d'évasion

### PATH Hijacking
```bash
echo $PATH
export PATH=/tmp:$PATH
```

### LD_PRELOAD
```bash
sudo -l
# Si LD_PRELOAD est autorisé
```

### Capabilities
```bash
getcap -r / 2>/dev/null
```

## Scripts d'énumération

### LinPEAS
```bash
wget https://github.com/carlospolop/PEASS-ng/releases/latest/download/linpeas.sh
chmod +x linpeas.sh
./linpeas.sh
```

### LinEnum
```bash
wget https://raw.githubusercontent.com/rebootuser/LinEnum/master/LinEnum.sh
chmod +x LinEnum.sh
./LinEnum.sh
```

### Linux Smart Enumeration
```bash
wget https://github.com/diego-treitos/linux-smart-enumeration/raw/master/lse.sh
chmod +x lse.sh
./lse.sh
```
