# Guide d'installation — IDS Detection Lab

## Partie 1 : Installation Suricata sur AWS EC2

### Connexion instance
```bash
ssh -i ~/.ssh/web-server-02-key.pem ubuntu@35.180.30.37
```

### Mise à jour système
```bash
sudo apt update && sudo apt upgrade -y
```

### Installation Suricata
```bash
# Ajouter repository
sudo add-apt-repository ppa:oisf/suricata-stable -y
sudo apt update

# Installer
sudo apt install -y suricata jq

# Mettre à jour règles
sudo suricata-update
```

### Configuration Suricata
```bash
# Backup config
sudo cp /etc/suricata/suricata.yaml /etc/suricata/suricata.yaml.backup

# Configuration automatique
sudo sed -i 's|HOME_NET: .*|HOME_NET: "[172.31.46.211/32,35.180.30.37/32]"|g' /etc/suricata/suricata.yaml
sudo sed -i 's|interface: .*|interface: ens5|g' /etc/suricata/suricata.yaml

# Test configuration
sudo suricata -T -c /etc/suricata/suricata.yaml -v
```

### Démarrage Suricata
```bash
sudo systemctl enable suricata
sudo systemctl start suricata
sudo systemctl status suricata
```

### Vérification logs
```bash
sudo tail -f /var/log/suricata/eve.json
```

**Résultat** : 48199 règles chargées, capture trafic actif ✅

---

### Sécurisation serveur
```bash
# Vérifier authentification par clé
sudo sshd -T | grep passwordauthentication
# Résultat : passwordauthentication no ✅

# Installer fail2ban (protection brute force)
sudo apt install -y fail2ban
sudo systemctl enable fail2ban
sudo systemctl start fail2ban
```

**Protection active** :
- Authentification SSH par clé uniquement
- Fail2ban bloque IPs après 5 tentatives échouées
- Suricata enregistre toutes les tentatives

## Partie 2 : Installation Stack ELK (PC Local)

(À compléter)
