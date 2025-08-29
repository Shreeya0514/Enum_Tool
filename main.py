# main.py
import argparse
import socket

from enum_core.scanner import port_scan
from enum_core.dns_enum import brute_subdomains, query_record
from enum_core.http_enum import is_http_alive
from enum_core.smb_enum import smb_list_shares
from enum_core.reporter import save_json, save_html

# Try importing SNMP module
try:
    from enum_core.snmp_enum import snmp_walk
    SNMP_AVAILABLE = True
except ImportError:
    SNMP_AVAILABLE = False


def main():
    parser = argparse.ArgumentParser(description="Enumeration Tool")
    parser.add_argument('target', help='IP or domain to enumerate')
    parser.add_argument('--ports', help='Ports to scan (comma-separated)', default='21,22,80,443,445')
    parser.add_argument('--subdom', help='Path to subdomain wordlist', default='wordlists/subdomains.txt')
    parser.add_argument('--workers', type=int, default=100, help='Number of threads')
    args = parser.parse_args()

    target = args.target
    try:
        ip = socket.gethostbyname(target)
    except socket.gaierror:
        print("[!] Cannot resolve target. Exiting.")
        return

    print(f"[+] Target: {target} ({ip})")

    ports = [int(p.strip()) for p in args.ports.split(',') if p.strip().isdigit()]
    print(f"[+] Scanning ports: {ports}")

    # Port scanning
    port_results = port_scan(ip, ports, workers=args.workers)

    # DNS Enumeration
    dns_records = {
        'A': query_record(target, 'A'),
        'NS': query_record(target, 'NS'),
        'MX': query_record(target, 'MX'),
        'TXT': query_record(target, 'TXT')
    }

    # Subdomain brute force
    subdomains = brute_subdomains(target, args.subdom, workers=50)

    # HTTP checks for discovered subdomains
    http_checks = []
    for sub in subdomains:
        url = f"http://{sub['subdomain']}"
        http_checks.append(is_http_alive(url))

    # SNMP Enumeration (optional)
    if SNMP_AVAILABLE:
        try:
            snmp = snmp_walk(ip)
        except Exception as e:
            snmp = {'error': str(e)}
    else:
        snmp = {'status': 'SNMP module not available'}

    # SMB Enumeration
    smb = smb_list_shares(ip)

    # Prepare report
    report = {
        'target': target,
        'ip': ip,
        'ports': port_results,
        'dns': dns_records,
        'subdomains': subdomains,
        'http': http_checks,
        'snmp': snmp,
        'smb': smb
    }

    # Save reports
    json_path = save_json(target.replace('.', '_'), report)
    html_path = save_html(target.replace('.', '_'), report)

    print(f"[+] Reports saved:")
    print(f"    JSON: {json_path}")
    print(f"    HTML: {html_path}")


if __name__ == '__main__':
    main()
