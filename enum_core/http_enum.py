# enum_core/http_enum.py
import requests
from bs4 import BeautifulSoup

def is_http_alive(url):
    try:
        r = requests.get(url, timeout=5, allow_redirects=True)
        title = None
        try:
            soup = BeautifulSoup(r.text, "html.parser")
            title = soup.title.string.strip() if soup.title else None
        except:
            title = None
        return {'url': url, 'status_code': r.status_code, 'title': title, 'headers': dict(r.headers)}
    except Exception as e:
        return {'url': url, 'error': str(e)}
