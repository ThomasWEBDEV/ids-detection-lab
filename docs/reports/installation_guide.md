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


## Partie 2 : Installation Stack ELK (PC Local - WSL Ubuntu)

---

### Prérequis
```bash
# Vérifier environnement
lsb_release -a  # Ubuntu 24.04.2 LTS
free -h         # 7.4 GB RAM
df -h ~         # 914 GB disponibles
```

### Installation Elasticsearch
```bash
# Importer clé GPG
curl -fsSL https://artifacts.elastic.co/GPG-KEY-elasticsearch | sudo gpg --dearmor -o /usr/share/keyrings/elasticsearch-keyring.gpg

# Ajouter repository
echo "deb [signed-by=/usr/share/keyrings/elasticsearch-keyring.gpg] https://artifacts.elastic.co/packages/8.x/apt stable main" | sudo tee /etc/apt/sources.list.d/elastic-8.x.list

# Installer
sudo apt update
sudo apt install -y elasticsearch

# Démarrer
sudo systemctl daemon-reload
sudo systemctl enable elasticsearch.service
sudo systemctl start elasticsearch.service
```

**Mot de passe généré** : `x3dzmpaWMGvji_vCA39H` (utilisateur `elastic`)

### Installation Kibana
```bash
# Installer
sudo apt install -y kibana

# Générer token enrollment
sudo /usr/share/elasticsearch/bin/elasticsearch-create-enrollment-token -s kibana

# Démarrer
sudo systemctl enable kibana
sudo systemctl start kibana
```

**Interface** : http://localhost:5601

**Configuration** :
- Token enrollment collé
- Login elastic avec mot de passe

**Résultat** : Elasticsearch 8.19.11 + Kibana 8.19.11 ✅

---

### Installation Logstash
```bash
# Installer
sudo apt install -y logstash
sudo systemctl enable logstash
```

### Configuration Pipeline Suricata → Elasticsearch

**Récupération logs depuis AWS** :
```bash
ssh -i ~/.ssh/web-server-02-key.pem ubuntu@35.180.30.37
sudo cp /var/log/suricata/eve.json ~/eve.json
sudo chown ubuntu:ubuntu ~/eve.json
exit

scp -i ~/.ssh/web-server-02-key.pem ubuntu@35.180.30.37:~/eve.json ~/ids-detection-lab/data/raw/
```

**Pipeline Logstash** : `/etc/logstash/conf.d/suricata.conf`

**Ingestion données** :
```bash
sudo /usr/share/logstash/bin/logstash -f /etc/logstash/conf.d/suricata.conf
```

**Résultat** : 20,343 événements ingérés dans Elasticsearch ✅
- suricata-2026.02.06 : 10,576 documents
- suricata-2026.02.05 : 9,767 documents
### Visualisations Créées
- **Top Attacking IPs** : Identification des sources malveillantes (Excl. IP Interne)
- **Attack Categories** : Répartition par type de menace (Misc Attack, Protocol Decode, etc.)
- **Alerts Timeline** : Analyse temporelle des pics d'activité
- **Top Attack Signatures** : Identification précise des règles Suricata déclenchées (SSH Scan, Dshield, etc.)
