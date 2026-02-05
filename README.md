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
