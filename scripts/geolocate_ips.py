#!/usr/bin/env python3
import requests
import json

ips = [
    "120.71.146.139",
    "159.89.206.171",
    "92.118.39.87",
    "194.180.48.63",
    "178.62.226.91",
    "157.245.76.7",
    "188.166.125.231",
    "197.5.145.44",
    "80.94.92.168",
    "164.92.223.65"
]

results = []

for ip in ips:
    try:
        response = requests.get(f"https://ipinfo.io/{ip}/json", timeout=5)
        data = response.json()
        results.append({
            "ip": ip,
            "country": data.get("country", "Unknown"),
            "city": data.get("city", "Unknown"),
            "org": data.get("org", "Unknown")
        })
        print(f"{ip}: {data.get('country', '?')} - {data.get('city', '?')}")
    except:
        print(f"{ip}: Error")
        results.append({"ip": ip, "country": "Unknown", "city": "Unknown", "org": "Unknown"})

# Sauvegarder
with open("data/geoip_results.json", "w") as f:
    json.dump(results, f, indent=2)

print("\nRésultats sauvegardés dans data/geoip_results.json")
