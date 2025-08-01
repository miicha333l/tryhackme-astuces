# Common Wordlists for TryHackMe

## Liens de téléchargement

### SecLists (Recommandé)
```bash
# Installation via git
git clone https://github.com/danielmiessler/SecLists.git

# Ou téléchargement direct
wget https://github.com/danielmiessler/SecLists/archive/master.zip
```

### Dirbuster
```bash
# Sur Kali Linux
/usr/share/dirbuster/wordlists/
```

### Dirb
```bash
# Sur Kali Linux  
/usr/share/dirb/wordlists/
```

## Wordlists essentielles

### Directory Busting
- `common.txt` - Directories communes
- `big.txt` - Large wordlist
- `directory-list-2.3-medium.txt` - Dirbuster medium
- `raft-large-directories.txt` - Raft large

### Subdomain Enumeration
- `subdomains-top1million-5000.txt`
- `fierce-hostlist.txt`
- `dns-Jhaddix.txt`

### Passwords
- `rockyou.txt` - Most common passwords
- `10-million-password-list-top-1000000.txt`
- `darkweb2017-top1000.txt`

### Usernames
- `top-usernames-shortlist.txt`
- `names.txt`
- `xato-net-10-million-usernames.txt`

## Commandes de téléchargement

### RockYou
```bash
# Kali Linux
gunzip /usr/share/wordlists/rockyou.txt.gz

# Ou téléchargement direct
wget https://github.com/brannondorsey/naive-hashcat/releases/download/data/rockyou.txt
```

### SecLists communes
```bash
# Directory enumeration
wget https://raw.githubusercontent.com/danielmiessler/SecLists/master/Discovery/Web-Content/common.txt

# Big directory list
wget https://raw.githubusercontent.com/danielmiessler/SecLists/master/Discovery/Web-Content/big.txt

# Subdomain enumeration
wget https://raw.githubusercontent.com/danielmiessler/SecLists/master/Discovery/DNS/subdomains-top1million-5000.txt
```

## Organisation recommandée

```
wordlists/
├── directories/
│   ├── common.txt
│   ├── big.txt
│   └── directory-list-2.3-medium.txt
├── passwords/
│   ├── rockyou.txt
│   └── darkweb2017-top1000.txt
├── usernames/
│   ├── top-usernames-shortlist.txt
│   └── names.txt
└── subdomains/
    ├── subdomains-top1million-5000.txt
    └── fierce-hostlist.txt
```

## Notes importantes

- Toujours vérifier les licences des wordlists
- RockYou.txt fait ~14GB décompressé
- Privilégier les wordlists spécialisées pour de meilleurs résultats
- Adapter la taille de la wordlist au contexte (CTF vs pentest)
