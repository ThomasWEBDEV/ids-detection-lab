# Statistiques de capture — 22 heures

**Période** : 05/02/2026 16h48 → 06/02/2026 14h48 (22 heures)

**Instance** : AWS EC2 t3.micro (35.180.30.37)

## Événements capturés

**Total événements** : 20 265 lignes

**Répartition par type** :

| Type | Nombre | % | Description |
|------|--------|---|-------------|
| stats | 10 135 | 50.0% | Statistiques internes Suricata |
| flow | 9 085 | 44.8% | Connexions réseau analysées |
| dns | 404 | 2.0% | Requêtes DNS |
| ssh | 188 | 0.9% | Tentatives connexion SSH |
| alert | 178 | 0.9% | **Alertes sécurité détectées** |
| http | 107 | 0.5% | Requêtes HTTP |
| fileinfo | 79 | 0.4% | Fichiers détectés |
| tls | 69 | 0.3% | Connexions TLS/SSL |
| dhcp | 45 | 0.2% | Requêtes DHCP |

## Alertes de sécurité

**Nombre d'alertes** : 178 alertes uniques détectées

**Événements notables** :
- 188 tentatives de connexion SSH (brute force probable)
- Trafic malveillant détecté et enregistré
- Analyses en cours via stack ELK

## Prochaines étapes

- Installation stack ELK locale
- Analyse détaillée des alertes
- Géolocalisation des attaquants
- Création dashboards Kibana
