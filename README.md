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
