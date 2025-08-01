# Cheatsheet Nmap

## Scans de base

### Scan simple
```bash
nmap <target>
```

### Scan avec détection d'OS et services
```bash
nmap -sS -sV -O <target>
```

### Scan complet avec scripts
```bash
nmap -sS -sV -sC -O <target>
```

### Scan de tous les ports
```bash
nmap -p- <target>
```

## Scans spécialisés

### Scan UDP
```bash
nmap -sU <target>
```

### Scan discret (SYN)
```bash
nmap -sS <target>
```

### Scan agressif
```bash
nmap -A <target>
```

### Scan rapide (ports les plus communs)
```bash
nmap -F <target>
```

## Options utiles

### Sauvegarder les résultats
```bash
nmap -oN output.txt <target>
nmap -oX output.xml <target>
nmap -oA output <target>  # Tous les formats
```

### Vitesse de scan
```bash
nmap -T4 <target>  # Rapide
nmap -T2 <target>  # Lent (discret)
```

### Scripts NSE
```bash
nmap --script vuln <target>
nmap --script=smb-enum-shares <target>
nmap --script=http-enum <target>
```

## Exemples pratiques

### Scan réseau local
```bash
nmap 192.168.1.0/24
```

### Scan avec plage de ports
```bash
nmap -p 1-1000 <target>
nmap -p 80,443,8080 <target>
```

### Bypass firewall
```bash
nmap -f <target>  # Fragmentation
nmap -D RND:10 <target>  # Decoy
```
