# Cheatsheet Gobuster

## Directory Busting

### Scan de base
```bash
gobuster dir -u http://target.com -w /path/to/wordlist.txt
```

### Avec extensions de fichiers
```bash
gobuster dir -u http://target.com -w /path/to/wordlist.txt -x php,html,txt,js
```

### Avec cookies/authentification
```bash
gobuster dir -u http://target.com -w /path/to/wordlist.txt -c "session=value"
```

### Ignorer les codes d'erreur
```bash
gobuster dir -u http://target.com -w /path/to/wordlist.txt -b 404,403
```

## DNS Subdomain Enumeration

### Scan subdomains
```bash
gobuster dns -d target.com -w /path/to/subdomains.txt
```

## Virtual Host Discovery

### VHost enumeration
```bash
gobuster vhost -u http://target.com -w /path/to/subdomains.txt
```

## Options utiles

### Threads et timeout
```bash
gobuster dir -u http://target.com -w /path/to/wordlist.txt -t 50 --timeout 10s
```

### User-Agent personnalisé
```bash
gobuster dir -u http://target.com -w /path/to/wordlist.txt -a "Custom-Agent"
```

### Proxy
```bash
gobuster dir -u http://target.com -w /path/to/wordlist.txt --proxy http://127.0.0.1:8080
```

### Mode récursif
```bash
gobuster dir -u http://target.com -w /path/to/wordlist.txt -r
```

## Wordlists communes

### Dirbuster
- `/usr/share/dirbuster/wordlists/`
- `directory-list-2.3-medium.txt`

### SecLists
- `/usr/share/seclists/Discovery/Web-Content/`
- `common.txt`
- `big.txt`
