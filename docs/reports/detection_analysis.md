# Rapport d'analyse — Détection des menaces

**Projet** : IDS Detection Lab  
**Période d'analyse** : 05/02/2026 16h48 → 06/02/2026 14h48 (22 heures)  
**Infrastructure** : AWS EC2 t3.micro (35.180.30.37) + Stack ELK locale  
**Outil de détection** : Suricata 8.0.3 (48,199 règles actives)

---

## 1. Synthèse exécutive

En **22 heures d'exposition** sur Internet, le système de détection d'intrusion a capturé et analysé **20,343 événements réseau**, dont **266 alertes de sécurité** provenant de **20+ adresses IP uniques**.

**Faits marquants** :
- Détection de **scans SSH** massifs (42 alertes)
- Identification de **IPs blacklistées** (Dshield, Spamhaus : 50+ alertes)
- Trafic malveillant provenant de **serveurs compromis** détectés (9 alertes)
- **82 alertes** générées par une seule IP (120.71.146.139)

---

## 2. Volume et distribution des événements

### 2.1 Événements totaux capturés

| Type d'événement | Nombre | Pourcentage |
|------------------|--------|-------------|
| Stats (métriques internes) | 10,135 | 50.0% |
| Flow (connexions réseau) | 9,085 | 44.8% |
| DNS | 404 | 2.0% |
| SSH | 188 | 0.9% |
| **Alertes de sécurité** | **266** | **1.3%** |
| HTTP | 107 | 0.5% |
| TLS | 69 | 0.3% |
| Autres | 89 | 0.4% |

**Total** : 20,343 événements

### 2.2 Distribution temporelle

**Pic d'activité** : 6 février 2026, 15h-18h (100+ alertes en 3 heures)

**Tendance** :
- Montée progressive des attaques après exposition
- Activité continue sans interruption (bots/scanners automatisés)
- Pas de pattern journalier distinct (attaques 24/7)

---

## 3. Analyse des sources malveillantes

### 3.1 Top 10 adresses IP attaquantes

| Rang | Adresse IP | Alertes | % du total | Notes |
|------|------------|---------|------------|-------|
| 1 | 120.71.146.139 | 82 | 30.8% | Source principale - Scan SSH intensif |
| 2 | 159.89.206.171 | 14 | 5.3% | DigitalOcean VPS |
| 3 | 92.118.39.87 | 12 | 4.5% | Blacklisté Dshield |
| 4 | 194.180.48.63 | 9 | 3.4% | Scan reconnaissance |
| 5 | 178.62.226.91 | 8 | 3.0% | DigitalOcean VPS |
| 6 | 157.245.76.7 | 6 | 2.3% | DigitalOcean VPS |
| 7 | 188.166.125.231 | 6 | 2.3% | DigitalOcean VPS |
| 8 | 197.5.145.44 | 6 | 2.3% | Afrique du Nord |
| 9 | 80.94.92.168 | 6 | 2.3% | Europe de l'Est |
| 10 | 164.92.223.65 | 4 | 1.5% | DigitalOcean VPS |

**76 alertes** supplémentaires provenant d'autres IPs (28.6%)

**Observation** : 
- Forte concentration : **1 seule IP = 30.8% des alertes**
- Serveurs VPS DigitalOcean surreprésentés (probablement compromis ou loués pour scans)
- Distribution géographique large (analyse détaillée dans geographic_analysis.md)

### 3.2 Caractérisation des sources

**IPs blacklistées détectées** :
- **Dshield** : 25 alertes (9.4%)
- **Spamhaus DROP** : 36 alertes (13.5%)
- **CINS Threat Intelligence** : 23 alertes (8.6%)
- **Serveurs compromis connus** : 9 alertes (3.4%)

**Total IPs sur listes noires** : 93 alertes (35% du trafic malveillant)

---

## 4. Typologie des attaques

### 4.1 Catégories d'attaques détectées

| Catégorie | Alertes | % | Description |
|-----------|---------|---|-------------|
| **Misc Attack** | 127 | 47.7% | Attaques diverses non catégorisées |
| **Generic Protocol Command Decode** | 50 | 18.8% | Anomalies protocoles réseau |
| **Misc Activity** | 47 | 17.7% | Activité suspecte générale |
| **Attempted Information Leak** | 42 | 15.8% | Tentatives extraction d'informations |

### 4.2 Signatures d'attaques (Top 10)

| Signature | Alertes | % | Sévérité | Description |
|-----------|---------|---|----------|-------------|
| SURICATA TCPv4 invalid checksum | 48 | 18.0% | Info | Paquets TCP malformés |
| ET INFO SSH-2.0-Go version string | 47 | 17.7% | Info | Client SSH automatisé (Go) |
| **ET SCAN Potential SSH Scan** | **42** | **15.8%** | **Medium** | **Scan de ports SSH** |
| ET DROP Dshield Block Listed Source | 25 | 9.4% | High | IP blacklistée Dshield |
| ET DROP Spamhaus DROP Listed Traffic | 16 | 6.0% | High | IP blacklistée Spamhaus |
| ET CINS Active Threat Intelligence IP 272 | 9 | 3.4% | Medium | IP sur liste menaces actives |
| ET DROP Spamhaus DROP Listed Traffic (group 10) | 9 | 3.4% | High | IP blacklistée Spamhaus |
| ET CINS Active Threat Intelligence IP 256 | 8 | 3.0% | Medium | IP sur liste menaces actives |
| ET DROP Spamhaus DROP Listed Traffic (group 35) | 7 | 2.6% | High | IP blacklistée Spamhaus |
| ET COMPROMISED Known Hostile Host (group 17) | 5 | 1.9% | Critical | Serveur compromis identifié |

---

## 5. Analyse comportementale

### 5.1 Patterns d'attaque identifiés

**Pattern 1 : Scan SSH automatisé**
- **Fréquence** : 42 alertes (15.8%)
- **Comportement** : Tentatives de connexion SSH répétées sur port 22
- **Outils détectés** : Client SSH en Go (version string "SSH-2.0-Go")
- **Objectif** : Brute force / Découverte de services vulnérables

**Pattern 2 : Trafic depuis IPs blacklistées**
- **Fréquence** : 93 alertes (35%)
- **Sources** : Dshield, Spamhaus DROP, CINS
- **Comportement** : Scans de reconnaissance, tentatives d'exploitation
- **Risque** : Élevé (IPs connues pour activités malveillantes)

**Pattern 3 : Serveurs compromis**
- **Fréquence** : 9 alertes (3.4%)
- **Sources** : IPs marquées "COMPROMISED" par Emerging Threats
- **Comportement** : Propagation de malware / C&C communication probable
- **Risque** : Critique

### 5.2 Techniques et tactiques (MITRE ATT&CK)

| Tactique | Technique | Observations |
|----------|-----------|--------------|
| **Reconnaissance** | T1046 (Network Service Scanning) | 42 scans SSH détectés |
| **Initial Access** | T1078 (Valid Accounts) | Tentatives brute force SSH |
| **Discovery** | T1040 (Network Sniffing) | Analyse protocoles réseau |

---

## 6. Évaluation de la menace

### 6.1 Niveau de menace par catégorie

| Catégorie | Niveau | Justification |
|-----------|--------|---------------|
| **Scan/Reconnaissance** | 🟡 Moyen | Volume modéré, comportement automatisé |
| **IPs Blacklistées** | 🔴 Élevé | 35% du trafic provient de sources connues malveillantes |
| **Serveurs Compromis** | 🔴 Critique | Risque de propagation malware/botnet |
| **Brute Force SSH** | 🟡 Moyen | Bloqué par authentification par clé |

### 6.2 Indicateurs de compromission (IOCs)

**Aucune compromission détectée** ✅

**Facteurs de protection efficaces** :
- Authentification SSH par clé uniquement (pas de mot de passe)
- Fail2ban actif (blocage automatique après 5 tentatives)
- Règles Suricata à jour (48,199 signatures)
- Mode IDS uniquement (observation sans blocage inline)

---

## 7. Recommandations

### 7.1 Sécurité immédiate

✅ **Déjà implémenté** :
- Désactivation authentification par mot de passe SSH
- Fail2ban configuré
- Suricata avec règles Emerging Threats

🔧 **À améliorer** :
1. **Passage en mode IPS** : Bloquer activement le trafic malveillant (pas juste détecter)
2. **GeoIP blocking** : Bloquer pays non-légitimes (si applicable)
3. **Port knocking** : Masquer port SSH aux scanners
4. **Limitation débit** : Rate limiting sur connexions SSH

### 7.2 Monitoring et analyse

📊 **Métriques à surveiller** :
- Volume alertes/heure (seuil : >50 = incident potentiel)
- Nouvelles IPs uniques/jour (baseline : ~10-15)
- Ratio alertes critiques/total (baseline : <5%)

🔔 **Alerting recommandé** :
- Alerte si IP génère >20 alertes/heure
- Alerte si nouvelle signature critique détectée
- Alerte si serveur compromis connu détecté

### 7.3 Amélioration continue

1. **Corrélation multi-sources** : Intégrer threat intelligence (MISP, AlienVault OTX)
2. **Machine Learning** : Détection anomalies comportementales (Elastic ML)
3. **Honeypots** : Déployer honeypots SSH/HTTP pour attirer et analyser attaquants
4. **Forensic** : Capturer PCAP des sessions suspectes pour analyse post-incident

---

## 8. Conclusion

En **22 heures**, le système IDS a démontré son **efficacité opérationnelle** :
- ✅ Détection de **266 alertes** de sécurité
- ✅ Identification de **20+ sources malveillantes** uniques
- ✅ Corrélation avec **threat intelligence** (Dshield, Spamhaus, CINS)
- ✅ Aucune compromission malgré exposition Internet

**Valeur ajoutée** :
- Visibilité complète sur menaces ciblant l'infrastructure
- Données concrètes pour tuning règles de sécurité
- Base solide pour SOC/SIEM opérationnel

**Prochaines étapes** :
- Analyse géolocalisation détaillée (voir geographic_analysis.md)
- Migration mode IPS pour blocage actif
- Automatisation réponse incidents
- Intégration SOAR (Security Orchestration, Automation and Response)

---

**Rapport généré le** : 07/02/2026  
**Analyste** : Thomas  
**Contact** : [ton-email]
