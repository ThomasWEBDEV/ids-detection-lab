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

---

## Partie 3 : Création Dashboards Kibana

### Accès Kibana

**URL** : http://localhost:5601

**Login** :
- Username : `elastic`
- Password : `x3dzmpaWMGvji_vCA39H`

### Création Data View

1. Menu ☰ → Management → Data Views
2. Create data view
   - Name : `Suricata Events`
   - Index pattern : `suricata-*`
   - Timestamp field : `@timestamp`
3. Save data view

### Exploration des données

Menu ☰ → Analytics → Discover
- Sélectionner Data View : "Suricata Events"
- Changer période : "Last 7 days"
- Filtrer alertes : `event_type: "alert"`

**Résultat** : Visualisation des 266 alertes de sécurité

### Création Dashboard

Menu ☰ → Analytics → Dashboard → Create dashboard

#### Visualisation 1 : Top Attacking IPs

1. Create visualization → Bar vertical
2. Configuration :
   - Filter : `event_type: "alert" AND NOT src_ip: "172.31.46.211"`
   - Horizontal axis : Top values → `src_ip.keyword` → 10 values
   - Rank direction : Descending
3. Save and return → Title : `Top Attacking IPs`

#### Visualisation 2 : Attack Categories

1. Create visualization → Pie
2. Configuration :
   - Filter : `event_type: "alert" AND NOT src_ip: "172.31.46.211"`
   - Slice by : Top values → `alert.category.keyword` → 10 values
3. Save and return → Title : `Attack Categories`

#### Visualisation 3 : Alerts Timeline

1. Create visualization → Line
2. Configuration :
   - Filter : `event_type: "alert" AND NOT src_ip: "172.31.46.211"`
   - Horizontal axis : Date histogram → `@timestamp` → Auto (3h)
3. Save and return → Title : `Alerts Timeline`

#### Visualisation 4 : Top Attack Signatures

1. Create visualization → Table
2. Configuration :
   - Filter : `event_type: "alert" AND NOT src_ip: "172.31.46.211"`
   - Rows : Top values → `alert.signature.keyword` → 10 values
3. Save and return → Title : `Top Attack Signatures`

### Sauvegarde Dashboard

1. Cliquer "Save" (en haut à droite)
2. Title : `Suricata Security Dashboard`
3. Description : `Real-time security alerts and attack analysis`
4. Save

### Export Screenshot

1. Menu dashboard → Share → PNG reports
2. Ou : Screenshot manuel (Capture d'écran)
3. Sauvegarder : `dashboards/screenshots/dashboard_overview.jpg`

**Dashboard final** : 4 visualisations interactives analysant 266 alertes ✅

---

## Vérifications finales

### Services actifs
```bash
sudo systemctl status elasticsearch
sudo systemctl status kibana
sudo systemctl status logstash
sudo systemctl status suricata  # Sur AWS
```

### Données indexées
```bash
curl -k -u elastic:x3dzmpaWMGvji_vCA39H https://localhost:9200/_cat/indices?v
# Doit afficher : suricata-2026.02.05 et suricata-2026.02.06
```

### Alertes comptabilisées
```bash
curl -k -u elastic:x3dzmpaWMGvji_vCA39H -X GET "https://localhost:9200/suricata-*/_count?q=event_type:alert"
# Doit retourner : ~266-344 alertes (selon filtres)
```

---

## Troubleshooting

### Elasticsearch ne démarre pas
```bash
# Vérifier logs
sudo journalctl -u elasticsearch -n 50

# Vérifier mémoire
free -h  # Minimum 4 GB requis

# Redémarrer
sudo systemctl restart elasticsearch
```

### Kibana timeout
```bash
# Attendre 2 minutes après démarrage Elasticsearch
sleep 120
sudo systemctl start kibana
```

### Pas de données dans Kibana
```bash
# Vérifier indices Elasticsearch
curl localhost:9200/_cat/indices

# Re-lancer ingestion Logstash
sudo /usr/share/logstash/bin/logstash -f /etc/logstash/conf.d/suricata.conf
```

---

**Installation complète terminée** ✅
**Temps total** : ~3-4 heures
**Coût** : 0€ (Free Tier)
