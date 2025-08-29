# enum_core/scanner.py
import socket
from enum_core.utils import run_threaded

COMMON_HEADERS = [b'HEAD / HTTP/1.0\r\n\r\n', b'GET / HTTP/1.0\r\nHost: {}\r\n\r\n']

def scan_port(target_ip, port, timeout=1.0):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(timeout)
    try:
        code = s.connect_ex((target_ip, port))
        if code == 0:
            banner = None
            try:
                s.send(COMMON_HEADERS[0])
                banner = s.recv(1024).decode(errors='ignore').strip()
            except:
                pass
            s.close()
            return {'port': port, 'open': True, 'banner': banner}
        else:
            s.close()
            return {'port': port, 'open': False}
    except Exception as e:
        return {'port': port, 'open': False, 'error': str(e)}

def port_scan(target_ip, ports, workers=100):
    func = lambda p: scan_port(target_ip, p)
    return run_threaded(func, ports, workers=workers)
