import re
from datetime import datetime, timezone

def calculate_risk_score(evidence: dict) -> dict:
    score = 0
    flags = []

    url = evidence.get("url", "")
    domain = evidence.get("domain", "")

    # Rule 1: No HTTPS (+40)
    if not url.lower().startswith("https://"):
        score += 40
        flags.append("NO_HTTPS")

    # Rule 2: Non .go.id (+30)
    if not domain.endswith(".go.id"):
        score += 30
        flags.append("NON_GO_ID")

    # Rule 3: Suspicious Keyword (+15)
    suspicious_keywords = ["imigrasi", "visa", "paspor", "resmi", "indonesia"]
    for kw in suspicious_keywords:
        if kw in domain and not domain.endswith(".go.id"):
            score += 15
            flags.append("SUSPICIOUS_KEYWORD")
            break

    # Rule 4: Domain Age (Naive string check since Whois is serialized to str, 
    # looking for recent years 2025, 2026. Ideally parsed properly)
    whois_str = evidence.get("whois_info", "")
    if whois_str and ("2025" in whois_str or "2026" in whois_str):
        score += 15
        flags.append("NEW_DOMAIN")

    level = "Low"
    if score >= 60:
        level = "High"
    elif score >= 30:
        level = "Medium"

    return {
        "score": min(score, 100),
        "level": level,
        "flags": flags
    }
