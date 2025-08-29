# enum_core/utils.py
import socket
from concurrent.futures import ThreadPoolExecutor, as_completed
from tqdm import tqdm
import time

def resolve(host):
    try:
        return socket.gethostbyname(host)
    except Exception:
        return None

def run_threaded(func, items, workers=50, show_progress=True):
    results = []
    with ThreadPoolExecutor(max_workers=workers) as ex:
        futures = {ex.submit(func, item): item for item in items}
        if show_progress:
            for f in tqdm(as_completed(futures), total=len(futures)):
                try:
                    results.append(f.result())
                except Exception:
                    results.append(None)
        else:
            for f in as_completed(futures):
                try:
                    results.append(f.result())
                except Exception:
                    results.append(None)
    return results
