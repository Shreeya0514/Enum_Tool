# enum_core/dns_enum.py
import dns.resolver
from enum_core.utils import run_threaded
import socket

def query_record(domain, rtype='A'):
    try:
        answers = dns.resolver.resolve(domain, rtype, lifetime=5)
        return [str(a) for a in answers]
    except Exception as e:
        return []

def subdomain_worker(args):
    sub, domain = args
    name = f"{sub}.{domain}"
    try:
        ip = socket.gethostbyname(name)
        return {'subdomain': name, 'ip': ip}
    except Exception:
        return None

def brute_subdomains(domain, wordlist, workers=50):
    with open(wordlist, 'r') as f:
        words = [w.strip() for w in f if w.strip()]
    tasks = [(w, domain) for w in words]
    results = run_threaded(lambda t: subdomain_worker(t), tasks, workers=workers)
    return [r for r in results if r]
