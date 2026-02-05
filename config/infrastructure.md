# Infrastructure — IDS Detection Lab

## Instance AWS EC2

**Nom** : suricata-ids

**IP publique** : 35.180.30.37

**Région** : eu-west-3 (Paris)

**Type** : t3.micro (1 GB RAM, 2 vCPU)

**OS** : Ubuntu 24.04 LTS

**AMI** : ami-04df1508c6be5879e

**Storage** : 8 GB gp3

**Security Group** : suricata-ids-sg
- SSH (22) : 0.0.0.0/0

**Clé SSH** : web-server-02-key

**Date création** : 2026-02-05

---

## Stack locale (PC)

**RAM** : 16 GB

**OS** : [À compléter]

**Stack ELK** :
- Elasticsearch 8.x (à installer)
- Logstash 8.x (à installer)
- Kibana 8.x (à installer)
