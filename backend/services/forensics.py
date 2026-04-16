import socket
import dns.resolver
import whois
import requests
import hashlib
import json
import os
import datetime
import urllib3
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def get_domain(url: str):
    parsed = urlparse(url)
    return parsed.netloc

def acquire_evidence(url: str):
    domain = get_domain(url)
    evidence = {
        "url": url,
        "domain": domain,
        "ip_address": None,
        "dns_records": {},
        "whois_info": None,
        "http_headers": {},
        "html_source": "",
        "screenshot_path": "",
        "sha256_hash": ""
    }

    # IP
    try:
        evidence["ip_address"] = socket.gethostbyname(domain)
    except Exception:
        pass

    # DNS
    try:
        for qtype in ['A', 'MX', 'NS']:
            answers = dns.resolver.resolve(domain, qtype, raise_on_no_answer=False)
            evidence["dns_records"][qtype] = [rdata.to_text() for rdata in answers]
    except Exception:
        pass

    # WHOIS
    try:
        w = whois.whois(domain)
        evidence["whois_info"] = str(w)
    except Exception:
        pass

    # HTTP & HTML
    try:
        req = requests.get(url, timeout=10, verify=False)
        evidence["http_headers"] = dict(req.headers)
        evidence["html_source"] = req.text
    except Exception:
        pass

    # Screenshot with Playwright
    screenshot_filename = f"screenshot_{domain.replace('.','_')}_{int(datetime.datetime.now().timestamp())}.png"
    screenshot_dir = os.path.join(os.getcwd(), "evidence")
    if not os.path.exists(screenshot_dir):
        os.makedirs(screenshot_dir)
        
    full_path = os.path.join(screenshot_dir, screenshot_filename)
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()
            page.goto(url, timeout=15000)
            page.screenshot(path=full_path, full_page=True)
            browser.close()
        evidence["screenshot_path"] = full_path
    except Exception as e:
        evidence["screenshot_path"] = f"Error: {e}"

    # Generate SHA-256 Hash of HTML Source + Screenshot
    hasher = hashlib.sha256()
    hasher.update(evidence["html_source"].encode('utf-8'))
    if "Error" not in evidence["screenshot_path"] and os.path.exists(full_path):
        with open(full_path, "rb") as f:
            hasher.update(f.read())
            
    evidence["sha256_hash"] = hasher.hexdigest()

    return evidence
