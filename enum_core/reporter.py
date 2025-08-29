# enum_core/reporter.py
import json
import os
from datetime import datetime
from jinja2 import Template

REPORT_DIR = os.path.join(os.path.dirname(__file__), '..', 'reports')
os.makedirs(REPORT_DIR, exist_ok=True)

def save_json(name, data):
    ts = datetime.now().strftime('%Y%m%d_%H%M%S')
    fname = f"{name}_{ts}.json"
    path = os.path.join(REPORT_DIR, fname)
    with open(path, 'w') as f:
        json.dump(data, f, indent=2)
    return path

HTML_TEMPLATE = """
<html><head><meta charset="utf-8"><title>Enum Report</title></head><body>
<h1>Enumeration Report - {{title}}</h1>
<pre>{{payload}}</pre>
</body></html>
"""

def save_html(name, data):
    ts = datetime.now().strftime('%Y%m%d_%H%M%S')
    fname = f"{name}_{ts}.html"
    path = os.path.join(REPORT_DIR, fname)
    template = Template(HTML_TEMPLATE)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(template.render(title=name, payload=json.dumps(data, indent=2)))
    return path
