# IDS Detection Lab — Suricata + ELK Stack

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Platform](https://img.shields.io/badge/platform-AWS%20EC2-orange.svg)
![Ubuntu](https://img.shields.io/badge/Ubuntu-24.04-E95420.svg)
![Suricata](https://img.shields.io/badge/Suricata-8.0+-red.svg)
![ELK](https://img.shields.io/badge/ELK-8.x-005571.svg)

## Projet

**Système de détection d'intrusion (IDS) avec analyse temps réel et visualisation avancée des menaces réseau.**

Ce projet démontre la mise en place d'une infrastructure complète de cybersécurité pour détecter, analyser et visualiser les attaques réseau en temps réel. Il utilise Suricata comme moteur de détection exposé sur Internet (AWS), et une stack ELK locale pour l'analyse et la visualisation des données.

### Contexte

Projet développé dans le cadre d'une **recherche d'alternance en cybersécurité (SOC / Blue Team)**. L'objectif est de démontrer des compétences techniques concrètes en :
- Déploiement d'infrastructure de sécurité cloud
- Détection et analyse de menaces réseau
- Utilisation de la stack ELK (outil standard en SOC)
- Architecture hybride cloud/on-premise

### Pourquoi ce projet ?

Les entreprises cherchent des profils capables de :
- Déployer et configurer des IDS/IPS (Suricata)
- Utiliser Elasticsearch, Logstash, Kibana pour le SIEM
- Analyser des logs de sécurité et détecter des patterns d'attaque
- Créer des dashboards de visualisation pour le monitoring
- Documenter et expliquer des choix d'architecture

**Ce projet répond à ces 5 points.**

### Ce que vous trouverez ici

- Configuration Suricata production avec 48000+ règles de détection
- Dashboards Kibana interactifs pour visualisation des attaques
- Géolocalisation des attaquants et analyse géographique
- Statistiques sur types d'attaques, protocoles ciblés, patterns temporels
- Documentation technique complète et reproductible
- Rapports d'analyse détaillés

---


##Architecture


### Architecture Hybride Cloud + Local
```
┌──────────────────────────────────────────────────────────────┐
│                    INTERNET (Attaquants)                     │
└───────────────────────────┬──────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                    AWS EC2 Instance                         │
│                   (Ubuntu 24.04 LTS)                        │
│                      t3.micro (Free Tier)                   │
│                                                             │
│  ┌────────────┐                                             │
│  │  Suricata  │  Capture trafic malveillant                 │
│  │  (IDS)     │  Génère eve.json                            │
│  └─────┬──────┘                                             │
│        │                                                    │
│        │ eve.json                                           │
│        │                                                    │
│        ▼                                                    │
│  ┌────────────┐                                             │
│  │ Filebeat   │  Envoie logs                                │
│  └─────┬──────┘                                             │
└────────┼────────────────────────────────────────────────────┘
         │
         │ SSH Tunnel sécurisé (port 5044)
         │
         ▼
┌─────────────────────────────────────────────────────────────┐
│                    PC LOCAL (Analyse)                       │
│                                                             │
│  ┌──────────────┐         ┌──────────────┐                  │
│  │   Logstash   │────────▶│Elasticsearch │                  │
│  │  (Pipeline)  │         │   (Stockage) │                  │
│  └──────────────┘         └──────┬───────┘                  │
│                                   │                         │
│                                   │ queries                 │
│                                   │                         │
│                                   ▼                         │
│                          ┌──────────────┐                   │
│                          │    Kibana    │                   │
│                          │ (Dashboards) │◀─── localhost:5601│
│                          └──────────────┘                   │
└─────────────────────────────────────────────────────────────┘
```

### Justification Architecture Hybride

**Pourquoi cette architecture ?**

1. **Optimisation coûts** : ELK Stack nécessite 4GB RAM minimum. Instance AWS t2.medium = ~30€/mois. Solution hybride = 0€ (Free Tier t3.micro)

2. **Sécurité PC personnel** : Stack ELK pas exposée sur Internet, uniquement en local. Seul Suricata sur AWS reçoit le trafic malveillant.

3. **Performances analyse** : PC local (16GB RAM) = dashboards Kibana fluides. Pas de latence réseau pour visualisation.

4. **Architecture réaliste** : Modèle utilisé en PME/TPE - capteurs edge en cloud, analyse centralisée on-premise via VPN/tunnel.

5. **Compétences démontrées** : Tunnel SSH sécurisé, architecture hybride, gestion coûts cloud.

**Infrastructure** :
- **Cloud Provider** : AWS EC2
- **Instance Type** : t3.micro (1 GB RAM, 2 vCPU) - Free Tier
- **OS** : Ubuntu 24.04 LTS
- **Région** : eu-west-3 (Paris)
- **Analyse locale** : PC 16GB RAM (Linux/Windows/Mac)

**Stack logicielle** :

*Sur AWS EC2* :
- Suricata 7.0+
- Filebeat 8.x (envoi logs)

*Sur PC local* :
- Elasticsearch 8.x
- Logstash 8.x
- Kibana 8.x

**Flux de données** :
1. Trafic Internet → Suricata (AWS) → eve.json
2. Filebeat (AWS) → SSH Tunnel → Logstash (local)
3. Logstash → Elasticsearch (local)
4. Kibana (local) visualise données

---

## Fonctionnalités

### Détection
- [x] Analyse trafic réseau temps réel
- [x] Détection signatures (signature-based IDS)
- [x] Règles Emerging Threats (ET Open) - 48,199 règles
- [x] Logging événements JSON (EVE format)
- [x] Protection SSH (fail2ban)

### Analyse et enrichissement
- [x] Parsing logs Suricata via Logstash
- [x] Géolocalisation IP source/destination
- [x] Extraction métadonnées (SSH, HTTP, DNS, TLS)
- [x] Indexation Elasticsearch par jour
- [x] Corrélation événements multi-sources

### Visualisation
- [x] Dashboard alertes temps réel
- [x] Top attaquants (IP source)
- [x] Types d'attaques (catégories)
- [x] Timeline événements
- [x] Top signatures déclenchées

---

## Prérequis

**Infrastructure** :
- Compte AWS (Free Tier compatible)
- PC avec 8+ GB RAM pour stack ELK locale
- 20 GB espace disque disponible

**Outils locaux** :
- Git
- SSH client
- Python 3.x
- Navigateur web moderne

**Connaissances** :
- Linux système administration
- Réseaux TCP/IP
- Concepts IDS/IPS
- JSON et logs parsing

---

## Installation

### 1. Cloner le repository
```bash
git clone https://github.com/ThomasWEBDEV/ids-detection-lab.git
cd ids-detection-lab
```

### 2. Déployer infrastructure AWS

Voir guide détaillé : `docs/reports/installation_guide.md`

**Résumé** :
- Créer instance EC2 t3.micro (Ubuntu 24.04)
- Installer Suricata 8.0.3
- Configurer règles de détection
- Sécuriser serveur (SSH, fail2ban)

### 3. Installer stack ELK locale

**Sur votre PC (Linux/WSL/Mac)** :
```bash
# Installer Elasticsearch
sudo apt install elasticsearch

# Installer Kibana
sudo apt install kibana

# Installer Logstash
sudo apt install logstash

# Démarrer services
sudo systemctl start elasticsearch kibana logstash
```

Configuration complète : `docs/reports/installation_guide.md`

---

## Résultats

### Statistiques détection (période : 05/02/2026 - 06/02/2026, 22 heures)

- **Événements totaux** : 20,343
- **Alertes de sécurité** : 266
- **IP sources uniques** : 20+
- **Pays d'origine** : 6+ (Chine, Pays-Bas, Roumanie, Singapour, Pologne, Tunisie)
- **Règles déclenchées** : 15+ signatures uniques
- **Coût infrastructure** : 0€ (Free Tier AWS + local)

### Top 3 types d'attaques

1. **Misc Attack** : 47.7% (127 alertes)
2. **Generic Protocol Command Decode** : 18.8% (50 alertes)
3. **Attempted Information Leak** : 15.8% (42 alertes)

### Géolocalisation principale

| Pays | Alertes | % | IP principale |
|------|---------|---|---------------|
| 🇨🇳 Chine | 82 | 30.8% | 120.71.146.139 |
| 🇳🇱 Pays-Bas | 30 | 11.3% | 4 IPs DigitalOcean |
| 🇷🇴 Roumanie | 18 | 6.8% | 2 IPs Timişoara |

**Détection notable** :
- 35% du trafic malveillant provient d'IPs blacklistées (Dshield, Spamhaus, CINS)
- Scan SSH intensif détecté (42 alertes "ET SCAN Potential SSH Scan")
- Serveurs compromis identifiés (9 alertes "ET COMPROMISED Known Hostile Host")

Résultats détaillés : `docs/reports/detection_analysis.md`

---

## Dashboards

### Dashboard Kibana "Suricata Security Dashboard"

![Dashboard Overview](dashboards/screenshots/dashboard_overview.jpg)

**4 visualisations créées** :

1. **Top Attacking IPs** (Bar chart)
   - Top 10 IPs sources malveillantes
   - Filtre : exclusion IP interne
   - Insight : Chine = 30.8% des attaques

2. **Attack Categories** (Pie chart)
   - Répartition par type de menace
   - 4 catégories identifiées
   - Insight : Misc Attack domine (47.7%)

3. **Alerts Timeline** (Line chart)
   - Évolution temporelle des alertes
   - Intervalle : 3 heures
   - Insight : Pic d'activité 6 février (100+ alertes/3h)

4. **Top Attack Signatures** (Table)
   - Top 10 règles Suricata déclenchées
   - Détail : nom signature + nombre d'alertes
   - Insight : SSH Scan = signature principale (15.8%)

**Accès dashboard** : http://localhost:5601 (après installation ELK)

---

## Rapports techniques

Documentation complète dans `docs/reports/` :

1. **Installation Guide** (`installation_guide.md`)
   - Procédure déploiement AWS EC2
   - Configuration Suricata + ELK
   - Commandes complètes et testées

2. **Capture Statistics** (`capture_stats.md`)
   - Statistiques capture 22 heures
   - Répartition événements par type
   - Métriques système

3. **Detection Analysis** (`detection_analysis.md`)
   - Analyse approfondie des 266 alertes
   - Top IPs, signatures, catégories
   - Patterns comportementaux (MITRE ATT&CK)
   - Recommandations sécurité

4. **Geographic Analysis** (`geographic_analysis.md`)
   - Géolocalisation des attaquants
   - Distribution par pays/continent
   - Corrélation hébergeur/type d'attaque
   - Hotspots identifiés

5. **Rapport Final** (`rapport_final.md`)
   - Synthèse complète du projet
   - Méthodologie, résultats, livrables
   - Compétences démontrées
   - Métriques de réussite

---

## Auteur

**Thomas**
- Étudiant Mastère Cybersécurité
- Spécialisation Blue Team / SOC
- Recherche alternance SOC Analyst / Security Engineer
- [GitHub](https://github.com/ThomasWEBDEV)

**Autres projets** :
- [threathunter-lab](https://github.com/ThomasWEBDEV/threathunter-lab) — Honeypot SSH avec analyse malware

---

## Licence

MIT License — Libre utilisation à des fins éducatives et professionnelles.

---

## Remerciements

- Suricata OISF Team
- Elastic Stack Community
- Emerging Threats ruleset
- AWS Free Tier Program

---

**Note** : Ce projet est développé dans un cadre éducatif pour démonstration de compétences en cybersécurité. Ne pas utiliser pour activités malveillantes.

**Durée du projet** : 3 jours (05-07/02/2026)
**Repository** : https://github.com/ThomasWEBDEV/ids-detection-lab
