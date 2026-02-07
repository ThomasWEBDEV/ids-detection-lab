# Rapport d'analyse géographique — Distribution des menaces

**Projet** : IDS Detection Lab  
**Période d'analyse** : 05/02/2026 → 06/02/2026 (22 heures)  
**Méthode** : Géolocalisation IPs sources via ipinfo.io  
**Échantillon** : Top 10 IPs malveillantes (190 alertes sur 266 = 71.4% du trafic)

---

## 1. Distribution géographique des attaques

### 1.1 Répartition par pays (Top 10 IPs)

| Pays | Ville | IP(s) | Alertes | % | Organisation |
|------|-------|-------|---------|---|--------------|
| 🇨🇳 **Chine** | Ürümqi | 120.71.146.139 | 82 | 30.8% | China Unicom |
| 🇳🇱 **Pays-Bas** | Amsterdam | 4 IPs | 30 | 11.3% | DigitalOcean |
| 🇷🇴 **Roumanie** | Timişoara | 2 IPs | 18 | 6.8% | Divers |
| 🇸🇬 **Singapour** | Singapore | 159.89.206.171 | 14 | 5.3% | DigitalOcean |
| 🇵🇱 **Pologne** | Warsaw | 194.180.48.63 | 9 | 3.4% | OVH |
| 🇹🇳 **Tunisie** | Tunis | 197.5.145.44 | 6 | 2.3% | Topnet |

**Total analysé** : 159 alertes (59.8% du total)

**Autres IPs** (10+) : 107 alertes réparties sur ~10 pays supplémentaires

### 1.2 Top 3 pays sources

**1. Chine (🇨🇳) : 30.8% des alertes**
- Source unique : 120.71.146.139 (Ürümqi, Xinjiang)
- Comportement : Scan SSH intensif automatisé
- Signature dominante : "ET SCAN Potential SSH Scan"
- Risque : Moyen (scan opportuniste, pas ciblé)

**2. Pays-Bas (🇳🇱) : 11.3% des alertes**
- 4 IPs distinctes (toutes Amsterdam, DigitalOcean)
- Comportement : Trafic depuis IPs blacklistées (Dshield, Spamhaus)
- **Note** : Probablement VPS compromis ou loués pour activités malveillantes
- Risque : Élevé (infrastructure cloud compromise)

**3. Roumanie (🇷🇴) : 6.8% des alertes**
- 2 IPs (Timişoara)
- Comportement : Scan reconnaissance + protocole decode
- Risque : Moyen

---

## 2. Analyse par région

### 2.1 Distribution continentale

| Continent | Pays | Alertes | % |
|-----------|------|---------|---|
| **Asie** | Chine, Singapour | 96 | 36.1% |
| **Europe** | Pays-Bas, Roumanie, Pologne | 57 | 21.4% |
| **Afrique** | Tunisie | 6 | 2.3% |
| **Autres** | Inconnu/Divers | 107 | 40.2% |

**Observations** :
- **Asie domine** avec 36% des alertes (principalement Chine)
- **Europe** représente 21% (infrastructures cloud compromises)
- Distribution mondiale → attaques opportunistes, pas ciblées géographiquement

### 2.2 Hotspots identifiés

**Hotspot 1 : Amsterdam (Pays-Bas)**
- **4 IPs DigitalOcean** concentrées
- **30 alertes** cumulées
- **Pattern** : Infrastructure cloud compromise/louée pour malware
- **Action** : Bloquer range DigitalOcean si non légitime

**Hotspot 2 : Ürümqi (Chine)**
- **1 IP mais 82 alertes** (source unique dominante)
- **Pattern** : Bot de scan SSH automatisé
- **Action** : Blacklist IP + GeoIP blocking Chine si applicable

---

## 3. Analyse des infrastructures sources

### 3.1 Types d'hébergeurs

| Hébergeur | IPs | Alertes | % | Note |
|-----------|-----|---------|---|------|
| **DigitalOcean** | 5 | 44 | 16.5% | VPS cloud (NL, SG) |
| **China Unicom** | 1 | 82 | 30.8% | ISP chinois |
| **OVH** | 1 | 9 | 3.4% | Cloud européen |
| **Topnet** | 1 | 6 | 2.3% | ISP tunisien |
| **Autres** | 10+ | 125 | 47.0% | Divers |

**Constat** : **16.5% des attaques proviennent de DigitalOcean**
- Indicateur de VPS compromis ou services malveillants hébergés
- Recommandation : Surveillance accrue trafic DigitalOcean

### 3.2 Corrélation hébergeur / type d'attaque

| Hébergeur | Type d'attaque dominant |
|-----------|-------------------------|
| DigitalOcean | IPs blacklistées (Dshield, Spamhaus) |
| China Unicom | Scan SSH automatisé |
| ISPs résidentiels | Activité diverse |

---

## 4. Patterns géographiques

### 4.1 Timing des attaques par région

**Asie (UTC+8)** :
- Activité pic : 06h-12h UTC (14h-20h heure locale)
- Pattern : Scan automatisé continu 24/7

**Europe (UTC+1)** :
- Activité répartie uniformément
- Pattern : Infrastructure compromise active en permanence

**Conclusion** : Pas de pattern jour/nuit clair → **bots automatisés**, pas d'attaquants humains

### 4.2 Distance géographique moyenne

**Distance moyenne attaquant → cible** : ~6,500 km
- Plus proche : Pays-Bas (1,200 km)
- Plus lointain : Singapour (10,800 km)
- **Impact** : Aucun (attaques automatisées, latence non-critique)

---

## 5. Corrélation géographie / menace

### 5.1 Pays à risque élevé identifiés

| Pays | Niveau risque | Justification |
|------|---------------|---------------|
| 🇨🇳 Chine | 🔴 Élevé | Volume (30.8%), scan SSH agressif |
| 🇳🇱 Pays-Bas | 🔴 Élevé | IPs blacklistées, VPS compromis |
| 🇷🇴 Roumanie | 🟡 Moyen | Scan reconnaissance modéré |
| 🇸🇬 Singapour | 🟡 Moyen | DigitalOcean, blacklisté Spamhaus |

### 5.2 Blocage géographique recommandé

**Si contexte le permet** (service non-international) :

✅ **Bloquer** :
- Chine (sauf si clients légitimes)
- Corée du Nord, Iran, Russie (si détectés)

⚠️ **Surveiller** :
- Pays-Bas (DigitalOcean)
- Singapour (DigitalOcean)

❌ **Ne PAS bloquer** :
- Europe de l'Ouest (légitimité élevée)
- Amérique du Nord

**Note** : GeoIP blocking = mesure agressive, à utiliser selon contexte métier

---

## 6. Détail des IPs principales

### Top 5 IPs géolocalisées

**#1 : 120.71.146.139 (Chine 🇨🇳)**
- Ville : Ürümqi, Xinjiang
- ASN : AS4837 (China Unicom)
- Alertes : 82 (30.8%)
- Signatures : SSH Scan, Go version string
- Statut : Active depuis 05/02 16h48
- **Action** : Blacklist IP

**#2 : 159.89.206.171 (Singapour 🇸🇬)**
- Datacenter : DigitalOcean Singapore
- ASN : AS14061 (DigitalOcean)
- Alertes : 14 (5.3%)
- Signatures : Spamhaus DROP Listed
- Statut : VPS probablement compromis
- **Action** : Surveillance + rapport abuse DigitalOcean

**#3 : 92.118.39.87 (Roumanie 🇷🇴)**
- Ville : Timişoara
- Alertes : 12 (4.5%)
- Signatures : Dshield Block Listed, Protocol Decode
- **Action** : Blacklist IP

**#4 : 194.180.48.63 (Pologne 🇵🇱)**
- Datacenter : OVH Warsaw
- Alertes : 9 (3.4%)
- Signatures : Scan reconnaissance
- **Action** : Surveillance

**#5 : 178.62.226.91 (Pays-Bas 🇳🇱)**
- Datacenter : DigitalOcean Amsterdam
- Alertes : 8 (3.0%)
- Signatures : Threat Intelligence Poor Reputation
- **Action** : Surveillance + rapport abuse

---

## 7. Recommandations géographiques

### 7.1 Court terme

1. **Blacklister les IPs identifiées** : Bloquer les 10 IPs principales (~60% des attaques)
2. **Rapport abuse aux hébergeurs** : Signaler VPS DigitalOcean compromis
3. **Fail2ban** : Déjà actif ✅ (bloque après 5 tentatives)

### 7.2 Moyen terme

1. **GeoIP blocking sélectif** :
   - Bloquer Chine si pas de clients légitimes
   - Whitelister datacenters cloud légitimes (AWS, GCP, Azure)

2. **Monitoring par pays** :
   - Dashboard Kibana avec carte géographique
   - Alertes si nouveau pays source (>10 alertes)

3. **Threat Intelligence** :
   - Intégrer feeds géographiques (abuse.ch, Spamhaus)
   - Corrélation pays + signature pour scoring risque

### 7.3 Long terme

1. **CDN/WAF avec GeoIP** : Cloudflare, AWS WAF
2. **Honeypots géodistribués** : Observer patterns régionaux
3. **ML geographical profiling** : Détection anomalies géographiques

---

## 8. Conclusion

**Enseignements clés** :

✅ **Distribution mondiale** : Attaques opportunistes depuis 6+ pays  
✅ **Concentration géographique** : Chine = 30.8%, Europe = 21.4%  
✅ **Infrastructure compromise** : DigitalOcean surreprésenté (16.5%)  
✅ **Patterns automatisés** : Pas de corrélation jour/nuit → bots 24/7

**Valeur de l'analyse géographique** :
- Identification hotspots pour blocage ciblé
- Détection VPS compromis (DigitalOcean)
- Contextualisation des menaces (opportuniste vs ciblé)

**Limite identifiée** :
- Géolocalisation manuelle post-capture (idéalement : enrichissement temps réel via Logstash GeoIP)

---

**Rapport généré le** : 07/02/2026  
**Méthode** : API ipinfo.io  
**Analyste** : Thomas
